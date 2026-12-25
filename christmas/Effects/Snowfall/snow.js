/* Snowfall for any scene. Not tied to a character or a map.
     const snow = new Snowfall(scene, { flakes: 9000, box: [46, 24, 46] });
     snow.set({ intensity: .7, wind: 3, gust: .5, size: 1 });
     each frame: snow.update(dt, camera);
   The flakes live in a box round the camera and wrap, all movement is done on the graphics card, one draw call.
   Lying snow: coverMaterial(material) once per floor/roof/prop material, then snow.cover goes 0..1 (grows by itself when settle > 0).
   Footprints: snow.print(x, y, z, yaw, length, width). */
const T = window.THREE;
export const COVER = { value: 0 };

/* snow lies on what looks up. Works on Standard, Lambert and Phong materials */
export function coverMaterial(m, o = {}) {
  const old = m.onBeforeCompile; const key = m.customProgramCacheKey ? m.customProgramCacheKey.bind(m) : () => '';
  m.onBeforeCompile = (s, r) => {
    if (old) old.call(m, s, r); s.uniforms.uCov = COVER; s.uniforms.uCk = { value: o.amount === undefined ? 1 : o.amount };
    s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nvarying vec3 vSw,vSn;').replace('#include <project_vertex>', '#include <project_vertex>\n{vec4 q=vec4(transformed,1.);vec3 nn=normal;\n#ifdef USE_INSTANCING\nq=instanceMatrix*q;nn=mat3(instanceMatrix)*nn;\n#endif\nvSw=(modelMatrix*q).xyz;vSn=normalize(mat3(modelMatrix)*nn);}');
    s.fragmentShader = s.fragmentShader.replace('#include <common>', `#include <common>
uniform float uCov,uCk;varying vec3 vSw,vSn;
float sh(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}
float sn(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(sh(i),sh(i+vec2(1,0)),f.x),mix(sh(i+vec2(0,1)),sh(i+vec2(1,1)),f.x),f.y);}
float sf(vec2 p){return sn(p)*.5+sn(p*2.1+7.)*.27+sn(p*4.3+3.)*.15+sn(p*17.)*.08;}
float cov(){float h=sf(vSw.xz*.55),u=smoothstep(.45,.9,vSn.y);float c=uCov*uCk;return u*smoothstep(1.-c*1.05,1.12-c*.92,h*.75+c*.35)*step(.002,c);}`)
      .replace('#include <map_fragment>', '#include <map_fragment>\nfloat sC=cov();{float t=sf(vSw.xz*2.3);diffuseColor.rgb=mix(diffuseColor.rgb,mix(vec3(.40,.45,.54),vec3(.50,.54,.61),t),sC);}');
    if (s.fragmentShader.includes('#include <roughnessmap_fragment>')) s.fragmentShader = s.fragmentShader.replace('#include <roughnessmap_fragment>', '#include <roughnessmap_fragment>\nroughnessFactor=mix(roughnessFactor,.72+.2*sn(vSw.xz*40.),sC);')
      .replace('#include <normal_fragment_maps>', '#include <normal_fragment_maps>\nif(sC>.01){vec2 e=vec2(.05,0.);float a=sf(vSw.xz*1.6),b=sf((vSw.xz+e.xy)*1.6),c=sf((vSw.xz+e.yx)*1.6);vec3 g=vec3(a-b,0.,a-c)*2.2*sC;normal=normalize(normal+(viewMatrix*vec4(g,0.)).xyz);}');
  };
  m.customProgramCacheKey = () => key() + 'snow'; m.needsUpdate = true; return m;
}

