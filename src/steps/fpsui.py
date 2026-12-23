# FPS chip on the running game, bike settings as a slim see-through bar, no blur filters over the 3D picture on phones
import os
d=os.path.join(os.path.dirname(__file__),'..'); H=os.path.join(d,'head.html'); G=os.path.join(d,'game.js')
h=open(H).read(); s=open(G).read()
def rh(a,b):
    global h; assert h.count(a)==1,(h.count(a),a[:90]); h=h.replace(a,b)
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
i=h.index('#feel{position:fixed'); j=h.index('#feel .row button{font-size:15px}')+len('#feel .row button{font-size:15px}')
h=h[:i]+'''#feel{position:fixed;z-index:7;left:50%;top:max(56px,calc(env(safe-area-inset-top) + 50px));transform:translateX(-50%);width:min(440px,calc(100% - 24px));padding:7px 9px 5px;border-radius:16px;background:rgba(14,12,20,.62);border:1px solid rgba(255,255,255,.2);color:#fff;font-family:Outfit,"Baloo 2",system-ui,sans-serif;transition:opacity .4s,background .4s}
#feel[hidden]{display:none}#feel.dim{opacity:.5;background:rgba(14,12,20,.34)}
#feel .ft{display:flex;gap:6px;align-items:center}#ftabs{display:flex;gap:5px;overflow-x:auto;scrollbar-width:none;flex:1;-webkit-mask:linear-gradient(90deg,#000 88%,transparent);mask:linear-gradient(90deg,#000 88%,transparent);padding-right:26px}#ftabs::-webkit-scrollbar{display:none}
#feel button{all:unset;box-sizing:border-box;cursor:pointer;flex:none;min-height:32px;padding:0 12px;display:inline-flex;align-items:center;justify-content:center;border-radius:16px;background:rgba(255,255,255,.12);color:#fff;font:600 13px/1 Outfit,"Baloo 2",system-ui,sans-serif;white-space:nowrap}
#feel button[aria-pressed=true]{background:#ffc21a;color:#1c1418}#feel button:focus-visible{outline:2px solid #ffc21a;outline-offset:1px}#feel .fi{width:32px;padding:0;font-size:16px}
#feel label{display:none;grid-template-columns:1fr auto;align-items:center;column-gap:12px;font-weight:700;font-size:15px}#feel label.on{display:grid}#feel label>span{display:none}#feel output{grid-column:2;grid-row:1;min-width:70px;text-align:right;font-variant-numeric:tabular-nums}#feel input{grid-column:1;grid-row:1;width:100%;height:38px;accent-color:#ffc21a;margin:0;touch-action:none}
#fmore{display:flex;flex-wrap:wrap;gap:6px;padding:4px 0 5px;max-height:min(150px,38vh);overflow:auto}#fmore[hidden]{display:none}#sounds{display:contents}
#fpc{all:unset;box-sizing:border-box;cursor:pointer;pointer-events:auto;display:inline-flex;align-items:center;gap:6px;height:36px;padding:0 12px 0 11px;border-radius:18px;background:rgba(14,12,20,.46);border:1px solid rgba(255,255,255,.26);color:#fff;font:700 15px/1 Outfit,"Baloo 2",system-ui,sans-serif;font-variant-numeric:tabular-nums}#fpc[hidden]{display:none!important}#fpc i{width:8px;height:8px;border-radius:50%;background:#4be08a}#fpc.mid i{background:#ffc21a}#fpc.bad i{background:#ff5a5a}#fpc small{font-size:10px;font-weight:600;opacity:.75;letter-spacing:.04em}#fpc b{min-width:19px;text-align:right}#fpc:focus-visible{outline:2px solid #ffc21a}
.touch #hud #sys #fpc{display:inline-flex}
#fps{position:fixed;z-index:6;left:50%;bottom:max(4px,env(safe-area-inset-bottom));transform:translateX(-50%);max-width:calc(100% - 24px);padding:2px 10px;border-radius:9px;background:rgba(14,12,20,.42);color:#fff;font:500 11px/1.45 Outfit,"Baloo 2",system-ui,sans-serif;font-variant-numeric:tabular-nums;text-align:center;pointer-events:none}#fps[hidden]{display:none}
/* a blur over the moving 3D picture is drawn again in every frame and costs a phone more than the street itself */
.touch #nblur,.touch .call,.touch .ktpv,.touch .akof,.touch #rot,.touch #modes button,.touch #menu .picks{-webkit-backdrop-filter:none!important;backdrop-filter:none!important}.touch #modes button,.touch #menu .picks{background:rgba(30,22,34,.52)!important}.touch .call{background:rgba(24,18,30,.74)}'''+h[j:]
i=h.index('<aside id="feel" hidden>'); j=h.index('</aside>',i)+8
h=h[:i]+'''<aside id="feel" aria-label="Bike ka feel" hidden><div class="ft"><div id="ftabs"></div><button id="fmo" class="fi" aria-label="Aur settings" aria-expanded="false">⋯</button><button id="fclose" class="fi" aria-label="Band karo">✕</button></div><div id="sliders"></div>
<div id="fmore" hidden><button id="bcin">Film look: on</button><button id="bkamp">Screen kaampna: on</button><button id="bctl">Control</button><button id="freset">Reset</button><button id="fcopy">Copy settings</button><div id="sounds"></div></div></aside><div id="fps" aria-hidden="true" hidden></div>'''+h[j:]
rh('<div id="sys"><button id="brad">','<div id="sys"><button id="fpc" aria-label="FPS ki jaankari" hidden><i></i><b>60</b><small>FPS</small></button><button id="brad">')
rh('<button id="pfeel">Feel</button>','<button id="pfeel">Bike feel</button><button id="pfps">FPS dikhao</button>')
rh('.touch #psnd,.touch #pfeel{display:block}','.touch #psnd,.touch #pfeel{display:block}')
r('`<label for="s-${f[0]}">${f[1]}<output','`<label id="l-${f[0]}" for="s-${f[0]}"><span>${f[1]}</span><output')
r("const showFeel=()=>","""/* the settings bar: one slider at a time, over the running game, and it steps back when it isn't touched */
const FTN={top:'Speed',acc:'Pickup',brk:'Brake',turn:'Steering',smooth:'Handling',grip:'Grip',cam:'Camera',shake:'Jhatka'};
$('ftabs').innerHTML=FEEL.map(f=>`<button data-k="${f[0]}" aria-pressed="false" title="${f[1]}">${FTN[f[0]]}</button>`).join('');
const feelTab=k=>{for(const f of FEEL)$('l-'+f[0]).classList.toggle('on',f[0]===k);for(const b of $('ftabs').children)b.setAttribute('aria-pressed',b.dataset.k===k)};feelTab('top');
let feelT=0;const feelWake=()=>{$('feel').classList.remove('dim');clearTimeout(feelT);feelT=setTimeout(()=>{if($('fmore').hidden)$('feel').classList.add('dim')},2600)},feelShow=v=>{$('feel').hidden=!v;if(v)feelWake()};
$('ftabs').addEventListener('click',e=>{const b=e.target.closest('button');if(b)feelTab(b.dataset.k)});for(const n of['pointerdown','input','focusin'])$('feel').addEventListener(n,feelWake);
$('fmo').addEventListener('click',()=>{const m=$('fmore');m.hidden=!m.hidden;$('fmo').setAttribute('aria-expanded',!m.hidden);feelWake()});
/* the FPS chip: on or off from the pause sheet; a tap on it adds the line with the details */
const FPC={on:store.get('lr-fps')===1,more:false};function fpcUi(){$('fpc').hidden=!FPC.on;$('fps').hidden=!(FPC.on&&FPC.more);$('pfps').textContent=FPC.on?'FPS chhupao':'FPS dikhao'}
$('fpc').addEventListener('click',()=>{FPC.more=!FPC.more;fpcUi();$('fpc').blur()});$('pfps').addEventListener('click',()=>{FPC.on=!FPC.on;store.set('lr-fps',FPC.on?1:0);fpcUi()});fpcUi();
const showFeel=()=>""")
r("on('pfeel',()=>{pause(false);$('feel').hidden=false});on('bfeel',()=>{$('feel').hidden=!$('feel').hidden});","on('pfeel',()=>{pause(false);feelShow(true)});on('bfeel',()=>feelShow($('feel').hidden));")
r("const pf=PF.on||PF.ride||!$('feel').hidden;","const pf=PF.on||PF.ride||FPC.on&&FPC.more;")
a=s.index("if(fpsT>.5){$('fps').textContent="); b=s.index("fpsN=fpsT=0}",a)
s=s[:a]+"""if(fpsT>.5){if(FPC.on){const v=Math.round(fpsN/fpsT),e=$('fpc');e.children[1].textContent=v;e.className=v>=50?'':v>=35?'mid':'bad';if(FPC.more)$('fps').textContent=v+' FPS, picture '+Math.round(Q.pr/PRMAX*100)+'%'+(PF.pa&&!PF.on?' | '+ren.info.render.calls+' draws, '+(ren.info.render.triangles/1000|0)+'k, '+pfParts().split('\\n')[1]:'')+LOADT}"""+s[b:]
open(H,'w').write(h); open(G,'w').write(s)
h=open(H).read(); s=open(G).read()
rh('.touch #hud #sys #fpc{display:inline-flex}','.touch #hud #sys #fpc{display:inline-flex;position:absolute;right:calc(100% + 8px);top:0}.dcin #fps{display:none}')
rh('max-width:calc(100% - 24px);padding:2px 10px;border-radius:9px;background:rgba(14,12,20,.42);color:#fff;font:500 11px/1.45','white-space:nowrap;padding:0 8px;border-radius:7px;background:rgba(14,12,20,.42);color:#fff;font:500 10px/14px')
r("$('fps').textContent=v+' FPS, picture '+Math.round(Q.pr/PRMAX*100)+'%'+(PF.pa&&!PF.on?' | '+ren.info.render.calls+' draws, '+(ren.info.render.triangles/1000|0)+'k, '+pfParts().split('\\n')[1]:'')+LOADT","$('fps').textContent=fpcLine()")
r("function pfDraw(){","""function fpcLine(){const A=PF.pa,n=A&&A.n||1,k=q=>(A&&A[q]||0)/n,st=pfStats(PF.fr),c=['game','stream','trees','decals','pose','draw'].reduce((p,q)=>p+k(q),0),r=ren.info.render;PF.pa={n:0};return`picture ${Math.round(Q.pr/PRMAX*100)}% · ${r.calls} draws · ${r.triangles/1000|0}k · game ${(k('game')+k('stream')+k('trees')).toFixed(1)} pose ${k('pose').toFixed(1)} draw ${k('draw').toFixed(1)} · graphics ${Math.max(0,st.ms-c).toFixed(1)} of ${st.ms.toFixed(1)} ms · worst ${st.worst.toFixed(0)}${LOADT.replace(' | ',' · ').split(':')[0]}`}
function pfDraw(){""")
open(H,'w').write(h); open(G,'w').write(s)
s=open(G).read()
r("let dt=(now-last)/1000||0;last=now;","let dt=(now-last)/1000||0;last=now;const rdt=Math.min(dt,.25);/* the true frame time, for the counters */")
r("fpsN++;fpsT+=dt;","fpsN++;fpsT+=rdt;"); r("frames++;slowT+=dt;","frames++;slowT+=rdt;")
open(G,'w').write(s)
