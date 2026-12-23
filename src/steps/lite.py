# phones: a compact version of the city material (same look as the "light surfaces" mode), things drawn near to far, film look off unless asked for,
# fixed settings from the first second, and a picture size that follows the graphics chip
import os
p=os.path.join(os.path.dirname(__file__),'..','game.js'); s=open(p).read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:110]); s=s.replace(a,b)
r("const scene=new T.Scene(),cam=","const LITE=coarse&&GFX!=='high';/* phones get the compact city material, see liteF */\nconst scene=new T.Scene(),cam=")
# ambient light from six directions, read once from the sky map
r("scene.environment=pm.fromScene(es,0,1,3000).texture;ren.toneMapping=tm;","scene.environment=pm.fromScene(es,0,1,3000).texture;ren.toneMapping=tm;if(LITE)acProbe(scene.environment);")
r("function makeSky(im,o=TODS.din){","""/* the light a surface gets from the whole sky, for the six axis directions: phones mix these instead of filtering the sky map in every pixel */
const UAC={value:Array.from({length:6},()=>new T.Vector3())};
function acProbe(env){const h=env.image.height,mm=Math.log2(h)-2,m=new T.ShaderMaterial({defines:{ENVMAP_TYPE_CUBE_UV:'',CUBEUV_TEXEL_WIDTH:(1/(3*Math.max(Math.pow(2,mm),112))).toFixed(8),CUBEUV_TEXEL_HEIGHT:(1/h).toFixed(8),CUBEUV_MAX_MIP:mm.toFixed(1)},uniforms:{envMap:{value:env}},vertexShader:'void main(){gl_Position=vec4(position.xy,0.,1.);}',fragmentShader:'uniform sampler2D envMap;\\n#include <common>\\n#include <cube_uv_reflection_fragment>\\nvoid main(){int i=int(gl_FragCoord.x);vec3 d=i==0?vec3(1.,0.,0.):i==1?vec3(-1.,0.,0.):i==2?vec3(0.,1.,0.):i==3?vec3(0.,-1.,0.):i==4?vec3(0.,0.,1.):vec3(0.,0.,-1.);gl_FragColor=vec4(sqrt(clamp(textureCubeUV(envMap,d,1.).rgb/4.,0.,1.)),1.);}',depthTest:false,depthWrite:false,toneMapped:false});
  const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute([-1,-1,0,3,-1,0,-1,3,0],3));const q=new T.Mesh(g,m);q.frustumCulled=false;const S=new T.Scene();S.add(q);const rt=new T.WebGLRenderTarget(6,1,{depthBuffer:false}),tm=ren.toneMapping,b=new Uint8Array(24);ren.toneMapping=T.NoToneMapping;ren.setRenderTarget(rt);ren.render(S,new T.Camera());ren.readRenderTargetPixels(rt,0,0,6,1,b);ren.setRenderTarget(null);ren.toneMapping=tm;for(let i=0;i<6;i++)UAC.value[i].set(...[0,1,2].map(k=>(b[i*4+k]/255)**2*4*Math.PI));rt.dispose();m.dispose();g.dispose()}
function makeSky(im,o=TODS.din){""")
r("sky.renderOrder=-10;","sky.renderOrder=LITE?90:-10;")
r("const FOGF=`","""/* what the compact material changes: extras of the full one are compiled out, the old Husainabad road setts are only looked up near Rumi Darwaza (uHz),
   each point reads either the wall pictures or a photo and not both, sky light comes from uAC */
function liteF(f){const r=(a,b)=>{if(!f.includes(a)){console.warn('liteF',a.slice(0,50));return}f=f.replace(a,()=>b)};
  r('uniform float uN,fl,uLt;','uniform float uN,fl,uHz;uniform vec3 uAC[6];\\n#define uLt 1.\\n');r('{vec2 zq=vWP.xz','if(uHz>.5){vec2 zq=vWP.xz');
  r('vec3 tx=pow(mix(textureGrad(tc,vec3(uT,min(L,39.)),gX,gY).rgb,pA.rgb,isA),vec3(2.2));vec3 tm=mix(textureGrad(tn,vec3(uT,min(L,39.)),gX,gY).rgb,vec3(.5,.5,0.),isA);','vec3 tx,tm;if(isA>.5){tx=pA.rgb;tm=vec3(.5,.5,0.);}else{tx=textureGrad(tc,vec3(uT,L),gX,gY).rgb;tm=textureGrad(tn,vec3(uT,L),gX,gY).rgb;}tx=pow(tx,vec3(2.2));');
  f=f.replace(/if\\(pA\\.a<\\.5&&\\(abs\\(L-50\\.\\)[^;]*discard;/,m=>'\\n#ifndef SOLID\\n'+m+'\\n#endif\\n');
  r('iblIrradiance += getIBLIrradiance( geometry.normal );','{vec3 q=gN*gN;iblIrradiance+=(q.x*(gN.x>0.?uAC[0]:uAC[1])+q.y*(gN.y>0.?uAC[2]:uAC[3])+q.z*(gN.z>0.?uAC[4]:uAC[5]))*envMapIntensity;}');
  r('pow(sg,5.)*.30+pow(sg,32.)*.35','sg*sg*sg*sg*sg*.30+pow(sg,32.)*.35');return f}
const UHZ={value:1};
const FOGF=`""")
r(".replace('#include <color_fragment>','').replace('#include <fog_fragment>',FOGF)};",".replace('#include <color_fragment>','').replace('#include <fog_fragment>',FOGF);if(LITE){s.uniforms.uHz=UHZ;s.uniforms.uAC=UAC;s.fragmentShader=liteF(s.fragmentShader)}};if(LITE)m.customProgramCacheKey=()=>'L'+m.onBeforeCompile.toString().length;")
r("MAT=cityMat(),MATI=","MAT=cityMat(),MATN=LITE?cityMat({defines:{SOLID:1,PN:6}}):MAT,MATI=")
r("MAT.envMapIntensity=MATI","MAT.envMapIntensity=MATN.envMapIntensity=MATI")
r("tmp=[MATLAND,MAT,","tmp=[MATLAND,MAT,MATN,")
r("165);const m=new T.Mesh(g,MAT);","165);const m=new T.Mesh(g,MATN);if(LITE)m.renderOrder=-.05;")
r("&&!e.mat?MATL:MAT);","&&!e.mat?MATL:LITE&&!LMCUT.has(L[0])?MATN:MAT);")
r("const LOD=coarse?","const LMCUT=new Set(['rumi','gate','airport2','dino','fun','mega']);/* models with cut-out pictures (leaves, spokes) */\nconst LOD=coarse?")
r("b.m.castShadow=e<sh;","b.m.castShadow=e<sh;if(LITE)b.m.renderOrder=-.9+clamp(e,0,1200)/1500;")
# fixed settings from the start
r("GLV={high:0,med:1,low:4}","GLV={high:0,med:coarse?4:1,low:4}")
r("const CIN={on:store.get('lr-cin')!==0,","const CIN={keep:LITE&&store.get('lr-cin')===1,on:LITE?store.get('lr-cin')===1:store.get('lr-cin')!==0,")
# picture size follows the graphics chip
a=s.index("if(slowT>.5){const f=slowT/frames,cb="); b=s.index("}\n/* ================= race: ride to the glowing circle")
old=s[a:b]
s=s[:a]+"if(LITE){if(slowT>.5){picStep(slowT/frames,CPT.s/1000/frames);CPT.s=frames=slowT=0}}else "+old+s[b:]
r("function frame_(now){const c0=","""/* phones: `rest` is the frame time that isn't our code. While frames are late the picture shrinks in proportion to it, within a second or two; if three quarters of
   the points bring nothing the chip isn't the brake and the picture comes back; with calm frames it grows in small steps, and a step that fails closes that size for a while */
const PIC={lo:.5,cap:9,capT:0,skip:0,calm:0,r:null,hold:0,up:0};
function picSet(v){v=clamp(v,PIC.lo,PRMAX);if(Math.abs(v-Q.pr)<.008)return false;Q.pr=v;size();PIC.skip=1;autoSave();return true}
function picStep(f,c){if(G.mode!=='play'||document.hidden||f>.4){PIC.calm=0;return}if(PIC.skip>0){PIC.skip--;return}PIC.capT-=.5;PIC.hold-=.5;if(PIC.capT<0)PIC.cap=9;const rest=f-c;
  if(f>1/55){PIC.calm=0;if(PIC.up){PIC.cap=Q.pr*.97;PIC.capT=45;PIC.up=0;picSet(Q.pr/1.06);return}if(PIC.hold>0||rest<.007)return;
    if(!PIC.r)PIC.r={p:Q.pr,f};else if(Q.pr<PIC.r.p*.87&&f>PIC.r.f*.95){picSet(PIC.r.p);PIC.hold=60;PIC.r=null;return}
    picSet(Q.pr*clamp(Math.sqrt(Math.max(.004,.016-c)/rest),.74,.94))}
  else if(f<1/57){PIC.r=null;PIC.calm+=.5;if(PIC.calm>=3){PIC.calm=0;PIC.up=0;if(Q.pr*1.06<PIC.cap&&Q.pr<PRMAX-.01)PIC.up=picSet(Q.pr*1.06)?1:0}}else PIC.calm=0}
function frame_(now){const c0=""")
r("{v:3,t:Date.now(),","{v:4,t:Date.now(),")
r("Q.pr=Math.max(PRMIN,PRMAX*(a.v===3?a.p:Math.max(a.p,.74)));","Q.pr=Math.max(LITE?PIC.lo:PRMIN,PRMAX*(a.v===4?a.p:LITE?.72:a.p));")
r("size()}}\nconst GLV","size()}else if(LITE&&store.get('lr-gfxu')!==1){Q.pr=PRMAX*.72;size()}}\nconst GLV")
# where the old road is
r("lastF=[x,z];bhdSet();","lastF=[x,z];bhdSet();if(LITE){UHZ.value=Math.hypot(x+1768,z+2013)<1500?1:0}")
r("antialias:true,powerPreference:'high-performance'","antialias:!(coarse&&store.get('lr-gfx')!=='high')/* with triangles this small, edge smoothing makes a phone shade most points several times; the picture gets more points instead */,powerPreference:'high-performance'")
open(p,'w').write(s)
