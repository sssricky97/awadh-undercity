# four graphics levels on phones and tablets: Low (what ran best on Ricky's phone), Medium, High, Ultra (iPhone and iPad start here); too slow or a crash -> one level down by itself
import os
d=os.path.join(os.path.dirname(__file__),'..'); H=os.path.join(d,'head.html'); G_=os.path.join(d,'game.js')
s=open(G_).read(); h=open(H).read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:110]); s=s.replace(a,b)
r("antialias:!(coarse&&store.get('lr-gfx')!=='high')","antialias:!coarse")
i=s.index("const GFX=(()=>{"); j=s.index("\n",i)
s=s[:i]+"""/* phones and tablets: what each graphics level has. lite = compact city material, max = points per css point, px = most points in all, lod = how near a building must be for full detail and for the middle version */
const APPLE=/iPhone|iPad|iPod/.test(navigator.userAgent)||/Macintosh/.test(navigator.userAgent)&&navigator.maxTouchPoints>1,GTS=['low','med','high','ultra'],GTN={low:'Low',med:'Medium',high:'High',ultra:'Ultra'},WEAK=(navigator.deviceMemory||6)<6||(navigator.hardwareConcurrency||6)<6;
const TIER={low:{lite:1,max:1.7,px:1.5e6,lo:.6,at:WEAK?.8:1.05,trees:10,men:13,cars:11,ring:1,fog:.0039,sh:0,film:0,lod:[8,170],lodf:[-20,150]},med:{lite:1,max:1.9,px:1.9e6,lo:.8,at:1.1,trees:16,men:20,cars:14,ring:2,fog:.0032,sh:0,film:0,lod:[20,220],lodf:[0,180]},high:{lite:0,max:2,px:2.3e6,lo:.9,at:1.25,trees:22,men:26,cars:16,ring:2,fog:.0029,sh:1024,film:0,lod:[45,260],lodf:[20,240]},ultra:{lite:0,max:2,px:2.8e6,lo:1,at:1.5,trees:32,men:32,cars:18,ring:3,fog:.0024,sh:2048,film:1,lod:[95,320],lodf:[60,320]}};
const gSav=()=>store.get('lr-gfx2')||{};let GCRASH='',GFX=(()=>{if(coarse){let g=gSav().g;if(!TIER[g])g=APPLE?'ultra':'low';/* the last ride ended without a goodbye: the browser ran out of memory, so one level less */const l=store.get('lr-live');store.set('lr-live',null);if(l&&TIER[l.g]&&l.g===g&&g!=='low'&&Date.now()-l.t<864e5){g=GTS[GTS.indexOf(g)-1];store.set('lr-gfx2',{g,u:0});GCRASH=g}return g}const v=store.get('lr-gfx');return v==='low'||v==='med'||v==='high'||v==='ultra'?v:'high'})();let TR=TIER[GFX];
const tMax=t=>Math.min(devicePixelRatio||1,t.max,Math.max(.8,Math.sqrt(t.px/Math.max(1,innerWidth*innerHeight))));
const Q=coarse?{pr:Math.min(tMax(TR),TR.at),ring:TR.ring,trees:TR.trees,far:900,cars:TR.cars,men:TR.men}:{pr:Math.min(devicePixelRatio||1,GFX==='ultra'?2:GFX==='high'?1.5:GFX==='med'?1.25:1),ring:3,trees:44,far:1500,cars:30,men:44};"""+s[j:]
r("const LITE=coarse&&GFX!=='high';","let LITE=coarse&&!!TR.lite;")
r("new T.FogExp2(HAZE,coarse?.0030:.00205)","new T.FogExp2(HAZE,coarse?TR.fog:.00205)")
r("sun.castShadow=true;sun.shadow.mapSize.set(coarse?1024:2048,coarse?1024:2048);","sun.castShadow=!coarse||TR.sh>0;sun.shadow.mapSize.set(coarse?TR.sh||1024:2048,coarse?TR.sh||1024:2048);")
r("if(LITE)acProbe(","if(coarse)acProbe("); r("sky.renderOrder=LITE?90:-10;","sky.renderOrder=coarse?90:-10;")
r("if(LITE)m.customProgramCacheKey=()=>'L'+","if(coarse)m.customProgramCacheKey=()=>(LITE?'L':'F')+")
r("MATN=LITE?cityMat(","MATN=coarse?cityMat(")
r("LITE&&G.kind!=='dev'&&G.mode==='play'?LODR:LOD,","coarse?G.kind!=='dev'&&G.mode==='play'?TR.lod:TR.lodf:LOD,")
r("coarse&&nm==='rumi'?[-1e9,LOD[1]]:","coarse&&nm==='rumi'&&GFX!=='ultra'?[-1e9,TR.lodf[1]]:")
r("const LOD=coarse?[-20,150]:[95,320],LODR=[8,170];","const LOD=coarse?TR.lodf:[95,320];")
r("if(LITE)b.m.renderOrder","if(coarse)b.m.renderOrder"); r("if(LITE)m.renderOrder=-.05;","if(coarse)m.renderOrder=-.05;")
r("LITE&&!LMCUT","coarse&&!LMCUT"); r("if(LITE){UHZ.value","if(coarse){UHZ.value")
r("LITE&&CIN.q","coarse&&CIN.q",2)
r("if(LITE){if(slowT>.5)","if(coarse){if(slowT>.5)")
r("const CIN={keep:LITE&&store.get('lr-cin')===1,on:LITE?store.get('lr-cin')===1:store.get('lr-cin')!==0,","const CIN={keep:coarse&&store.get('lr-cin')===1,on:coarse?store.get('lr-cin')===1||TR.film&&store.get('lr-cin')!==0:store.get('lr-cin')!==0,")
r("PO.near=[pool(MD.tree,Q.trees),pool(MD.tree2,Q.trees)]","const NM=coarse?TIER.ultra.men:Q.men,NT=coarse?TIER.ultra.trees:Q.trees;/* room for the highest level, which can be chosen at any time */PO.near=[pool(MD.tree,NT),pool(MD.tree2,NT)]")
for a in("MD.m_uncle,Q.men)","MD.m_kurta,Q.men)","MD.l_kurta,Q.men*2)","MD.woman,Q.men)","MD.l_uncle,Q.men*2)"): r(a,a.replace("Q.men","NM"))
r("let PRMIN=GFX==='low'?.55:coarse?.62:.7,PRMAX=Q.pr;","let PRMIN=GFX==='low'?.55:.7,PRMAX=coarse?tMax(TR):Q.pr;")
# picture steps, with a level less when even the smallest picture is too slow
r("const PIC={lo:.6,cap:9,","const PIC={lo:TR.lo,bad:0,cap:9,")
r("const lo=f>1/42?PIC.lo:.78,v=","const lo=f>1/42||PIC.lo>.78?PIC.lo:.78,v=")
r("PIC.capT-=.5;PIC.hold-=.5;","PIC.capT-=.5;PIC.hold-=.5;/* ten slow seconds in a row at the smallest picture, or without the picture helping: one level less (a level picked by hand gets more patience) */if(GFX!=='low'&&f>(gSav().u?1/34:1/44)&&(Q.pr<=PIC.lo+.02||PIC.hold>0)){PIC.bad+=.5;if(PIC.bad>=10){tierTo(GTS[GTS.indexOf(GFX)-1]);store.set('lr-gfx2',{g:GFX,u:0});toast('Graphics '+GTN[GFX]+' kiya, taaki smooth chale',false,2600);return}}else PIC.bad=Math.max(0,PIC.bad-1);")
r("function picSet(v){","""/* change the level at once: numbers, shadows, haze, material and film look; the pictures and models are the same for all levels */
function tierTo(g){GFX=g;TR=TIER[g];LITE=!!TR.lite;Object.assign(Q,{ring:TR.ring,trees:TR.trees,cars:TR.cars,men:TR.men});scene.fog.density=TR.fog;sun.castShadow=TR.sh>0;if(TR.sh&&sun.shadow.mapSize.x!==TR.sh){sun.shadow.mapSize.set(TR.sh,TR.sh);sun.shadow.map?.dispose();sun.shadow.map=null}U.uLt.value=LITE?1:0;CIN.on=CIN.ok&&(CIN.keep||!!TR.film&&store.get('lr-cin')!==0);cinLab();
  for(const m of[MATLAND,MAT,MATN,MATI,MATL,MATW,MATS,MATP,MATR,MATIP,MATV,MATWP])m.needsUpdate=true;scene.traverse(o=>{for(const m of[].concat(o.material||[]))m.needsUpdate=true});warmed=-1;lastF=[1e9,1e9];Object.assign(PIC,{lo:TR.lo,bad:0,cap:9,capT:0,skip:2,calm:0,r:null,hold:0,up:0});PRMAX=tMax(TR);Q.pr=Math.min(PRMAX,TR.at);size();gfxSel()}
function picSet(v){""")
i=s.index("function autoSave(){"); j=s.index("/* phones: fullscreen, turn the phone")
s=s[:i]+"""function autoSave(){if(coarse)store.set('lr-auto2',{v:6,g:GFX,t:Date.now(),p:Math.round(Q.pr*100)/100})}
function liteOn(){U.uLt.value=1}
const gfxSel=()=>{$('gfx').value=GFX;$('gfxp').textContent='Graphics: '+GTN[GFX]};
if(coarse){U.uLt.value=LITE?1:0;const a=store.get('lr-auto2');if(a&&a.v===6&&a.g===GFX&&Date.now()-a.t<6048e5&&a.p>.4)Q.pr=clamp(a.p,TR.lo,PRMAX);size()}
const GLV={ultra:0,high:0,med:1,low:4};let GFXU=store.get('lr-gfxu')===1;if(GFXU&&GFX!=='low')PRMIN=Math.max(PRMIN,PRMAX*.8);
function gfxStep(n){if(n===1){Q.trees=10;Q.men=Math.round(Q.men*.6);Q.cars=Math.round(Q.cars*.7);lastF=[1e9,1e9]}if(n===2){Q.ring=Math.max(1,Q.ring-1);scene.fog.density*=1.3}if(n===3){sun.shadow.mapSize.set(1024,1024);sun.shadow.map?.dispose();sun.shadow.map=null}if(n===4)sun.castShadow=false}
function gfxTo(lv){while(level<lv){level++;gfxStep(level)}}
setTimeout(()=>{if(!coarse)gfxTo(GLV[GFX]);gfxSel();if(GCRASH)toast('Pichhli baar game achanak band hua tha, isliye graphics '+GTN[GCRASH]+' kar diya',false,4200)},0);
/* a ride that is still marked as running when the game opens again was cut off by the browser */
if(coarse){const live=()=>store.set('lr-live',G.mode==='play'&&!document.hidden?{g:GFX,t:Date.now()}:null);setInterval(live,4000);document.addEventListener('visibilitychange',live);addEventListener('pagehide',()=>store.set('lr-live',null))}
function gfxPick(v){if(coarse){tierTo(v);store.set('lr-gfx2',{g:v,u:1});warm();toast('Graphics: '+GTN[v]);return}GFX=v;store.set('lr-gfx',v);store.set('lr-gfxu',1);GFXU=true;const p=Math.min(devicePixelRatio||1,v==='ultra'?2:v==='high'?1.5:v==='med'?1.25:1);PRMAX=p;PRMIN=v==='low'?.55:Math.max(.7,p*.8);Q.pr=v==='low'?Math.min(Q.pr,p):p;U.uLt.value=0;size();gfxSel();const back=GLV[v]<level;gfxTo(GLV[v]);toast('Graphics '+GTN[v]+(back?': poora asar game dobara kholne pe':''))}
$('gfx').addEventListener('change',()=>{gfxPick($('gfx').value);$('gfx').blur()});$('gfxp').addEventListener('click',()=>{gfxPick(GTS[(GTS.indexOf(GFX)+1)%4]);$('gfxp').blur()});
"""+s[j:]
open(G_,'w').write(s)
def rh(a,b):
    global h; assert h.count(a)==1,(h.count(a),a[:90]); h=h.replace(a,b)
rh('<button id="pfps">FPS dikhao</button>','<button id="pfps">FPS dikhao</button><button id="gfxp">Graphics</button>')
import re
m=re.search(r'<select id="?gfx"?.*?</select>',h,re.S); assert m; o=m.group(0); print(o)
n=re.sub(r'>.*</select>','><option value="low">Low</option><option value="med">Medium</option><option value="high">High</option><option value="ultra">Ultra</option></select>',o,count=1,flags=re.S) if False else o[:o.index('>')+1]+'<option value="low">Low</option><option value="med">Medium</option><option value="high">High</option><option value="ultra">Ultra</option></select>'
h=h.replace(o,n); open(H,'w').write(h)
s=open(G_).read(); s=s.replace("document.hidden||f>.4)","document.hidden||f>1.2)"); open(G_,'w').write(s)
