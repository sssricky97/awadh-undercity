// node tools/friends-test.mjs [http://127.0.0.1:8787] : checks the friend rooms (code) with simulated players (needs `npx wrangler dev` in rooms/)
setTimeout(()=>{console.log('FAIL took longer than 90 s');process.exit(1)},9e4);
const B=(process.argv[2]||'http://127.0.0.1:8787').replace('http','ws'),wait=ms=>new Promise(r=>setTimeout(r,ms));let bad=0;
const ok=(c,t)=>{console.log((c?'ok   ':'FAIL ')+t);if(!c)bad++};
const code=()=>Array.from({length:4},()=>'ABCDEFGHJKMNPQRSTUVWXYZ'[Math.random()*23|0]).join('');
const join=async(h,n,x='')=>{const w=new WebSocket(`${B}/r/${h}?n=${encodeURIComponent(n)}&k=didi${x}`),c={w,n,in:[],id:0,host:0,close:0,send:o=>w.send(typeof o==='string'?o:JSON.stringify(o)),of:t=>c.in.filter(o=>o.t===t)};
  w.onclose=e=>{c.close=e.code};w.onmessage=e=>{const o=JSON.parse(e.data);if(o.t==='hi')c.id=o.id;if(o.host)c.host=o.host;c.in.push(o)};for(let i=0;i<60&&!c.id&&!c.close;i++)await wait(50);return c};
const until=async(f,ms=2500)=>{for(let i=0;i<ms/50&&!f();i++)await wait(50);return!!f()};

/* ---- the race clock (University, 8 s at least). It runs beside the other checks */
const race=(async()=>{const h=code(),a=await join(h,'Asha'),b=await join(h,'Bablu'),c=await join(h,'Chhotu'),L=[a,b,c],at=(x,rem)=>x.send({t:'r',p:[0,0,0,0,9,0,rem]});
  a.send({t:'rgo',r:9,n:5,of:3,ns:1});await wait(100);a.send({t:'rcd',n:5});await until(()=>c.of('rcd').length);const go=Date.now()+3000;
  while(Date.now()<go+2000){L.forEach(x=>at(x,50));await wait(150)}b.send({t:'rf',n:5,tm:60});await wait(300);ok(!a.of('rf').length&&!b.of('rf').length,'a finish 2 s after the start is refused');
  while(Date.now()<go+9000){L.forEach(x=>at(x,x===c?400:50));await wait(150)}c.send({t:'rf',n:5,tm:9});await wait(200);ok(!a.of('rf').length,'and one from far away');
  a.send({t:'rf',n:4,tm:9});a.send({t:'rf',n:5,tm:1});const t1=(Date.now()-go)/1000;await until(()=>a.of('rf').length&&b.of('rf').length);const f=a.of('rf')[0]||{};ok(f.i===a.id&&Math.abs(f.tm-t1)<.3&&f.first===20&&a.of('rf').length===1,'the room says the time itself: '+f.tm+' s, the phone said 1');
  for(let i=0;i<10;i++){at(b,50);at(c,300);await wait(150)}b.send({t:'rf',n:5,tm:2});await until(()=>a.of('rf').length>1);ok((a.of('rf')[1]||{}).tm>f.tm+1,'who comes later is later, whatever his phone says');
  while(!a.of('rend').length&&Date.now()<go+36e3){at(c,300);await wait(200)}const e=a.of('rend')[0]||{L:[]},s=(Date.now()-go)/1000-f.tm;ok(Math.abs(s-20)<1.5&&e.L.length===3&&(e.L.find(q=>q[0]===c.id)||[]).join()===c.id+',0,300','20 s after the first it ends for all: '+JSON.stringify(e.L));
  a.send({t:'rgo',r:9,n:6});await wait(100);a.send({t:'rcd',n:6});const g2=Date.now()+3000;c.w.close();while(Date.now()<g2+8600){at(a,40);at(b,40);await wait(200)}a.send({t:'rf',n:6});b.send({t:'rf',n:6});ok(await until(()=>b.of('rend').length>1),'all in: it ends at once');const S=b.of('rend').at(-1)?.S||{P:[]},pt=x=>(S.P.find(q=>q[0]===x.id)||[])[1];ok(S.k===2&&S.of===3&&pt(a)===10&&pt(b)===8,'points of two races: '+JSON.stringify(S));for(const x of[a,b])x.w.close()})();
