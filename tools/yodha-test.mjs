// node tools/yodha-test.mjs : profiles, streak, league, mohallas, daily board, races, save code (needs `npx wrangler dev --var TEST:1` in rooms/)
const B=process.argv[2]||'http://127.0.0.1:8787';let bad=0,SH=Math.floor(Math.random()*50)*7*864e5;const ok=(c,t)=>{console.log((c?'ok   ':'FAIL ')+t);if(!c)bad++};
const y=async(a,o)=>(await fetch(B+'/y/'+a,{method:'POST',body:JSON.stringify({sh:SH,...o})})).json(),id=()=>'t'+Math.random().toString(36).slice(2,12)+'xyz',D=864e5;
/* start on a Tuesday noon of some later week, so earlier test runs do not matter */
{const m=await y('me',{u:id()});const wd=(m.dn+3)%7;SH+=((8-wd)%7)*D}
const u=id();let m=await y('me',{u,n:'Guddu<i>',k:40,s:3,d:0});ok(m.n==='Guddui'&&m.k===40&&m.s===0&&m.ti===0,'new profile: name cleaned, kills taken over, old streak not');
m=await y('add',{u,rs:300,kl:12,play:1});ok(m.k===52&&m.ti===1&&m.s===1&&m.wr===300,'12 danavs more: Hawaldar, streak 1');
m=await y('add',{u,rs:999999,kl:5000,play:1});ok(m.wr<3000&&m.k<250,'a million is cut to '+m.wr+' and 5000 danavs to '+(m.k-52));
SH+=D;m=await y('add',{u,rs:10,kl:1,play:1});ok(m.s===2,'next day: 2');SH+=2*D;m=await y('add',{u,rs:10,kl:1,play:1});ok(m.s===3&&m.o===1,'one day missed: chhutti, 3');SH+=2*D;m=await y('add',{u,rs:0,kl:0,play:1});ok(m.s===1,'missed again in the same week: starts over');
/* save code */
const c=await y('code',{u});ok(c.w.split(' ').length===6,'code: '+c.w);const l=await y('load',{w:'  '+c.w.toUpperCase()});ok(l.u===u,'code opens the profile');ok((await y('load',{w:'aam aloo anda baarish badal bagh'})).u==='','wrong code opens nothing');
/* daily danav */
const U=Array.from({length:7},id);let r;for(const[i,v]of U.entries()){await y('me',{u:v,n:'P'+i});r=await y('day',{u:v,ms:60000+i*1000})}ok(r.me!=null&&r.all===7&&r.L.length===5&&r.L[0].n==='P0','daily board: 7 people, top 5');r=await y('day',{u:U[6],ms:10000});ok((await y('board',{b:'day',u:U[6]})).v===66000,'second try the same day does not count');
r=await y('day',{u,pc:40});ok((await y('board',{b:'day',u})).me===8,'not finished: behind all who finished');
/* mohalla */
await y('me',{u:U[0],mo:2});await y('me',{u:U[1],mo:5});await y('add',{u:U[0],rs:400,kl:4,play:1});await y('add',{u:U[1],rs:100,kl:1,play:1});r=await y('board',{b:'moh',u});ok(r.L[0].m===2&&r.L[0].v===400&&r.L[1].m===5,'mohalla board');m=await y('me',{u:U[0],mo:7});ok(m.mo===2,'mohalla cannot change twice in a week');
/* league: 25 people in the same week fall into groups of 20 */
SH+=7*D;const W=Array.from({length:22},id);for(const[i,v]of W.entries()){await y('me',{u:v,n:'L'+i});await y('add',{u:v,rs:100+i*100,kl:1,play:1})}r=await y('board',{b:'lg',u:W[19]});ok(r.L.length===20&&r.me===1,'league of 20, best is first');r=await y('board',{b:'lg',u:W[21]});ok(r.L.length===2&&!r.L.some(x=>x.b)&&r.up===0,'number 21 and 22 start a new league, only real people, nobody moves yet');
SH+=7*D;m=await y('me',{u:W[19]});ok(m.res&&m.res.r===1&&m.t===1,'week over: first goes up');m=await y('me',{u:W[0]});ok(m.res&&m.res.r===20&&m.t===0,'last stays in the lowest');m=await y('me',{u:W[21]});ok(m.res&&m.res.r===1&&m.res.n===2&&m.t===0,'first of two does not go up');m=await y('seen',{u:W[19]});ok(m.res===null,'result shown once');
/* races */
const{TR}=await import('../rooms/tracks.js');
/* a run as the game records it: along the road, a little zigzag so that it is as long as the road */
const run=(i,ms,how='')=>{const[len,ex,ez]=TR[i],n=Math.floor(ms/250)+1,d=Math.hypot(ex,ez),w=Math.sqrt(Math.max(0,len*len-d*d))/2+5,A=new Int16Array(n*2);for(let k=0;k<n;k++){const f=k/(n-1),s=(f<.5?f:1-f)*2*w;A[k*2]=(ex*f-ez/d*s)*4;A[k*2+1]=(ez*f+ex/d*s)*4}if(how==='leap')for(let k=n>>1;k<n;k++){A[k*2]=ex*4;A[k*2+1]=ez*4}if(how==='short')for(let k=0;k<n;k++){A[k*2]*=.8;A[k*2+1]*=.8}return Buffer.from(A.buffer).toString('base64')};
const x=run(0,70000);ok((await y('race',{u,i:0,ms:5000,x})).err==='run','impossible race time refused');ok((await y('race',{u,i:0,ms:70000,x:'A'.repeat(400)})).err==='run'&&(await y('race',{u,i:0,ms:40000,x})).err==='run'&&(await y('race',{u,i:0,ms:70000,x:run(0,70000,'leap')})).err==='run'&&(await y('race',{u,i:0,ms:70000,x:run(0,70000,'short')})).err==='run','made-up recordings refused: empty, other time, a leap, not the whole way');
for(const[i,v]of U.entries())r=await y('race',{u:v,i:0,ms:70000+i*500,x:run(0,70000+i*500),n:'R'+i});ok(r.G&&r.G.length===3&&r.G[0].n==='R0'&&r.today.me===7,'3 ghosts, own place');r=await y('bests',{u});ok(r.L[0].v===70000&&r.L[3]===null,'best per route');
r=await y('near',{u:U[4],i:0,ms:72000});ok(r.G.length===3&&!r.G.some(g=>g.n==='R4')&&r.G.some(g=>g.n==='R3')&&r.G.some(g=>g.n==='R5'),'runs near my own best: '+r.G.map(g=>g.n));r=await y('near',{u:id(),i:0,ms:0});ok(r.G[0].n==='R6','without a best: the slowest first');
/* race of the week */
r=await y('week',{u});const wi=r.i,wt=Math.max(60000,TR[wi][0]*50);ok(TR[wi]&&r.wk.all===0&&!r.wk.rv,'race of the week: '+wi+', nobody yet');await y('race',{u:U[0],i:0,ms:69000,x:run(0,69000),wk:1,n:'R0'});if(wi!==0)ok((await y('week',{u})).wk.all===0,'another road does not count');for(let k=0;k<3;k++)r=await y('race',{u:U[k],i:wi,ms:wt+k*2000,x:run(wi,wt+k*2000),wk:1,n:'R'+k});ok(r.wk.me===3&&r.wk.all===3&&r.wk.rv.n==='R1','third, the rival is number two');r=await y('week',{u});ok(r.wk.me===0&&r.wk.rv.n==='R2','new here: the rival is the last one');SH+=7*D;r=await y('week',{u});ok(r.i!==wi&&r.wk.all===0,'next week: another road, empty board');
/* areas and feedback */
await y('me',{u:U[2],mo:4});await y('add',{u:U[2],rs:300,kl:3,ar:1,n:'R2'});await y('add',{u:U[3],rs:200,kl:2,ar:1,n:'R3'});await y('add',{u:U[3],rs:50,kl:1,ar:9,n:'R3'});r=await y('board',{b:'ar',u:U[2]});ok(r.L.length===2&&r.L[0].a===1&&r.L[0].m===4&&r.L[0].n==='R2'&&r.L[0].me===1&&r.L[1].n==='R3','areas: mohalla and champion');
ok((await y('fb',{u,k:1,x:1050,z:166})).ok===1&&(await y('fb',{u,k:1,x:1050,z:166})).slow===1&&(await y('fb',{u:U[1],k:1,x:1052,z:164})).ok===1,'feedback: one a minute');r=await y('fblist',{});ok(r.L[0].c>=2&&r.L[0].k===1&&!JSON.stringify(r).includes(u),'counted by place, nobody named');
{const q=async()=>(await fetch(B+'/rq')).json(),L=[await q(),await q(),await q(),await q(),await q()];ok(new Set(L.slice(0,4).map(q=>q.c)).size===1&&L[4].c!==L[0].c,'quick race: four in one room, the fifth in the next')}
/* reminder */
const k=await y('pushkey',{});ok(k.k.length>80,'reminder key');ok((await y('push',{u,on:1,url:'https://evil.example/x'})).err==='url','only real push services');ok((await y('push',{u,on:1,url:'https://fcm.googleapis.com/fcm/send/abc'})).on===1&&(await y('me',{u})).psh===1,'reminder on');ok((await y('push',{u,on:0})).on===0&&(await y('me',{u})).psh===0,'reminder off');
ok((await y('me',{u:'x'})).err==='id','bad id refused');console.log(bad?bad+' FAILED':'all good');process.exit(bad?1:0);
