// How hard are the races? Four robot riders (child, casual, gamer, pro) ride them on the real bike physics with the keys of a player.
//   python3 -m http.server 8000                 (in the repo, in another terminal; `cd tools/phone-test && npm install` once)
//   node tools/robots/race.mjs [runs] [riders] [tracks] [http://localhost:8000/]      e.g.  2 casual,pro 0,1,5   or   1 casual all   (100 + track = the same road on Ustad)
// Prints for each level and rider: wins, average place, gap to the best rival, falls, time; and every track where somebody got stuck.
import{createRequire}from'module';import{fileURLToPath}from'url';import{readFileSync}from'fs';
const req=createRequire(new URL('../phone-test/package.json',import.meta.url)),puppeteer=req('puppeteer-core');
const[,,runs='2',who='child,casual,gamer,pro',tracks='all',URL_='http://localhost:8000/']=process.argv,PAGES=+process.env.PAGES||4;
const bot=readFileSync(new URL('./rider.js',import.meta.url),'utf8'),wait=ms=>new Promise(r=>setTimeout(r,ms));
const b=await puppeteer.launch({executablePath:process.env.CHROME||'/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',headless:'new',args:['--use-angle=metal','--mute-audio','--disable-backgrounding-occluded-windows','--disable-renderer-backgrounding']});
const jobs=[],out=[];let N=26;
async function page(){const c=await b.createBrowserContext(),p=await c.newPage();p.on('pageerror',e=>/localStorage/.test(e.message)||console.log('ERR',e.message));await p.evaluateOnNewDocument(()=>{try{localStorage.setItem('lr-gfx','"low"')}catch(e){}});await p.setViewport({width:480,height:270});await p.goto(URL_+'?turbo=5&clock=11:00');await p.waitForFunction('window.LR&&LR.ready===true&&(!window.LDC||LDC.ms)',{timeout:60000,polling:300});await p.evaluate(bot);await p.evaluate(()=>{LR.mnSet('race');LR.begin('race')});await p.waitForFunction('LR.G.mode==="play"',{timeout:30000});return p}
async function run(p,j){await p.evaluate((i,k)=>robotRace(i,k),j.i,j.k);const t0=Date.now();for(;;){await wait(250);const r=await p.evaluate(()=>robotDone());if(r)return{...j,...r};if(Date.now()-t0>(+process.env.LIMIT||6e4)){if(process.env.SHOT)await p.screenshot({path:process.env.SHOT+j.i+j.k+'.png'});return{...j,err:'took too long: '+await p.evaluate(()=>robotState())}}}}
const first=await page();N=await first.evaluate(()=>LR.RACES.length);const T=tracks==='all'?[...Array(N).keys()]:tracks==='ustad'?await first.evaluate(()=>LR.RACES.map((q,i)=>q.lv===2?100+i:0).filter(Boolean)):tracks.split(',').map(Number);
for(let r=0;r<+runs;r++)for(const i of T)for(const k of who.split(','))jobs.push({i,k});
await Promise.all([first,...Array(Math.max(0,Math.min(PAGES,jobs.length)-1)).fill(0)].map(async f=>{const p=f||await page();while(jobs.length)out.push(await run(p,jobs.shift()))}));
const avg=(L,f)=>L.length?L.reduce((s,x)=>s+f(x),0)/L.length:0,ok=out.filter(r=>!r.err);
if(process.env.JSON)console.log(JSON.stringify(out));
if(process.env.TRACKS)for(const i of T){const L=ok.filter(r=>r.i===i);if(L.length)console.log(String(i).padStart(2),L[0].n.padEnd(34),'lv'+L[0].lv,who.split(',').map(k=>{const M=L.filter(r=>r.k===k);return k+' '+M.filter(r=>r.pos===1).length+'/'+M.length+' '+avg(M,r=>r.gap).toFixed(1).padStart(5)+' s'}).join('  '))}
for(const lv of[0,1,2,3])for(const k of who.split(',')){const L=ok.filter(r=>r.lv===lv&&r.k===k);if(L.length)console.log(`${['Aasaan','Theek-thaak','Mushkil','Ustad'][lv].padEnd(12)} ${k.padEnd(7)} wins ${String(Math.round(avg(L,r=>r.pos===1?100:0))).padStart(3)}% of ${L.length}   place ${avg(L,r=>r.pos).toFixed(1)}   gap ${avg(L,r=>r.gap).toFixed(1)} s   falls ${avg(L,r=>r.falls).toFixed(1)}   time ${avg(L,r=>r.t).toFixed(0)} s`)}
const st=new Map();for(const r of ok)for(const s of r.stuck||[]){const k=r.i+' '+r.n+' at '+s;st.set(k,(st.get(k)||0)+1)}for(const[k,n]of st)console.log('stuck',k,n>1?n+' times':'');for(const r of out)if(r.err)console.log('FAIL',r.i,r.k,r.err);
await b.close();process.exit(out.some(r=>r.err)?1:0);