export class Snowfall {
  constructor(scene, o = {}) {
    this.o = { flakes: 9000, box: [46, 24, 46], intensity: .6, wind: 1.6, windDir: .6, gust: .5, size: 1, fall: 1.35, floor: 0, settle: 0, color: 0xf4f8ff, prints: 140, ...o };
    const n = this.n = this.o.flakes, p = new Float32Array(n * 3), k = new Float32Array(n * 4); for (let i = 0; i < n; i++) { p[i * 3] = Math.random(); p[i * 3 + 1] = Math.random(); p[i * 3 + 2] = Math.random(); const r = Math.random(); k[i * 4] = r < .62 ? .012 + Math.random() * .012 : r < .94 ? .022 + Math.random() * .02 : .045 + Math.random() * .035; k[i * 4 + 1] = Math.random(); k[i * 4 + 2] = Math.random(); k[i * 4 + 3] = Math.random(); }
    const g = new T.BufferGeometry(); g.setAttribute('position', new T.BufferAttribute(p, 3)); g.setAttribute('k', new T.BufferAttribute(k, 4)); g.boundingSphere = new T.Sphere(new T.Vector3(), 1e5);
    this.u = { uB: { value: new T.Vector3(...this.o.box) }, uO: { value: new T.Vector3() }, uC: { value: new T.Vector3() }, uT: { value: 0 }, uS: { value: 1 }, uP: { value: 800 }, uF: { value: 0 }, uCol: { value: new T.Color(this.o.color) }, uW: { value: new T.Vector3() }, uL: { value: 1 }, uMax: { value: 90 } };
    this.mat = new T.ShaderMaterial({ uniforms: this.u, transparent: true, depthWrite: false, vertexShader: `
attribute vec4 k;uniform vec3 uB,uO,uC,uW;uniform float uT,uS,uP,uF,uMax;varying float vA,vR,vZ;
void main(){vec3 p=position*uB+uO*vec3(.55+.9*k.y,.65+.75*k.y+k.x*9.,.55+.9*k.y);float a=uT*(.7+k.z*1.9)+k.w*6.283;p.xz+=vec2(sin(a),cos(a*.83))*(.12+.38*k.z);
 vec3 c=uC-uB*.5;p=c+mod(p-c,uB);vec3 e=abs(p-uC)/(uB*.5);float edge=1.-smoothstep(.78,1.,max(e.x,max(e.y,e.z)));
 vec4 m=viewMatrix*vec4(p,1.);gl_Position=projectionMatrix*m;float d=-m.z;float s=k.x*uS*uP/max(d,.1);vA=edge*smoothstep(.25,1.1,d)*smoothstep(uF-.02,uF+.18,p.y);vZ=clamp((k.x-.04)*20.,0.,1.);float f=clamp(s/1.6,.25,1.);vA*=f*mix(.95,.55,vZ);gl_PointSize=clamp(s,1.6,uMax);vR=k.w*6.283+uT*(k.z-.5)*3.;}`, fragmentShader: `
uniform vec3 uCol;uniform float uL;varying float vA,vR,vZ;void main(){vec2 q=gl_PointCoord*2.-1.;float r=length(q);if(r>1.)discard;float a=atan(q.y,q.x)+vR;float star=.72+.28*cos(a*6.);float s=mix(1.-smoothstep(.25,1.,r),(1.-smoothstep(.35*star,star,r))*.9,.45);float bo=1.-smoothstep(.55,1.,r);gl_FragColor=vec4(uCol*uL,vA*mix(s,bo*.6,vZ));
#include <encodings_fragment>
}` });
    this.pts = new T.Points(g, this.mat); this.pts.frustumCulled = false; this.pts.renderOrder = 5; scene.add(this.pts); this.scene = scene; this.t = Math.random() * 50; this.cover = 0; this.wind = new T.Vector3(); this.set({});
    if (this.o.prints) { const pg = new T.PlaneGeometry(1, 1, 1, 1); pg.rotateX(-Math.PI / 2); const c = document.createElement('canvas'); c.width = 64; c.height = 128; const x = c.getContext('2d'); x.filter = 'blur(3px)'; x.fillStyle = '#fff'; x.beginPath(); x.ellipse(32, 42, 17, 28, 0, 0, 7); x.ellipse(32, 98, 14, 17, 0, 0, 7); x.fill(); const t = new T.CanvasTexture(c); this.pm = new T.InstancedMesh(pg, new T.MeshBasicMaterial({ color: 0x3f4957, alphaMap: t, transparent: true, opacity: .5, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -3 }), this.o.prints); this.pm.frustumCulled = false; this.pm.count = 0; this.pi = 0; scene.add(this.pm); }
  }
  set(o) { Object.assign(this.o, o); const q = this.o; this.pts.geometry.setDrawRange(0, Math.floor(this.n * Math.max(0, Math.min(1, q.intensity)))); this.pts.visible = q.intensity > .003; this.u.uS.value = q.size; this.u.uF.value = q.floor; if (q.light !== undefined) this.u.uL.value = q.light; if (q.cover !== undefined) { this.cover = q.cover; delete q.cover; } return this; }
  /* wind right now, for hair, cloth or smoke */
  update(dt, cam, renderer) {
    if (dt > .1) dt = .1; this.t += dt; const q = this.o, t = this.t, g = 1 + q.gust * (Math.sin(t * .37) * .6 + Math.sin(t * .91 + 1.3) * .35 + Math.sin(t * 2.3 + .4) * .18), a = q.windDir + q.gust * .5 * Math.sin(t * .21);
    this.wind.set(Math.sin(a) * q.wind * g, 0, Math.cos(a) * q.wind * g); const O = this.u.uO.value; O.x += this.wind.x * dt; O.z += this.wind.z * dt; O.y -= q.fall * (1 + .10 * q.wind) * dt; this.u.uT.value = t; this.u.uC.value.setFromMatrixPosition(cam.matrixWorld);
    if (renderer) { this._s = this._s || new T.Vector2(); renderer.getDrawingBufferSize(this._s); this.u.uP.value = this._s.y / Math.tan(cam.fov * Math.PI / 360); this.u.uMax.value = this._s.y * .085; }
    if (q.settle) this.cover = Math.min(q.maxCover === undefined ? 1 : q.maxCover, this.cover + dt * q.settle * q.intensity); COVER.value = this.cover;
  }
  print(x, y, z, yaw, l, w) { if (!this.pm || this.cover < .25) return; const m = this._m || (this._m = new T.Matrix4()), e = this._e || (this._e = new T.Euler()), qn = this._q || (this._q = new T.Quaternion()); e.set(0, yaw + Math.PI, 0); m.compose(new T.Vector3(x, y + .012, z), qn.setFromEuler(e), new T.Vector3(w, 1, l)); this.pm.setMatrixAt(this.pi, m); this.pi = (this.pi + 1) % this.o.prints; this.pm.count = Math.min(this.o.prints, this.pm.count + 1); this.pm.instanceMatrix.needsUpdate = true; }
  dispose() { this.scene.remove(this.pts); this.pts.geometry.dispose(); this.mat.dispose(); if (this.pm) this.scene.remove(this.pm); }
}
