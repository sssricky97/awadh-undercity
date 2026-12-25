/* Skin and hair materials shared by both characters. Lights, fog and shadows come from the scene, so they fit any map. */
const T = window.THREE;
/* moonlight on the edges, so dark fur stands out against a dark sky; black = off */
export const RIM = new T.Color(0, 0, 0);
export const WIND = { t: { value: 0 }, w: { value: new T.Vector3(.4, 0, .15) } };

export function skinMaterial(tex, mat, opt = {}) {
  const p = mat.pbrMetallicRoughness, col = tex[p.baseColorTexture.index], nor = tex[mat.normalTexture.index], rou = tex[p.metallicRoughnessTexture.index];
  col.encoding = T.sRGBEncoding;
  const m = new T.MeshStandardMaterial({ map: col, normalMap: opt.plain ? null : nor, roughnessMap: rou, metalnessMap: opt.metal ? rou : null, metalness: opt.metal ? 1 : 0, roughness: 1, envMapIntensity: opt.env === undefined ? 1 : opt.env });
  if (mat.emissiveTexture) { const e = tex[mat.emissiveTexture.index]; e.encoding = T.sRGBEncoding; m.emissiveMap = e; m.emissive.set(0xffffff); m.emissiveIntensity = 1; }
  addFade(m, null); return m;
}

/* Hair cards: cut-out locks, colour per vertex, tip moves in the wind, light wraps round so it looks soft */
export function hairMaterial(tex, mat, opt = {}) {
  const a = tex[mat.pbrMetallicRoughness.baseColorTexture.index];
  a.generateMipmaps = true;
  const m = new T.MeshStandardMaterial({ map: a, vertexColors: true, roughness: opt.rough || .78, metalness: 0, side: T.DoubleSide, alphaTest: .4, alphaToCoverage: !!opt.msaa, envMapIntensity: opt.env === undefined ? 1 : opt.env });
  m.userData.hair = true; addFade(m, opt); return m;
}

/* fade: 0 = whole, 1 = gone (smoky black edge) for vanishing. hurt: short red flash. cold: frost on upward faces. */
function addFade(m, hair) {
  const opt = hair || {};
  m.userData.u = { uFade: { value: 0 }, uHurt: { value: 0 }, uFrost: { value: 0 }, uRim: { value: RIM }, uT: WIND.t, uW: WIND.w };
  m.onBeforeCompile = s => {
    Object.assign(s.uniforms, m.userData.u);
    s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nuniform float uT;uniform vec3 uW;varying vec3 vRp;')
      .replace('#include <color_vertex>', hair ? 'vColor=vec4(color.rgb,1.);' : '#include <color_vertex>')
      .replace('#include <skinning_vertex>', '#include <skinning_vertex>\nvRp=position;' + (hair ? 'float kt=color.a*color.a;float ph=dot(position,vec3(7.,5.,9.));transformed+=(uW*(.5+.5*sin(uT*2.1+ph))+vec3(sin(uT*3.3+ph*1.7),0.,cos(uT*2.7+ph))*.12*length(uW))*kt*.045;' : ''));
    s.fragmentShader = s.fragmentShader.replace('#include <common>', `#include <common>
uniform float uFade,uHurt,uFrost;uniform vec3 uRim;varying vec3 vRp;
float hq(vec3 p){return fract(sin(dot(floor(p),vec3(12.9898,78.233,37.719)))*43758.5453);}`)
      .replace('#include <alphatest_fragment>', (hair ? 'float cov=diffuseColor.a;float px=fwidth(vUv.y)*512.;cov*=1.+max(0.,log2(max(px,1.)))*.3;' + (opt.msaa ? 'cov=clamp((cov-.38)/max(fwidth(cov),.08)+.5,0.,1.);if(cov<.02)discard;diffuseColor.a=cov;' : 'if(cov<.38)discard;diffuseColor.a=1.;') : '') + `
float fN=hq(vRp*46.)*.55+hq(vRp*17.)*.45;if(fN<uFade*1.08-.02)discard;float fE=uFade>0.?smoothstep(.16,.0,fN-uFade*1.08+.02):0.;diffuseColor.rgb*=1.-fE;`)
      .replace('#include <normal_fragment_maps>', '#include <normal_fragment_maps>\n' + (hair ? 'if(!gl_FrontFacing)normal=-normal;' : '') + 'if(uFrost>0.){float up=inverseTransformDirection(normal,viewMatrix).y;float fr=uFrost*smoothstep(.25,.95,up)*(.35+.65*hq(vRp*210.))*(.5+.5*hq(vRp*23.));diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.78,.83,.90),clamp(fr,0.,.85));}')
      .replace('#include <emissivemap_fragment>', '#include <emissivemap_fragment>\n{vec3 rN=normalize(normal);float rn=1.-abs(dot(rN,normalize(vViewPosition))),kl=max(0.,dot(rN,normalize(vec3(-.5,.55,.65))));totalEmissiveRadiance+=uRim*(.03+rn*rn*rn*.22+diffuseColor.rgb*(1.1+5.2*kl*kl));}').replace('#include <dithering_fragment>', '#include <dithering_fragment>\ngl_FragColor.rgb=mix(gl_FragColor.rgb,vec3(.55,.03,.02),uHurt*.35);');
  };
  m.customProgramCacheKey = () => (hair ? 'xhair' + (opt.msaa ? 1 : 0) : 'xskin');
}
export function fadeAll(list, k) { for (const m of list) m.userData.u.uFade.value = k; }
export function frostAll(list, k) { for (const m of list) m.userData.u.uFrost.value = k; }
export function hurtAll(list, k) { for (const m of list) m.userData.u.uHurt.value = k; }
