// Awadh Undercity: public rooms of up to 20 for Raat-e-Qayamat ("Sabke saath").
// Lobby picks the fullest room with space. Hall relays: one player's phone (the host) runs the danavs, the server
// only passes messages on, keeps the board, the clock of the night and the seats of people who drop out for a minute.
export const MAX=20,FULL=600e3,LATE=60e3,SEAT=60e3;let NIGHT=FULL;
/* tests may shorten the night: wrangler dev --var NIGHT_MS:45000 ; players then join its last part */
const setup=env=>{NIGHT=+env.NIGHT_MS||FULL};
const KEYS=['hero','didi','aunty','uncle','jacket'];
const clean=s=>String(s||'').replace(/[<>&"'\\]/g,'').slice(0,12).trim();
const num=(v,a,b)=>{v=+v;return Number.isFinite(v)?Math.min(b,Math.max(a,v)):0};
export const look=s=>{let av;try{av=JSON.parse(s||'null')}catch(e){}if(!av||typeof av!=='object')return null;const o={};for(const k of['tp','pt','ht','gl','gm','tl','mo','fr','tr','bp'])o[k]=Number.isInteger(av[k])&&av[k]>=-1&&av[k]<40?av[k]:-1;return o};
const code=()=>Array.from(crypto.getRandomValues(new Uint8Array(6)),v=>'ABCDEFGHJKLMNPQRSTUVWXYZ23456789'[v%32]).join('');

/* rooms known: id -> {n players, e end of the night, t last word from it, r seats promised but not taken yet: [until, ticket]}.
   A room names the tickets of the people already inside, so nobody is counted twice when many come at once */
export class Lobby{
  constructor(ctx,env){setup(env);this.ctx=ctx;this.R=new Map();ctx.blockConcurrencyWhile(async()=>{for(const[k,v]of(await ctx.storage.get('R'))||[])this.R.set(k,v)})}
  save(){return this.ctx.storage.put('R',[...this.R])}
  async fetch(req){const u=new URL(req.url),now=Date.now(),id=u.searchParams.get('h');
    for(const[k,v]of this.R)if(now-v.t>15*60e3||!v.n&&!(v.r||[]).some(t=>t[0]>now))this.R.delete(k);
    if(u.pathname==='/up'){const o=this.R.get(id),at=+u.searchParams.get('at'),K=(u.searchParams.get('k')||'').split(',');if(o&&o.at>at)return new Response('old');this.R.set(id,{n:+u.searchParams.get('n'),e:+u.searchParams.get('e'),t:now,at,r:(o?.r||[]).filter(t=>t[0]>now&&!K.includes(t[1]))});await this.save();return new Response('ok')}
    if(u.searchParams.get('peek')){let n=0,k=0;for(const v of this.R.values())if(v.n){n+=v.n;k++}return Response.json({n,rooms:k})}
    /* quick race: whoever comes within 14 s gets the same friend room */
    if(u.pathname==='/race'){const q=this.Q;if(q&&now-q.t<14e3&&q.n<4)q.n++;else this.Q={c:code(),t:now,n:1};return Response.json({c:this.Q.c,n:this.Q.n,left:Math.max(0,this.Q.t+14e3-now)})}
    const last=u.searchParams.get('last');let b=null,bn=-1;
    for(const[k,v]of this.R){v.r=(v.r||[]).filter(t=>t[0]>now);const n=v.n+v.r.length;if(n>=MAX||v.e-now<Math.min(LATE,NIGHT/4)&&k!==last)continue;if(k===last){b=k;break}if(n>bn){bn=n;b=k}}
    if(!b){b=code();this.R.set(b,{n:0,e:now+NIGHT,t:now,r:[]})}
    const k=code();this.R.get(b).r.push([now+12e3,k]);await this.save();return Response.json({h:b,k})}
}

export class Hall{
  constructor(ctx,env){setup(env);this.ctx=ctx;this.env=env;this.P=new Map();this.S=new Map();this.pt=0;this.bt=0;this.dirty=0;this.bots=[];this.h=0;this.gt=0;this.rt=0;
    ctx.blockConcurrencyWhile(async()=>{this.R=(await ctx.storage.get('R'))||null;this.id=(await ctx.storage.get('id'))||''})}
  all(){const L=[];for(const w of this.ctx.getWebSockets()){const a=w.deserializeAttachment();if(a)L.push([w,a])}return L}
  cast(o,skip,L=this.all()){const s=typeof o==='string'?o:JSON.stringify(o);for(const[w]of L)if(w!==skip)try{w.send(s)}catch(e){}}
  /* the host is whoever is really playing: a phone in a pocket stops running the danavs, so it must not keep the job */
  pickHost(L=this.all(),not=0){const now=Date.now(),ok=L.filter(([,a])=>a.id!==not&&now-(this.P.get(a.id)?.t||0)<4500).map(([,a])=>a.id),any=L.filter(([,a])=>a.id!==not).map(([,a])=>a.id),h=ok.length?Math.min(...ok):this.h&&any.includes(this.h)?this.h:any.length?Math.min(...any):0;
    if(h!==this.h){this.h=h;this.gt=now;return true}return false}
  tell(L){const e=this.R?this.R.t0+NIGHT:0,now=this.rt=Date.now(),k=L.filter(([,a])=>a.tk&&now-a.ja<15e3).map(([,a])=>a.tk).join(',');this.at=Math.max(now,(this.at||0)+1);return this.env.LOBBY.get(this.env.LOBBY.idFromName('lobby')).fetch(`https://l/up?h=${this.id}&n=${L.length}&e=${e}&at=${this.at}&k=${k}`).catch(()=>{})}
  async night(){this.R={n:(this.R?.n??Math.floor(Math.random()*8))+1,t0:Date.now()};this.bots=[];await this.ctx.storage.put('R',this.R)}
  clock(){return{t:'rd',n:this.R.n,e:FULL-NIGHT+Date.now()-this.R.t0}}
  async fetch(req){const u=new URL(req.url),q=u.searchParams,[c,s]=Object.values(new WebSocketPair()),now=Date.now(),uid=String(q.get('u')||'').replace(/[^\w-]/g,'').slice(0,24);
    if(!this.id){this.id=q.get('h');await this.ctx.storage.put('id',this.id)}
    let L=this.all();this.ctx.acceptWebSocket(s);
    const mine=uid&&L.find(([,a])=>a.u===uid);if(mine){L=L.filter(x=>x!==mine);mine[0].serializeAttachment(null);try{mine[0].close(4003,'again')}catch(e){}this.cast({t:'bye',i:mine[1].id,host:this.h},null,L)}
    if(L.length>=MAX){s.serializeAttachment(null);s.send('{"t":"full"}');s.close(4001,'full');return new Response(null,{status:101,webSocket:c})}
    const key='s:'+uid,seat=mine?{...mine[1],t:now}:uid&&await this.ctx.storage.get(key);if(uid&&seat&&!mine)await this.ctx.storage.delete(key);
    const back=seat&&now-seat.t<SEAT&&this.R&&seat.r===this.R.n;
    if(!this.R||now>this.R.t0+NIGHT||!L.length&&!back)await this.night();
    const used=new Set(L.map(([,a])=>a.id));let id=1;if(back&&!used.has(seat.id))id=seat.id;else while(used.has(id))id++;
    const me={id,u:uid,n:clean(q.get('n'))||'Yodha '+id,k:KEYS.includes(q.get('k'))?q.get('k'):'hero',av:look(q.get('av')),r:this.R.n,rs:back?seat.rs:0,kl:back?seat.kl:0,bk:300,bt:now,ja:now,tk:String(q.get('tk')||'').replace(/[^A-Z0-9]/g,'').slice(0,6)};
    s.serializeAttachment(me);this.P.delete(id);if(!L.length)this.h=0;L.push([s,me]);this.pickHost(L);this.gt=now; /* alone he had nobody to send danavs to: his silence counts from here */
    const pub=a=>({id:a.id,n:a.n,k:a.k,av:a.av,rs:a.rs});
    s.send(JSON.stringify({t:'hi',id,host:this.h,rs:me.rs,peers:L.filter(([w])=>w!==s).map(([,a])=>pub(a)),rd:this.clock(),B:this.bots}));
    this.cast({t:'join',p:pub(me),host:this.h},s,L);await this.tell(L);return new Response(null,{status:101,webSocket:c})}
  async webSocketMessage(ws,msg){if(typeof msg!=='string'||msg.length>6000)return;const L=this.all(),a=L.find(([w])=>w===ws)?.[1];if(!a)return;const now=Date.now();
    const f=this.S.get(a.id)||{c:0,t:now,q:0};this.S.set(a.id,f);if(now-f.t>1000){f.t=now;f.c=0}if(++f.c>45)return;
    let o;try{o=JSON.parse(msg)}catch(e){return}if(!o||typeof o!=='object')return;o.i=a.id;
    if(o.t==='p'){if(!Array.isArray(o.p)||o.p.length>12)return;this.P.set(a.id,{t:now,x:num(o.p[0],-9e4,9e4),z:num(o.p[2],-9e4,9e4),s:JSON.stringify([a.id,...o.p])});this.poses(L,now)}
    else if(o.t==='g'){if(a.id!==this.h)return;this.gt=now;this.cast(o,ws,L)}
    else if(o.t==='hit'){const h=L.find(([,b])=>b.id===this.h);if(h&&h[0]!==ws)try{h[0].send(JSON.stringify(o))}catch(e){}}
    else if(o.t==='sc'){if(a.r!==this.R.n)return;a.bk=Math.min(900,a.bk+(now-a.bt)/1000*14);a.bt=now;const want=num(o.rs,0,1e6),up=Math.min(want-a.rs,a.bk);if(up>0)a.bk-=up;a.rs=Math.round(Math.max(0,a.rs+up));a.kl=num(o.k,0,999)|0;ws.serializeAttachment(a);this.dirty=1}
    else if(o.t==='kl'||o.t==='bt'){if(a.id!==this.h)return;if(o.t==='kl')this.cast(o,ws,L);else if(Array.isArray(o.L)){this.bots=o.L.slice(0,4).map(b=>[clean(b&&b[0]),num(b&&b[1],0,1e6)|0]);this.dirty=1}}
    else if(o.t==='q'||o.t==='up'){if(now-f.q<1200)return;f.q=now;this.cast(o.t==='q'?{t:'q',i:a.id,q:num(o.q,0,9)|0}:{t:'up',i:a.id,to:num(o.to,0,99)|0},ws,L)}
    /* Bulao once in 40 s, "aa raha hoon", and the crows: caught (s 1, for T seconds), a cut by a friend (s 3) and felt (s 2), free again (s 0, by whom) */
    else if(o.t==='call'){if(now-(f.b||0)<40e3)return;f.b=now;this.cast({t:'call',i:a.id},ws,L)}
    else if(o.t==='come'){if(now-(f.m||0)<1500)return;f.m=now;this.cast({t:'come',i:a.id},ws,L)}
    else if(o.t==='kw'){const s=num(o.s,0,3)|0;if(s===1&&now-(f.k||0)<2500)return;if(s===1)f.k=now;this.cast({t:'kw',i:a.id,s,T:num(o.T,0,12),nd:num(o.nd,0,20)|0,by:num(o.by,0,99)|0,to:num(o.to,0,99)|0},ws,L)}
    else if(o.t==='away'){this.P.delete(a.id);if(a.id===this.h&&this.pickHost(L,a.id))this.cast({t:'host',h:this.h},null,L)}
    else if(o.t==='me'){a.n=clean(o.n)||a.n;if(KEYS.includes(o.k))a.k=o.k;a.av=look(JSON.stringify(o.av))||a.av;ws.serializeAttachment(a);this.cast({t:'me',i:a.id,n:a.n,k:a.k,av:a.av},ws,L)}
    else if(o.t==='again'){if(now>=this.R.t0+NIGHT){await this.night();for(const[w,b]of L){Object.assign(b,{r:this.R.n,rs:0,kl:0,bk:300,bt:now});w.serializeAttachment(b)}this.dirty=1;this.cast(this.clock(),ws,L);await this.tell(L)}ws.send(JSON.stringify(this.clock()))}
    /* the danavs have stopped: give them to somebody who is there */
    if(o.t==='p'&&L.length>1&&now-this.gt>2500&&a.id!==this.h){const old=this.h;this.h=0;if(this.pickHost(L,old))this.cast({t:'host',h:this.h},null,L);this.gt=now}
    if(this.dirty&&now-this.bt>1000){this.bt=now;this.dirty=0;this.cast({t:'bd',L:L.map(([,b])=>[b.id,b.rs,b.kl]),B:this.bots},null,L)}
    if(now-this.rt>60e3){for(const[w,b]of L){const p=this.P.get(b.id),s=this.S.get(b.id);if(w!==ws&&!(p&&now-p.t<90e3)&&!(s&&now-s.t<90e3)&&now-b.bt>90e3)try{w.close(4002,'quiet')}catch(e){}}await this.tell(L)}}
  /* everyone gets the 6 nearest within 150 m every time (at most 7 times a second), all others once in 2 seconds */
  poses(L,now){if(now-this.pt<140)return;this.pt=now;for(const[w,a]of L){const m=this.P.get(a.id),q=a.id;let S=this.S.get(q);if(!S)this.S.set(q,S={c:0,t:now,q:0});const T=S.p||(S.p=new Map()),N=[],out=[];
      for(const[id,p]of this.P)if(id!==q&&now-p.t<6000&&(T.get(id)?.[1]||0)<p.t){const d=m?Math.hypot(p.x-m.x,p.z-m.z):1e9;N.push([d,id,p])}N.sort((x,y)=>x[0]-y[0]);
      N.forEach(([d,id,p],k)=>{if(d<150&&k<6||now-(T.get(id)?.[0]||0)>1900){T.set(id,[now,p.t]);out.push(p.s)}});
      if(out.length)try{w.send('{"t":"ps","L":['+out.join(',')+']}')}catch(e){}}}
  async webSocketClose(ws){await this.left(ws)}
  async webSocketError(ws){await this.left(ws)}
  async left(ws){const a=ws.deserializeAttachment();if(!a)return;ws.serializeAttachment(null);try{ws.close(1000,'bye')}catch(e){}const L=this.all();this.P.delete(a.id);this.S.delete(a.id);for(const s of this.S.values())s.p&&s.p.delete(a.id);
    if(a.u)await this.ctx.storage.put('s:'+a.u,{id:a.id,rs:a.rs,kl:a.kl,r:a.r,t:Date.now()});
    if(a.id===this.h){this.h=0;this.pickHost(L)}this.cast({t:'bye',i:a.id,host:this.h},null,L);await this.tell(L);
    if(!L.length){const old=await this.ctx.storage.list({prefix:'s:'}),d=[];for(const[k,v]of old)if(Date.now()-v.t>SEAT)d.push(k);if(d.length)await this.ctx.storage.delete(d.slice(0,128))}}
}
