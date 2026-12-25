/* Small GLB reader for the characters of this folder: meshes, skin, webp textures. Needs only the global THREE (r149), no extra loader. */
const T = window.THREE;
const CT = { 5120: Int8Array, 5121: Uint8Array, 5122: Int16Array, 5123: Uint16Array, 5125: Uint32Array, 5126: Float32Array };
const NC = { SCALAR: 1, VEC2: 2, VEC3: 3, VEC4: 4, MAT4: 16 };

export async function readGLB(url) {
  const r = await fetch(url);
  if (!r.ok) throw new Error('GLB ' + url + ' ' + r.status);
  const buf = await r.arrayBuffer(), dv = new DataView(buf), jl = dv.getUint32(12, true);
  const js = JSON.parse(new TextDecoder().decode(new Uint8Array(buf, 20, jl))), off = 28 + jl;
  const view = i => { const v = js.bufferViews[i]; return new Uint8Array(buf, off + (v.byteOffset || 0), v.byteLength); };
  const acc = i => { const a = js.accessors[i], v = js.bufferViews[a.bufferView]; return new CT[a.componentType](buf, off + (v.byteOffset || 0) + (a.byteOffset || 0), a.count * NC[a.type]); };
  const pics = await Promise.all((js.images || []).map(async im => {
    const b = new Blob([view(im.bufferView)], { type: im.mimeType });
    if (window.createImageBitmap) return createImageBitmap(b, { premultiplyAlpha: 'none', colorSpaceConversion: 'none' });
    return new Promise((ok, no) => { const I = new Image(); I.onload = () => ok(I); I.onerror = no; I.src = URL.createObjectURL(b); });
  }));
  const tex = (js.textures || []).map(t => {
    const x = new T.Texture(pics[t.extensions ? t.extensions.EXT_texture_webp.source : t.source]);
    x.flipY = false; x.wrapS = x.wrapT = T.ClampToEdgeWrapping; x.anisotropy = 4; x.needsUpdate = true; return x;
  });
  const geos = {};
  for (const m of js.meshes) {
    const p = m.primitives[0], g = new T.BufferGeometry(), A = p.attributes, at = (n, k, norm) => A[k] !== undefined && g.setAttribute(n, new T.BufferAttribute(acc(A[k]), NC[js.accessors[A[k]].type], norm));
    at('position', 'POSITION'); at('normal', 'NORMAL', true); at('uv', 'TEXCOORD_0', true); at('skinIndex', 'JOINTS_0'); at('skinWeight', 'WEIGHTS_0', true); at('color', 'COLOR_0', true);
    const ix = acc(p.indices); g.setIndex(new T.BufferAttribute(g.attributes.position.count < 65536 ? new Uint16Array(ix) : ix, 1));
    g.computeBoundingSphere(); geos[m.name] = { geo: g, mat: js.materials[p.material] };
  }
  const nb = js.skins[0].joints.length, bones = js.nodes.slice(0, nb).map(n => ({ name: n.name, pos: n.translation, kids: n.children || [] }));
  return { geos, tex, bones, extras: js.extras || {} };
}

/* A fresh skeleton for one character. Rest pose has no turns, so a bone's turn is directly the pose turn. */
export function makeSkeleton(data) {
  const B = data.bones.map(b => { const o = new T.Bone(); o.name = b.name; o.position.fromArray(b.pos); o.rotation.order = 'YXZ'; return o; });
  data.bones.forEach((b, i) => b.kids.forEach(k => B[i].add(B[k])));
  B[0].updateMatrixWorld(true);
  const by = {}; B.forEach(b => { by[b.name] = b; b.userData.rest = b.position.clone(); b.userData.restW = new T.Vector3().setFromMatrixPosition(b.matrixWorld); });
  return { bones: B, by, skeleton: new T.Skeleton(B) };
}
