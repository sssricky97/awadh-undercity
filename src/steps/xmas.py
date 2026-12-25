# Christmas stage: small switches in the game; the stage itself is christmas/Game/xmas.js and is only fetched when it is chosen
import re,sys
f='src/game.js';s=open(f).read()
def r(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(a[:90],c);s=s.replace(a,b)
# ---- the mode
r("tour:{n:'Lucknow darshan',t:'Nawabon ka shehar, aaram se.',go:'Start Tour'}};","tour:{n:'Lucknow darshan',t:'Nawabon ka shehar, aaram se.',go:'Start Tour'},xmas:{n:'Attack on Christmas',t:'Aasmaan se barf ke saath kuch aur bhi gir raha hai.',go:'Start Christmas'}};\nconst mdK=k=>k==='xmas'?'dev':k;")
r("$('keys').textContent=MN.k==='dev'?","$('keys').textContent=mdK(MN.k)==='dev'?")
r("function mnSet(k){if(k===MN.k&&MN.s===k){return}MN.k=k;","function mnSet(k){if(k===MN.k&&MN.s===mdK(k)&&!TN.xm===(k!=='xmas')){return}if(k==='xmas'&&MN.k!=='xmas'&&+$('place').value!==2){$('place').value=$('jump').value=2;mnClear();goTo(2);settle()}MN.k=k;")
r("function todMode(k){const dev=k==='dev',","function todMode(k){k=mdK(k);const dev=k==='dev',")
r("mnClear();MN.t=0;const k=MN.k;MN.s=k;MN.lm=null;","mnClear();MN.t=0;const k=mdK(MN.k),xm=MN.k==='xmas';MN.s=k;MN.lm=null;")
r("MN.s='';tnLoad().then(L=>{if(id!==MN.id||G.mode!=='menu')return;","MN.s='';Promise.all([tnLoad(),xm?xmLoad():0]).then(([L])=>{if(id!==MN.id||G.mode!=='menu')return;TN.xm=xm&&XM?1:0;")
r("const g=tnGiant(sc,b.x,b.z);MN.g=g;","if(TN.xm){MN.g=XM.menu(b);MN.g.tgt=TN.me;MN.g.ry=1.6;return}const g=tnGiant(sc,b.x,b.z);MN.g=g;")
r("{if(MN.k==='dev')mnScene(1)}).catch(()=>{$('rider')","{if(mdK(MN.k)==='dev')mnScene(1)}).catch(()=>{$('rider')")
r("store.set(MN.k==='dev'?'lr-todd':'lr-tod',k)","store.set(mdK(MN.k)==='dev'?'lr-todd':'lr-tod',k)")
r("for(const k of['play','tour','dev','race'])on(k,()=>{if(MN.k===k&&MN.s===k)return;mnSet(k)});","for(const k of['play','tour','dev','race','xmas'])on(k,()=>{if(MN.k===k&&MN.s===mdK(k))return;mnSet(k)});")
r("else begin(G.kind)});on('tomenu'","else begin(G.xm&&G.kind==='dev'?'xmas':G.kind)});on('tomenu'")
r("for(const id of['play','tour','dev','race','start'])$(id).disabled=false;LR.ready=true;","for(const id of['play','tour','dev','race','xmas','start'])$(id).disabled=false;LR.ready=true;")
r("trk('m_'+kind);raceOff();tnOff();if(kind==='dev'){if(TN.busy)return;TN.busy=1;","trk('m_'+kind);raceOff();tnOff();const xm=G.xm=kind==='xmas'&&!MP.on?1:0;kind=mdK(kind);if(kind==='dev'){if(TN.busy)return;TN.busy=1;")
r("Promise.all([tnLoad(),qyWait()]).then(([L])=>{TN.ls=L;o();begin2('dev')})","Promise.all([tnLoad(),qyWait(),xm?xmLoad():0]).then(([L])=>{TN.ls=L;TN.xm=xm&&XM?1:0;o();begin2('dev')})")
r("$('menu').dataset.m=MN.k;","$('menu').dataset.m=mdK(MN.k);")
# ---- the fight: same hero, other enemies
r("/* ================= menu: choose a mode and its own stage","""/* ================= Christmas stage: Krampus out of the sky and the giant Santa (christmas/Game/xmas.js). It gets the few things of the game it needs; hero, blades and strings stay exactly as they are ================= */
let XM=null,XMP=null;
const xmLoad=()=>XMP||(XMP=import(new URL('christmas/Game/xmas.js',document.baseURI).href).then(m=>m.make({T,scene,cam,ren,TN,TX,P,G,U,QYS,LR,TPK,WAVES,coarse,calm,rnd,rr,pick,clamp,lerp,damp,sst,wrap,ground,topAt,rdAt,rdAround,rdSweep,near,at,route,blockedAt:(x,z)=>topAt(x,z)>1.2,tnKnock,tnHurt,tnSnd,devSnd,tnSay,tnDust,tnRing,tnRubble,tnSpark,tnBurst,tnSlash,tnSeg,puff,rdCloud,quake,thump,slowmo,qySnd,toast,DF,mpF,rsPrey,cars,$,STARTS,gfx:()=>GFX,tod:()=>TOD,ac:()=>({AC,OUT,REV,mute}),clock:()=>clock})).then(x=>XM=x).catch(e=>{console.error(e);XMP=null;toast('Christmas stage load nahi hua, net dekho',true);throw e}));
const xmT=t=>TN.xm?t.replace(/Danav/g,'Krampus').replace(/danav/g,'Krampus'):t,tnWN=()=>TN.xm?XM.rounds:WAVES.length;

/* ================= menu: choose a mode and its own stage""")
r("const tnW=(g,b,x,y,z,o)=>{o.set(x,y,z)","const tnW=(g,b,x,y,z,o)=>{if(g.kx)return g.kx.at(b,x,y,z,o);o.set(x,y,z)")
r("function tnGPose(g,dt){const t=TN.t,","function tnGPose(g,dt){if(g.kx){g.kx.pose(dt);return}const t=TN.t,")
r("function tnRoar(g,T_=2.9,en=0){","function tnRoar(g,T_=2.9,en=0){if(g.kx){g.kx.roar();return}")
r("function tnGFx(g,dt){","function tnGFx(g,dt){if(g.kx)return;")
r("function tnGStep(g,dt){if(g.die){","function tnGStep(g,dt){if(g.kx){g.kx.step(dt);return}if(g.die){")
r("if(me||g.mid.distanceTo(TN.me.p)<75){TN.kg=g;TN.kt=4.4}","if(me||g.mid.distanceTo(TN.me.p)<75){TN.kg=g;TN.kt=g.kx&&!g.boss?1.3:4.4}")
r("function tnSpawn(){rsMove();","function tnSpawn(){if(TN.xm){XM.spawn();return}rsMove();")
r("if(!tnBless().length){TN.nx-=dt;if(TN.nx<0){if(TN.wave>=WAVES.length){","if(!tnBless().length&&!(TN.xm&&XM.left())){TN.nx-=dt;if(TN.nx<0){if(TN.wave>=tnWN()){")
r("tnBan('Fateh mubarak!','Qayamat tal gayi');cnAdd(100);setTimeout(()=>{if(G.kind==='dev'&&TN.on&&G.mode==='play')finish()},8200)}else{","tnBan('Fateh mubarak!',TN.xm?'Christmas bach gaya':'Qayamat tal gayi');cnAdd(100);setTimeout(()=>{if(G.kind==='dev'&&TN.on&&G.mode==='play')finish()},8200)}else{")
r("for(const g of TN.L)if((g.qy||g.rsv)&&!g.die)qyG(g,dt);else tnGStep(g,dt*(g.die?1:slow));","if(TN.xm)XM.step(dt*slow);for(const g of TN.L)if((g.qy||g.rsv)&&!g.die)qyG(g,dt);else tnGStep(g,dt*(g.die?1:slow));")
r("const R=TX.cb,S=TX.tr;R.n=S.n=0;mpDraw(dt);","const R=TX.cb,S=TX.tr;R.n=S.n=0;if(TN.xm)XM.draw(R,S,dt);mpDraw(dt);")
r("function tnOff(){kwOff();","function tnOff(){if(XM)XM.off();TN.xm=0;kwOff();")
r("qyBegin();drLoad();","qyBegin();if(TN.xm)XM.begin();else drLoad();")
r("function qyStep(dt){if(!QYS.on)return;QYS.ft+=dt;","function qyStep(dt){if(!QYS.on)return;if(TN.xm)return;QYS.ft+=dt;")
r("const qyNx=()=>QYS.on&&QYS.ph==='pre'?","const qyNx=()=>!TN.xm&&QYS.on&&QYS.ph==='pre'?")
# ---- words on the screen
r("'Round '+Math.max(1,TN.wave)+'/'+WAVES.length:'Round '+Math.max(1,TN.wave)+' / '+WAVES.length","'Round '+Math.max(1,TN.wave)+'/'+tnWN():'Round '+Math.max(1,TN.wave)+' / '+tnWN()")
r("const L=tnBless().length;const th=TCH();","const L=tnBless().length+(TN.xm?XM.left():0);const th=TCH();")
r("$('dkl').textContent=L?L+(th?' Danav':' Danav bache')","$('dkl').textContent=xmT(L?L+(th?' Danav':' Danav bache')")
r("':'Danav aane mein '+Math.max(1,Math.ceil(qyNx()))+' sec';","':'Danav aane mein '+Math.max(1,Math.ceil(qyNx()))+' sec');") if "':'Danav aane mein '" in s else r(":'Danav aane mein '+Math.max(1,Math.ceil(qyNx()))+' sec';",":'Danav aane mein '+Math.max(1,Math.ceil(qyNx()))+' sec');")
r("const t=(document.body.classList.contains('touch')?TNHT:TNH)[hi];","const t=xmT((document.body.classList.contains('touch')?TNHT:TNH)[hi]);")
r("$('oh').textContent=w?'Fateh mubarak!':d?'Danav jeet gaye!':'Yuddh ruka';$('big').textContent=TN.kills+' Danav giraaye';const b=Math.max(store.get('lr-devbest')||0,TN.kills);store.set('lr-devbest',b);","$('oh').textContent=xmT(w?'Fateh mubarak!':d?'Danav jeet gaye!':'Yuddh ruka');$('big').textContent=xmT(TN.kills+' Danav giraaye');const bk_=TN.xm?'lr-xmbest':'lr-devbest',b=Math.max(store.get(bk_)||0,TN.kills);store.set(bk_,b);")
r("[['Round',TN.wave+' / '+WAVES.length]","[['Round',TN.wave+' / '+tnWN()]")
r("['Sabse zyada Danav',b]]","[xmT('Sabse zyada Danav'),b]]")
# ---- snow lies on the town: only while uSn is above zero
r("uN:{value:0},lo:","uN:{value:0},uSn:{value:0},lo:")
r("'uN','lo','uH','uHd'])s.uniforms[k]=U[k];","'uN','lo','uH','uHd','uSn'])s.uniforms[k]=U[k];")
r("uniform float uTm;uniform float uN,fl,uLt;","uniform float uTm,uSn;uniform float uN,fl,uLt;")
r("gN=normalize(tt*nm.x+bb*nm.y+w*sqrt(max(.05,1.-dot(nm,nm))));","""gN=normalize(tt*nm.x+bb*nm.y+w*sqrt(max(.05,1.-dot(nm,nm))));
#ifndef SKIN
if(uSn>0.&&abs(L-31.)>.4&&(L<111.5||L>119.5)){float up=smoothstep(.45,.85,w.y),h=texture(tc,vec3(vWP.xz/19.,24.)).g*1.5*.6+texture(tc,vec3(vWP.zx/71.,24.)).g*1.5*.4,rd=L>20.5&&L<21.5||L>31.5&&L<32.5?.62:L>21.5&&L<23.5?.85:1.15,sn=up*smoothstep(1.-uSn*rd,1.32-uSn*rd,h+.18);if(abs(L-120.)<.4)sn=.55*uSn;vec3 sc=mix(vec3(.42,.48,.58),vec3(.66,.71,.79),clamp(h*1.2-.2,0.,1.));diffuseColor.rgb=mix(diffuseColor.rgb,sc,clamp(sn,0.,.94));gN=normalize(mix(gN,w,sn*.6));gG*=1.-sn*.75;if(uN>.5&&up>.5)gG=max(gG,(1.-sn)*.16);}
#endif
""")
open(f,'w').write(s)
f='src/head.html';s=open(f).read()
r('<button id="play" disabled aria-pressed="false">','<button id="xmas" disabled aria-pressed="false"><b>Attack on Christmas</b><span>Hazratganj mein barf, aasmaan se Krampus, saath mein Dark Santa</span></button><button id="play" disabled aria-pressed="false">')
r("#modes #play,#modes #race,#modes #tour,#modes #dev{background:rgba(255,253,246,.93)}","#modes #play,#modes #race,#modes #tour,#modes #dev,#modes #xmas{background:rgba(255,253,246,.93)}#modes #xmas[aria-pressed=true]{background:#1f5f8b}")
open(f,'w').write(s)