/* ---- what is passed on */
{const h=code(),a=await join(h,'Asha'),b=await join(h,'Bablu');ok(a.id===1&&b.id===2&&b.host===1,'two friends in a room');
  await until(()=>a.of('join').length);a.in.length=0;
  for(const t of['hi','join','bye','full','pong','xyz'])b.send({t,id:9,host:9,p:{id:9,n:'x',k:'<b>'},peers:[]});b.send('not json');b.send('[1]');b.send({t:'s',p:[1,2,3]});await until(()=>a.of('s').length);await wait(200);
  ok(a.in.length===1&&a.in[0].t==='s'&&a.in[0].i===2,'only known messages are passed on, with the number of the sender: '+a.in.map(o=>o.t).join(' '));
  a.in.length=0;b.send({t:'me',n:'Bab<i>lu',k:'<b>',av:{tp:3,mo:'<b>',zz:1}});await until(()=>a.of('me').length);const m=a.of('me')[0]||{};ok(m.n==='Babilu'&&m.k==='didi'&&m.av&&m.av.tp===3&&m.av.mo===-1&&!('zz'in m.av),'a changed name and look arrive clean');
  a.in.length=0;b.send({t:'rgo',r:1,n:1});b.send({t:'go',pl:1,n:1});b.send({t:'rcd',n:1});await wait(400);ok(!a.in.length,'a guest cannot start the race or the night');
  a.send({t:'rgo',r:1,n:2});await until(()=>b.of('rgo').length);ok(b.of('rgo').length===1,'the host can');
  await wait(1100);a.in.length=0;for(let i=0;i<100;i++)b.send({t:'r',p:[i,0,0,0,0,0,9]});await wait(700);ok(a.of('r').length>30&&a.of('r').length<=45,'100 messages at once: '+a.of('r').length+' arrive');
  await wait(1000);a.in.length=0;for(let i=0;i<30;i++){b.send({t:'s',p:[i]});b.send({t:'g',L:[]});await wait(66)}await wait(200);ok(a.of('s').length===30,'an honest phone loses nothing');
  a.w.close();b.w.close();await wait(200)}
/* ---- one host, the same for everybody */
{const h=code(),a=await join(h,'Asha'),b=await join(h,'Bablu');a.w.close();await until(()=>b.host===b.id);ok(b.host===b.id,'the host leaves: the next one is host');
  const c=await join(h,'Chhotu');await until(()=>b.of('join').length);ok(c.id===3&&c.host===b.id&&b.host===b.id&&b.of('join').at(-1).host===b.id,'somebody new comes: number '+c.id+', all say host '+c.host);
  c.in.length=0;b.send({t:'rgo',r:7,n:1});await until(()=>c.of('rgo').length);ok(c.of('rgo').length===1,'and his race reaches the new one');
  const u='&u=tele'+code(),d=await join(h,'Dolly',u),d2=await join(h,'Dolly',u);await wait(300);d.in.length=0;d.send({t:'s',p:[1]});b.send({t:'s',p:[2]});await until(()=>d2.of('s').length);ok(d2.id===d.id&&d2.of('hi')[0].peers.length===2&&!d.of('s').length&&d2.of('s').length===1,'the same phone again takes its old place, the dead connection is out');
  ok(!JSON.stringify([b.in,c.in,d2.in]).includes('tele'),'nobody sees the id of another phone');
  for(const x of[b,c,d2])x.w.close();await wait(300);const e=await join(h,'Esha');ok(e.id===1&&e.host===1,'an empty room starts again from 1');e.w.close();await wait(100)}
await race;
console.log(bad?bad+' FAILED':'all good');process.exit(bad?1:0);
