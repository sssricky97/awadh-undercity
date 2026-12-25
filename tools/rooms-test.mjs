// node tools/rooms-test.mjs [http://127.0.0.1:8787] : checks the public rooms with simulated players (needs `npx wrangler dev` in rooms/)
setTimeout(()=>{console.log('FAIL took longer than 90 s');process.exit(1)},9e4);
const B=process.argv[2]||'http://127.0.0.1:8787',wait=ms=>new Promise(r=>setTimeout(r,ms));let bad=0;
const ok=(c,t)=>{console.log((c?'ok   ':'FAIL ')+t);if(!c)bad++};
const TK={},pick=async(last='')=>{const o=await(await fetch(B+'/q?last='+last,{signal:AbortSignal.timeout(8000)})).json();(TK[o.h]=TK[o.h]||[]).push(o.k);return o.h};
const join=async(h,n,u)=>{const w=new WebSocket(`${B.replace('http','ws')}/h/${h}?n=${encodeURIComponent(n)}&k=didi&u=${u}&tk=${(TK[h]||[]).shift()||''}`),c={w,h,n,u,in:[],bytes:0,hi:null,close:0,host:0,send:o=>w.send(JSON.stringify(o)),of:t=>c.in.filter(o=>o.t===t)};
  w.onclose=e=>{c.close=e.code};w.onmessage=e=>{c.bytes+=e.data.length;const o=JSON.parse(e.data);if(o.t==='hi'){c.hi=o;c.id=o.id}if(o.host||o.h)c.host=o.host||o.h;c.in.push(o)};for(let i=0;i<60&&!c.hi&&!c.close;i++)await wait(50);return c};
/* the answer comes when the network lets it: look again for up to 2.5 s */
const until=async f=>{for(let i=0;i<50&&!f();i++)await wait(50);return!!f()};
const uid=()=>Math.random().toString(36).slice(2,12);

const h=await pick(),a=await join(h,'Guddu<b>',uid());ok(a.hi&&a.hi.id===1&&a.hi.host===1&&a.hi.rd.e<2000,'first player: host, new night');
const h2=await pick(),b=await join(h2,'Rubina',uid());ok(h2===h&&b.hi.peers[0].n==='Guddub','second player gets the same room, name cleaned');
const pose=(c,x,z)=>c.send({t:'p',p:[x,1,z,0,0,0,0,0,0,0,0,100]});
/* near players hear each other often, far ones once in 2 s */
const far=await join(await pick(),'Door',uid());const n0=b.of('ps').length;
/* like the game: the host sends the danavs 5 times a second */
for(let i=0;i<30;i++){pose(a,i,0);pose(b,10,0);pose(far,2000,0);if(i%2)a.send({t:'g',L:[]});await wait(100)}ok(a.host===a.id&&b.host!==b.id,'newcomers do not take the danavs away');await wait(600);b.keep=b.of('ps');b.in.length=0;for(const c of[a,far])c.in=c.in.filter(o=>o.t!=='g');
const seen=(c,id)=>(c.keep||c.of('ps')).reduce((n,o)=>n+o.L.filter(p=>p[0]===id).length,0);
ok(seen(b,a.id)>10,'near: '+seen(b,a.id)+' positions in 3 s');ok(seen(b,far.id)>=1&&seen(b,far.id)<=3,'far: '+seen(b,far.id)+' positions in 3 s');
/* danavs only from the host, blows only to the host */
b.send({t:'g',L:[]});a.send({t:'g',L:[1]});b.send({t:'hit',u:1,k:'nape',d:50});await until(()=>a.of('hit').length&&b.of('g').length);
ok(b.of('g').length===1&&b.of('g')[0].L[0]===1&&a.of('g').length===0,'danavs: only the host may send them');ok(a.of('hit').length===1&&far.of('hit').length===0,'a blow goes to the host only');
/* money: a normal reward passes, a million does not */
b.send({t:'sc',rs:40,k:2});await wait(100);far.send({t:'sc',rs:999999,k:1});await wait(1100);pose(a,0,0);await until(()=>a.of('bd').at(-1)?.L.find(r=>r[0]===far.id)?.[1]>0);
const bd=a.of('bd').at(-1),rs=id=>bd.L.find(r=>r[0]===id)[1];ok(rs(b.id)===40&&rs(far.id)<1000,'board: honest 40 stays 40, a million becomes '+rs(far.id));
/* dropped for a moment: same seat, same money */
b.w.close();await wait(300);const b2=await join(await pick(h),'Rubina',b.u);ok(b2.hi.id===b.id&&b2.hi.rs===40,'back within a minute: same place and money');
/* the host's phone goes into the pocket */
a.send({t:'away'});for(let i=0;i<4;i++){pose(b2,1,1);pose(far,2000,0);await wait(150)}ok(b2.host===b2.id||far.host===far.id,'host away: another phone takes the danavs');
const nh=[b2,far].find(c=>c.host===c.id),ot=nh===b2?far:b2;for(let i=0;i<24;i++){pose(ot,1,1);await wait(130)}ok(ot.host===ot.id,'silent host is replaced after 3 s');
ot.send({t:'q',q:2});await until(()=>nh.of('q').length);ok(nh.of('q').some(o=>o.q===2),'quick phrase arrives');
ot.send({t:'call'});ot.send({t:'call'});ot.send({t:'kw',s:1,T:99});await until(()=>nh.of('kw').length);ok(nh.of('call').length===1&&nh.of('kw').at(-1)?.T===12,'Bulao once, caught by the crows');
/* a full room, and one more */
const L=[a,b2,far];while(L.length<20){const k=await Promise.all(Array.from({length:Math.min(6,20-L.length)},async()=>join(await pick(),'P'+L.length,uid())));L.push(...k)}
ok(L.every(c=>c.h===h&&c.hi&&!c.close)&&new Set(L.map(c=>c.id)).size===20,'20 players in one room'+(L.every(c=>c.h===h)?'':': '+JSON.stringify(L.map(c=>[c.h===h?'same':c.h,c.id,c.close]))));const ex=await join(h,'Ekkees',uid());ok(ex.close===4001||ex.of('full').length>0,'number 21 is told the room is full');
const h3=await pick();ok(h3!==h,'and gets another room');
{const q=await(await fetch(B+'/q?peek=1',{signal:AbortSignal.timeout(8000)})).json();ok(q.n>=20&&q.rooms>=1,'people playing now: '+q.n)}
for(const c of L)c.bytes=0;const T=40;for(let i=0;i<T;i++){L.forEach((c,j)=>pose(c,j*4+i*.1,j));if(i%2===0){const H=L.find(c=>c.host===c.id)||L[0];H.send({t:'g',L:Array.from({length:4},()=>Array(20).fill(12.34))})}await wait(150)}
const kb=L.reduce((s,c)=>s+c.bytes,0)/L.length/1024;ok(kb/(T*.15)<8,`20 together: ${(kb/(T*.15)).toFixed(1)} KB/s down for each`);
const e0=L[4];e0.send({t:'again'});await wait(150);await until(()=>e0.of('rd').length);ok(e0.of('rd').at(-1)?.n===a.hi.rd.n,'"again" before the night ends keeps the same night');
for(const c of[...L,ex])c.w.close();await wait(300);console.log(bad?bad+' FAILED':'all good');process.exit(bad?1:0);
