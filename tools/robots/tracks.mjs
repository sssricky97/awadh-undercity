// Writes rooms/tracks.js: length and finish of every race road, so that the server can check a recorded run. Run it after a change to RACES or to the roads.
//   node tools/robots/tracks.mjs [http://localhost:8000/]
import{createRequire}from'module';import{writeFileSync}from'fs';const req=createRequire(new URL('../phone-test/package.json',import.meta.url)),puppeteer=req('puppeteer-core');
const b=await puppeteer.launch({executablePath:process.env.CHROME||'/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',headless:'new',args:['--use-angle=metal','--mute-audio']}),p=await b.newPage();await p.goto(process.argv[2]||'http://localhost:8000/');await p.waitForFunction('window.LR&&LR.ready===true',{timeout:60000,polling:300});
const T=await p.evaluate(()=>LR.RACES.map((q,i)=>{const W=LR.raceWay(i);return W?[Math.round((W.fin-W.go)*4),Math.round(W.x[W.fin]-W.x[0]),Math.round(W.z[W.fin]-W.z[0]),q.n+' > '+q.to]:null}));await b.close();
if(T.some(t=>!t)){console.log('no road:',T.map((t,i)=>t?'':i).filter(String));process.exit(1)}
writeFileSync(new URL('../../rooms/tracks.js',import.meta.url),'// made by tools/robots/tracks.mjs: metres from start to finish, and where the finish lies from the first point of the road (x, z)\nexport const TR=[\n'+T.map((t,i)=>`  [${t.slice(0,3).join(',')}], // ${i} ${t[3]}`).join('\n')+'\n];\n');console.log(T.length+' tracks');
