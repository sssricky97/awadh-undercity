const OK_ORIG=/^https:\/\/((?:www\.)?awadhundercity\.com|(?:[a-z0-9-]+\.)?awadhundercity\.pages\.dev|sssricky97\.github\.io|[a-z0-9-]+\.claudeusercontent\.com|claude\.ai)$/;
const day=()=>new Date(Date.now()+5.5*3600e3).toISOString().slice(0,10);
const cors=o=>({'Access-Control-Allow-Origin':o&&OK_ORIG.test(o)?o:'https://sssricky97.github.io','Access-Control-Allow-Methods':'GET,POST,OPTIONS','Access-Control-Allow-Headers':'Content-Type','Vary':'Origin'});
const J=(d,h,s=200)=>new Response(JSON.stringify(d),{status:s,headers:{...h,'Content-Type':'application/json','Cache-Control':'no-store'}});
const id=v=>typeof v==='string'&&/^[a-z0-9]{8,40}$/.test(v)?v:null;
const evn=v=>typeof v==='string'&&/^[a-z0-9_]{1,24}$/.test(v)?v:null;
async function bump(db,d,name,n=1){await db.prepare('INSERT INTO ev(day,name,n) VALUES(?1,?2,?3) ON CONFLICT(day,name) DO UPDATE SET n=n+?3').bind(d,name,n).run()}
async function likes(db){const r=await db.prepare('SELECT COUNT(*) c FROM likes').first();return r?r.c:0}
/* written feedback: at most 200 characters, mail addresses, links and longer numbers are taken out before anything is kept */
const FBK=['place','bike','friend','danav','slow','ctrl'];
const clean=v=>typeof v==='string'?v.normalize('NFC').replace(/[\u0000-\u001f\u007f-\u009f\u200b\u200e\u200f\u2028-\u202e\u2066-\u2069\ufeff]/g,' ').replace(/\S+@\S+/g,'[hataya]').replace(/(https?:\/\/|www\.)\S+/gi,'[hataya]').replace(/\+?\p{Nd}(?:[\s().-]*\p{Nd}){6,}/gu,'[hataya]').replace(/\s+/g,' ').trim().slice(0,200):'';
let fbOk=0;async function fbTable(db){if(fbOk)return;await db.prepare('CREATE TABLE IF NOT EXISTS fbt(id INTEGER PRIMARY KEY AUTOINCREMENT,day TEXT,at INTEGER,uid TEXT,k TEXT,t TEXT,p INTEGER)').run();fbOk=1}
function page(D){return `<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><meta name="theme-color" content="#070a14"><title>Awadh Undercity · Analytics</title>
<style>
:root{--bg:#070a14;--ink:#eef1f8;--mut:#8b93ab;--line:rgba(255,255,255,.09);--gold:#ffc21a;--teal:#2dd4bf;--pink:#f472b6;--blue:#60a5fa;--green:#34d399}
*{box-sizing:border-box}html{background:var(--bg)}
body{margin:0;color:var(--ink);font:15px/1.45 Inter,system-ui,-apple-system,Segoe UI,Roboto,sans-serif;background:radial-gradient(1200px 600px at 10% -10%,rgba(255,194,26,.12),transparent 60%),radial-gradient(900px 500px at 110% 10%,rgba(45,212,191,.10),transparent 60%),var(--bg);min-height:100vh}
main{max-width:980px;margin:auto;padding:22px 16px 48px}
header{display:flex;align-items:flex-end;justify-content:space-between;gap:12px;flex-wrap:wrap;margin-bottom:18px}
.brand small{display:block;letter-spacing:.28em;font-size:11px;color:var(--gold);font-weight:700}
h1{margin:2px 0 0;font-size:26px;font-weight:800;letter-spacing:-.01em;background:linear-gradient(180deg,#fff,#c9cfdf);-webkit-background-clip:text;background-clip:text;color:transparent}
.live{display:flex;align-items:center;gap:8px;font-size:13px;color:var(--mut)}
.dot{width:9px;height:9px;border-radius:50%;background:var(--green);box-shadow:0 0 0 0 rgba(52,211,153,.6);animation:pulse 1.8s infinite}
@keyframes pulse{70%{box-shadow:0 0 0 10px rgba(52,211,153,0)}100%{box-shadow:0 0 0 0 rgba(52,211,153,0)}}
.btn{border:1px solid var(--line);background:rgba(255,255,255,.05);color:var(--ink);border-radius:8px;padding:6px 12px;font:600 13px inherit;cursor:pointer}
.card{position:relative;overflow:hidden;border-radius:14px;padding:16px;background:linear-gradient(150deg,rgba(255,255,255,.085),rgba(255,255,255,.02) 55%);border:1px solid var(--line);box-shadow:inset 0 1px 0 rgba(255,255,255,.12),0 10px 30px rgba(0,0,0,.35);opacity:0;transform:translateY(12px);animation:up .6s cubic-bezier(.2,.8,.2,1) forwards}
.card::after{content:"";position:absolute;top:0;left:-60%;width:40%;height:100%;background:linear-gradient(100deg,transparent,rgba(255,255,255,.08),transparent);transform:skewX(-18deg);animation:sheen 1.6s .5s ease-out forwards}
@keyframes up{to{opacity:1;transform:none}}@keyframes sheen{to{left:130%}}
.kpis{display:grid;grid-template-columns:repeat(auto-fit,minmax(128px,1fr));gap:12px}
.kpi .v{font-size:30px;font-weight:800;letter-spacing:-.02em;font-variant-numeric:tabular-nums}.kpi .l{color:var(--mut);font-size:13px;margin-top:2px}
.kpi .v.gold{color:var(--gold)}.kpi .v.teal{color:var(--teal)}.kpi .v.pink{color:var(--pink)}.kpi .v.blue{color:var(--blue)}.kpi .v.green{color:var(--green)}
h2{font-size:15px;margin:0 0 12px;font-weight:700;color:#dfe3ee;display:flex;justify-content:space-between;align-items:baseline}h2 span{font-weight:500;font-size:12px;color:var(--mut)}
.grid2{display:grid;grid-template-columns:1fr;gap:12px;margin-top:12px}@media(min-width:760px){.grid2{grid-template-columns:1fr 1fr}}
.rings{display:grid;grid-template-columns:repeat(auto-fit,minmax(130px,1fr));gap:12px;margin-top:12px}
.ring{display:flex;flex-direction:column;align-items:center;text-align:center}
.ring svg{width:112px;height:112px;transform:rotate(-90deg);overflow:visible}.ring circle{fill:none;stroke-width:10}.ring .bgc{stroke:rgba(255,255,255,.08)}
.ring .fg{stroke-linecap:round;transition:stroke-dashoffset 1.6s cubic-bezier(.2,.8,.2,1);filter:drop-shadow(0 0 6px currentColor)}
.ring .in{position:relative;width:112px;height:112px}.ring .pc{position:absolute;inset:0;display:grid;place-items:center;font-size:22px;font-weight:800;font-variant-numeric:tabular-nums}
.ring .l{font-size:13px;color:#dfe3ee;margin-top:8px;font-weight:600}.ring .s{font-size:12px;color:var(--mut)}
.chart{display:flex;align-items:flex-end;gap:6px;height:170px;padding-top:18px}
.col{flex:1;display:flex;flex-direction:column;align-items:center;justify-content:flex-end;height:100%;min-width:0}
.bar{width:100%;max-width:34px;border-radius:6px 6px 2px 2px;background:linear-gradient(180deg,#ffd75e,#e09a00);height:0;transition:height 1.2s cubic-bezier(.2,.8,.2,1);box-shadow:0 0 12px rgba(255,194,26,.25),inset 0 1px 0 rgba(255,255,255,.5);position:relative}
.bar.dim{background:linear-gradient(180deg,rgba(255,255,255,.22),rgba(255,255,255,.08));box-shadow:none}
.bar b{position:absolute;top:-18px;left:50%;transform:translateX(-50%);font-size:11px;color:#fff;font-weight:700}
.col i{font-style:normal;font-size:11px;color:var(--mut);margin-top:6px}
.hb{margin:10px 0}.hb .t{display:flex;justify-content:space-between;font-size:13.5px;margin-bottom:5px}.hb .t b{font-variant-numeric:tabular-nums}.hb .t span{color:var(--mut);font-size:12px;margin-left:6px}
.track{height:10px;border-radius:6px;background:rgba(255,255,255,.07);overflow:hidden}.fill{height:100%;width:0;border-radius:6px;transition:width 1.3s cubic-bezier(.2,.8,.2,1);box-shadow:0 0 10px currentColor}
.funnel .hb .fill{background:linear-gradient(90deg,#2dd4bf,#60a5fa);color:rgba(45,212,191,.5)}
.fbb{display:flex;gap:8px;flex-wrap:wrap;margin-bottom:6px}.fbb select{flex:1;min-width:0;max-width:320px}.fbb option{color:#111}.btn:disabled{opacity:.45}.fbi{padding:10px 0;border-top:1px solid var(--line)}.fbi small{color:var(--mut);font-size:12px}.fbi p{margin:3px 0 0;overflow-wrap:anywhere}#fbm{margin-top:8px}
.foot{color:var(--mut);font-size:12px;text-align:center;margin-top:22px}
@media(prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important}.card{opacity:1;transform:none}}
</style></head><body><main id="m"></main>
<script>const D=${JSON.stringify(D).replace(/</g,'\\u003c')};
(function(){
var T={};D.tot.forEach(function(r){T[r.name]=r.n});var by={};D.rows.forEach(function(r){(by[r.day]=by[r.day]||{})[r.name]=r.n});var td=by[D.today]||{};
var g=function(k){return T[k]||0},f=function(n){return Math.round(n||0).toLocaleString('en-IN')},pc=function(a,b){return b?Math.round(a/b*100):0};
var esc=function(s){return String(s).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})};
var days=[];for(var i=13;i>=0;i--)days.push(new Date(Date.now()+5.5*36e5-i*864e5).toISOString().slice(0,10));
var mx=Math.max.apply(null,[1].concat(days.map(function(d){return(by[d]||{}).players||0})));
var plays=g('start'),phone=g('d_phone'),pcN=g('d_pc'),dev=phone+pcN,shares=g('share');
var cc=Object.keys(T).filter(function(k){return k.indexOf('cc_')===0}).map(function(k){return[k.slice(3).toUpperCase(),T[k]]}).sort(function(a,b){return b[1]-a[1]});
var ccTot=cc.reduce(function(a,c){return a+c[1]},0),india=(cc.filter(function(c){return c[0]==='IN'})[0]||[0,0])[1];
var dn=null;try{dn=new Intl.DisplayNames(['en'],{type:'region'})}catch(e){}
var flag=function(c){return /^[A-Z]{2}$/.test(c)&&c!=='XX'?String.fromCodePoint.apply(null,[].map.call(c,function(x){return 127397+x.charCodeAt(0)})):'🌐'};
var K=function(v,l,c,d){return '<div class="card kpi" style="animation-delay:'+d+'ms"><div class="v '+c+'" data-n="'+v+'">0</div><div class="l">'+l+'</div></div>'};
var R=function(p,l,s,col,d){var C=2*Math.PI*46;return '<div class="card ring" style="animation-delay:'+d+'ms"><div class="in"><svg viewBox="0 0 112 112"><circle class="bgc" cx="56" cy="56" r="46"/><circle class="fg" cx="56" cy="56" r="46" stroke="'+col+'" style="color:'+col+'" stroke-dasharray="'+C+'" stroke-dashoffset="'+C+'" data-p="'+p+'"/></svg><div class="pc" data-n="'+p+'" data-s="%">0%</div></div><div class="l">'+l+'</div><div class="s">'+s+'</div></div>'};
var HB=function(name,n,tot,col){return '<div class="hb"><div class="t"><span style="margin:0;color:#dfe3ee;font-size:13.5px">'+name+'</span><b>'+f(n)+'<span>'+pc(n,tot)+'%</span></b></div><div class="track"><div class="fill" data-w="'+pc(n,tot)+'" style="background:'+col+';color:'+col+'"></div></div></div>'};
var modes=[['🎄 Attack on Christmas',g('m_xmas'),'linear-gradient(90deg,#ef4444,#22c55e)'],['Raat-e-Qayamat · Giant battle',g('m_dev'),'linear-gradient(90deg,#f472b6,#a855f7)'],['Street Race',g('m_race'),'linear-gradient(90deg,#ffd75e,#f59e0b)'],['Lucknow Tour',g('m_tour'),'linear-gradient(90deg,#2dd4bf,#0ea5e9)'],['Delivery',g('m_play'),'linear-gradient(90deg,#34d399,#16a34a)']].sort(function(a,b){return b[1]-a[1]});
var mTot=modes.reduce(function(a,m){return a+m[1]},0);
var upd=new Date(Date.now()+5.5*36e5).toISOString().slice(11,16);
var h='<header><div class="brand"><small>AWADH UNDERCITY</small><h1>Player Analytics</h1></div><div class="live"><span class="dot"></span>Live · updated '+upd+' IST <button class="btn" onclick="location.reload()">Refresh</button></div></header>';
h+='<div class="kpis">'+K(td.players||0,'Players today','gold',0)+K(D.all,'Total players','teal',60)+K(td.start||0,'Plays today','blue',120)+K(D.likes,'Likes','pink',180)+K(shares,'Shares','green',240)+K(D.all?(plays/D.all).toFixed(1):0,'Plays per player','',300)+'</div>';
h+='<div class="rings">'+R(pc(phone,dev),'Mobile players',f(phone)+' of '+f(dev),'#60a5fa',350)+R(pc(india,ccTot),'From India',f(india)+' of '+f(ccTot),'#ffc21a',410)+R(pc(g('race_done'),g('m_race')),'Races finished',f(g('race_done'))+' of '+f(g('m_race'))+' started','#2dd4bf',470)+R(pc(D.likes,D.all),'Like rate',f(D.likes)+' likes','#f472b6',530)+'</div>';
h+='<div class="card" style="margin-top:12px;animation-delay:560ms"><h2>Players · last 14 days <span>IST</span></h2><div class="chart">'+days.map(function(d){var v=(by[d]||{}).players||0;return '<div class="col"><div class="bar'+(d===D.today?'':' dim')+'" data-h="'+(v/mx*100)+'">'+(v?'<b>'+v+'</b>':'')+'</div><i>'+d.slice(8)+'</i></div>'}).join('')+'</div></div>';
h+='<div class="card" style="margin-top:12px;animation-delay:590ms;border-color:rgba(239,68,68,.35)"><h2>🎄 Attack on Christmas · Hazratganj <span>from 25 Dec</span></h2><div class="kpis" style="grid-template-columns:repeat(auto-fit,minmax(110px,1fr))">'+[[td.m_xmas||0,'Plays today','gold'],[g('m_xmas'),'Plays all time','green'],[D.xp||0,'Different players*','pink'],[pc(td.m_xmas||0,td.start||0),'% of today\\u2019s plays','blue']].map(function(k){return '<div class="kpi"><div class="v '+k[2]+'" data-n="'+k[0]+'">0</div><div class="l">'+k[1]+'</div></div>'}).join('')+'</div><p style="color:var(--mut);font-size:12px;margin:10px 0 0">* Counted from 25 Dec afternoon; earlier plays are only in Plays</p></div>';
h+='<div class="grid2"><div class="card" style="animation-delay:620ms"><h2>Game modes <span>all time</span></h2>'+modes.map(function(m){return HB(m[0],m[1],mTot,m[2])}).join('')+'</div>';
h+='<div class="card funnel" style="animation-delay:680ms"><h2>Races &amp; Paul <span>all time</span></h2>'+HB('Races started',g('m_race'),g('m_race'),'linear-gradient(90deg,#2dd4bf,#60a5fa)')+HB('Races finished',g('race_done'),g('m_race'),'linear-gradient(90deg,#2dd4bf,#60a5fa)')+HB('Races won',g('race_win'),g('m_race'),'linear-gradient(90deg,#ffd75e,#f59e0b)')+HB('Paul races',g('ak_race'),g('m_race'),'linear-gradient(90deg,#f472b6,#a855f7)')+HB('Green bike won',g('ak_ng'),Math.max(1,g('ak_race')),'linear-gradient(90deg,#34d399,#16a34a)')+'</div></div>';
h+='<div class="card" style="margin-top:12px;animation-delay:710ms"><h2>👥 Multiplayer · Doston ke saath <span>today '+f(td.mp_join||0)+' joined · '+f(td.mp_go||0)+' played</span></h2>'+HB('Joined a room',g('mp_join'),g('mp_join'),'linear-gradient(90deg,#f472b6,#a855f7)')+HB('Played a battle together',g('mp_go'),g('mp_join'),'linear-gradient(90deg,#a855f7,#60a5fa)')+'<p style="color:var(--mut);font-size:12px;margin:6px 0 0">Counted once per player each time</p></div>';
h+='<div class="card funnel" style="margin-top:12px;animation-delay:725ms"><h2>Paul ki 3 races <span>won of started</span></h2>'+[['Race 1 · ₹50,000',1],['Race 2 · ₹1,00,000',2],['Race 3 · Paul vs you · Green bike',3]].map(function(r){return HB(r[0]+' <span style="color:var(--mut);font-size:12px;margin:0">('+f(g('ak_s'+r[1]))+' started)</span>',g('ak_w'+r[1]),g('ak_s'+r[1]),['','linear-gradient(90deg,#ffd75e,#f59e0b)','linear-gradient(90deg,#f472b6,#a855f7)','linear-gradient(90deg,#34d399,#16a34a)'][r[1]])}).join('')+'<p style="color:var(--mut);font-size:12px;margin:6px 0 0">Counting from 22 Dec</p></div>';
var fb=[['🏛️ Lucknow ki aur jagah','place'],['🏍️ Nayi gaadiyan','bike'],['👥 Doston ke saath aur khel','friend'],['👹 Naye danav, nayi kahani','danav'],['📱 Mere phone par atakta hai','slow'],['🎮 Chalana mushkil hai','ctrl']].map(function(r){return[r[0],g('fb_'+r[1]),td['fb_'+r[1]]||0,r[1]]}).sort(function(a,b){return b[1]-a[1]}),fbT=fb.reduce(function(a,r){return a+r[1]},0),fbD=fb.reduce(function(a,r){return a+r[2]},0);
h+='<div class="card" style="margin-top:12px;animation-delay:730ms"><h2>💬 Feedback · aage kya chahiye <span>today '+f(fbD)+' · all time '+f(fbT)+'</span></h2>'+(fbT?fb.map(function(r){return HB(r[0],r[1],fbT,'linear-gradient(90deg,#ffd75e,#f472b6)')}).join(''):'<p style="color:var(--mut)">No feedback yet</p>')+'<p style="color:var(--mut);font-size:12px;margin:6px 0 0">One count per choice and phone</p></div>';
h+='<div class="card" style="margin-top:12px;animation-delay:735ms"><h2>✍️ Likha hua feedback <span id="fbn"></span></h2><div class="fbb"><select id="fbs" class="btn" aria-label="Kaunsa feedback"></select><button id="fbc" class="btn" type="button">⬇ CSV</button></div><div id="fbw"></div><button id="fbm" class="btn" type="button" hidden>Aur dikhao</button></div>';
h+='<div class="grid2"><div class="card" style="animation-delay:740ms"><h2>Devices</h2>'+HB('📱 Phone',phone,dev,'linear-gradient(90deg,#60a5fa,#6366f1)')+HB('💻 Laptop / PC',pcN,dev,'linear-gradient(90deg,#94a3b8,#64748b)')+'</div>';
h+='<div class="card" style="animation-delay:800ms"><h2>Countries</h2>'+(cc.length?cc.slice(0,6).map(function(c){var nm=c[0];try{nm=(dn&&dn.of(c[0]))||c[0]}catch(e){}return HB(flag(c[0])+' '+esc(nm),c[1],ccTot,'linear-gradient(90deg,#ffd75e,#f59e0b)')}).join(''):'<p style="color:var(--mut)">No visits yet</p>')+'</div></div>';
h+='<p class="foot">Bots and test visits are not counted · No names or IPs are stored</p>';
document.getElementById('m').innerHTML=h;
(function(){
 var L=D.fbt||[],N={};fb.forEach(function(r){N[r[3]]=r[0]});var $=function(i){return document.getElementById(i)},top=20,nm=function(k){return N[k]||'💬 Aur kuch'};
 var ist=function(a){return new Date(a+5.5*36e5).toISOString()},when=function(a){var i=ist(a),H=+i.slice(11,13);return i.slice(8,10)+' '+['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'][+i.slice(5,7)-1]+', '+(H%12||12)+':'+i.slice(14,16)+(H<12?' AM':' PM')};
 var pickL=function(v){return L.filter(function(r){return v==='all'||(v==='today'?ist(r.at).slice(0,10)===D.today:(r.k||'none')===v)})};
 var O=[['all','Sab'],['today','Aaj ka']].concat(fb.map(function(r){return[r[3],r[0]]}),[['none','💬 Aur kuch']]);
 $('fbs').innerHTML=O.map(function(o){return '<option value="'+o[0]+'">'+o[1]+' ('+f(pickL(o[0]).length)+')</option>'}).join('');
 try{var sv=sessionStorage.getItem('fbs');if(sv&&O.some(function(o){return o[0]===sv}))$('fbs').value=sv}catch(e){}
 var draw=function(){var A=pickL($('fbs').value);$('fbn').textContent=f(L.length)+(L.length>=3000?'+':'');$('fbw').innerHTML=A.length?A.slice(0,top).map(function(r){return '<div class="fbi"><small>'+when(r.at)+' · '+(r.p?'📱 Phone':'💻 PC')+' · '+nm(r.k)+'</small><p>'+esc(r.t)+'</p></div>'}).join(''):'<p style="color:var(--mut)">Abhi koi feedback nahi</p>';$('fbm').hidden=A.length<=top;$('fbc').disabled=!A.length};
 $('fbs').onchange=function(){top=20;try{sessionStorage.setItem('fbs',$('fbs').value)}catch(e){}$('fbs').blur();draw()};$('fbm').onclick=function(){top+=20;draw()};
 /* a cell that begins like a formula gets a ' in front, so a sheet shows it and does not run it */
 var q=function(v){v=String(v);if(/^[\\s]*[=+\\-@]/.test(v))v="'"+v;return '"'+v.replace(/"/g,'""')+'"'};
 $('fbc').onclick=function(){var A=pickL($('fbs').value),t='\\ufeff'+[['Tareekh','Samay','Vishay','Feedback','Device']].concat(A.map(function(r){var i=ist(r.at);return[i.slice(0,10),i.slice(11,16),nm(r.k).replace(/^\\S+ /,''),r.t,r.p?'Phone':'PC']})).map(function(r){return r.map(q).join(',')}).join('\\r\\n');var a=document.createElement('a');a.href=URL.createObjectURL(new Blob([t],{type:'text/csv;charset=utf-8'}));a.download='awadh-feedback-'+D.today+'.csv';a.click()};
 draw()})();
var ease=function(t){return 1-Math.pow(1-t,3)};
setTimeout(function(){
 document.querySelectorAll('[data-n]').forEach(function(el){var to=parseFloat(el.dataset.n)||0,dec=String(el.dataset.n).indexOf('.')>=0?1:0,s=el.dataset.s||'',t0=performance.now();(function st(t){var k=Math.min(1,(t-t0)/1400);el.textContent=(dec?(to*ease(k)).toFixed(1):Math.round(to*ease(k)).toLocaleString('en-IN'))+s;if(k<1)requestAnimationFrame(st)})(t0)});
 document.querySelectorAll('.fg').forEach(function(c){var C=2*Math.PI*46;c.style.strokeDashoffset=C*(1-Math.min(100,+c.dataset.p)/100)});
 document.querySelectorAll('.bar').forEach(function(b){b.style.height=Math.max(2,+b.dataset.h)+'%'});
 document.querySelectorAll('.fill').forEach(function(b){b.style.width=Math.max(1,+b.dataset.w)+'%'});
},250);
setInterval(function(){if(document.activeElement&&document.activeElement.id==='fbs')return;location.reload()},90000);
})();
<\/script></body></html>`}
export default{fetch:async function fetch(req,env){
 const u=new URL(req.url),h=cors(req.headers.get('Origin')),db=env.DB;
 if(req.method==='OPTIONS')return new Response(null,{headers:h});
 try{
 if(u.pathname==='/e'&&req.method==='POST'){
  const b=await req.json().catch(()=>({}));const uid=id(b.u),ev=evn(b.e);if(!uid||!ev)return J({ok:0},h,400);
  const d=day();
  if(ev==='open'){const r=await db.prepare('INSERT OR IGNORE INTO vis(day,sid) VALUES(?1,?2)').bind(d,uid).run();
   if(r.meta.changes){await bump(db,d,'players');const cc=(req.cf&&req.cf.country||'XX').replace(/[^A-Z]/g,'').slice(0,2)||'XX';await bump(db,d,'cc_'+cc.toLowerCase());
    await bump(db,d,/Mobi|Android|iPhone/i.test(req.headers.get('User-Agent')||'')?'d_phone':'d_pc')}}
  await bump(db,d,ev);if(ev==='m_xmas')await db.prepare('INSERT OR IGNORE INTO uq(name,uid) VALUES(?1,?2)').bind(ev,uid).run();return J({ok:1},h)}
 if(u.pathname==='/fb'&&req.method==='POST'){
  if(!OK_ORIG.test(req.headers.get('Origin')||''))return J({ok:0},h,403);
  const b=await req.json().catch(()=>({}));const uid=id(b.u),t=clean(b.t);if(!uid||t.length<3)return J({ok:0},h,400);await fbTable(db);const d=day();
  const c=await db.prepare('SELECT COUNT(*) a,COALESCE(SUM(uid=?2),0) m FROM fbt WHERE day=?1').bind(d,uid).first();if(c.m>=3||c.a>=1000)return J({ok:0,max:1},h);
  await db.prepare('INSERT INTO fbt(day,at,uid,k,t,p) VALUES(?1,?2,?3,?4,?5,?6)').bind(d,Date.now(),uid,FBK.includes(b.k)?b.k:'',t,/Mobi|Android|iPhone/i.test(req.headers.get('User-Agent')||'')?1:0).run();return J({ok:1},h)}
 if(u.pathname==='/like'&&req.method==='POST'){
  const b=await req.json().catch(()=>({}));const uid=id(b.u);if(!uid)return J({ok:0},h,400);
  const r=await db.prepare('INSERT OR IGNORE INTO likes(uid,day) VALUES(?1,?2)').bind(uid,day()).run();
  return J({ok:1,n:await likes(db),me:1,new:!!r.meta.changes},h)}
 if(u.pathname==='/likes'){const uid=id(u.searchParams.get('u'));let me=0;if(uid)me=!!(await db.prepare('SELECT 1 FROM likes WHERE uid=?1').bind(uid).first());return J({n:await likes(db),me},h)}
 if(u.pathname==='/dash'){
  if(!env.DASH_KEY||u.searchParams.get('k')!==env.DASH_KEY)return new Response('Galat chaabi',{status:403});
  const rows=(await db.prepare("SELECT day,name,n FROM ev WHERE day>=date('now','-30 day') ORDER BY day").all()).results;
  const tot=(await db.prepare('SELECT name,SUM(n) n FROM ev GROUP BY name').all()).results;
  const all=(await db.prepare('SELECT COUNT(DISTINCT sid) n FROM vis').first()).n;
  const xp=(await db.prepare("SELECT COUNT(*) n FROM uq WHERE name='m_xmas'").first()).n;
  await fbTable(db);const fbt=(await db.prepare('SELECT at,k,t,p FROM fbt ORDER BY id DESC LIMIT 3000').all()).results;
  return new Response(page({fbt,rows,tot,xp,likes:await likes(db),all,today:day()}),{headers:{'Content-Type':'text/html;charset=utf-8','Cache-Control':'no-store','X-Robots-Tag':'noindex'}})}
 return new Response('Awadh Undercity stats',{headers:h});
 }catch(e){return J({ok:0,err:String(e).slice(0,200)},h,500)}
}};