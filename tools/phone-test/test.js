// How heavy is the game on a phone? Run before every push that adds models or per-frame work.
//   python3 -m http.server 8000            (in the repo, in another terminal)
//   cd tools/phone-test && npm install && node test.js            (about a minute)
// CHROME=/path/to/chrome if Chrome isn't in the usual place. Exit code 1 = over budget.
const puppeteer = require('puppeteer-core'), fs = require('fs');
const URL_ = process.argv[2] || 'http://localhost:8000/';
const MAX_TRIS = 800, MAX_DRAWS = 260, MAX_STALL = 200;    // thousand triangles, draws, ms on a CPU slowed 6x
const SPOTS = [['St Joseph Cathedral', 1228.5, 355.8, 2.6], ['Rumi chowk', -1893, -2091, 1.0], ['Imambara gate', -1634, -1971, 3.6], ['Burlington', 760, 1370, -1.2], ['AP Sen Road', 200, 2160, -2.3], ['Charbagh metro', -300, 2262, -1.5], ['Charbagh station', -609, 2320, 0], ['Hazratganj', 1427, 554, -2.21], ['Vidhan Sabha', 1309, 997, 2.32], ['Hazratganj chowk', 1583, 672, -2.19], ['Shaheed Path mall', 8150, 4840, .8], ['Alambagh metro', -2248, 3812, 2.4], ['Hanuman Setu', 720, -550, 3.35], ['Fun Mall', 4660, -462, 5.2], ['Gomti Nagar lane', 5900, 600, 0], ['Alambagh gali', -2600, 4400, 0], ['Rajajipuram lane', -4300, 1200, 0], ['Indira Nagar lane', 4900, -3300, 0], ['Polytechnic flyovers', 6590, -2190, 1.5], ['Shaheed Path flyover', 7790, 640, 0]];
const CHROME = process.env.CHROME || ['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', '/usr/bin/google-chrome', '/opt/pw-browsers/chromium', 'C:/Program Files/Google/Chrome/Application/chrome.exe'].find(f => fs.existsSync(f));
const wait = ms => new Promise(r => setTimeout(r, ms));
(async () => {
  const b = await puppeteer.launch({ executablePath: CHROME, headless: 'new', args: ['--no-sandbox'] }), p = await b.newPage(), errs = [];
  p.on('pageerror', e => errs.push(e.message));
  await p.setViewport({ width: 800, height: 360, isMobile: true, hasTouch: true, deviceScaleFactor: 2 });
  await p.goto(URL_); await p.waitForFunction('window.LR && LR.ready === true && (!window.LDC || LDC.ms)', { timeout: 120000, polling: 500 });      // ready, and the loading card is gone
  await p.evaluate(() => LR.setTod('din')); await p.evaluate(() => LR.begin('free'));
  const cdp = await p.target().createCDPSession(); let bad = 0;
  for (const [name, x, z, h] of SPOTS) {
    await cdp.send('Emulation.setCPUThrottlingRate', { rate: 6 });
    const stall = await p.evaluate(async (x, z, h) => {
      const q = LR.near(x, z, 4, 2), a = LR.at(q.e, q.s); Object.assign(LR.P, { x: a[0], z: a[1], h, yaw: h, v: 0, vx: 0, vz: 0 }); LR.camSnap = true;
      let last = performance.now(), worst = 0; const t0 = last;
      while (performance.now() - t0 < 8000) { await new Promise(r => requestAnimationFrame(r)); const t = performance.now(); if (t - t0 > 400) worst = Math.max(worst, t - last); last = t }
      return Math.round(worst);
    }, x, z, h);
    await cdp.send('Emulation.setCPUThrottlingRate', { rate: 1 }); await wait(600);
    const d = await p.evaluate(async () => { const { ren, scene, cam } = LR; LR.stop = true; await new Promise(r => setTimeout(r, 200)); const i = ren.info, a = i.autoReset; i.autoReset = false; i.reset(); ren.render(scene, cam); const o = { tris: Math.round(i.render.triangles / 1000), draws: i.render.calls }; i.autoReset = a; LR.stop = false; requestAnimationFrame(LR.frame); return o });
    const over = [d.tris > MAX_TRIS && 'triangles', d.draws > MAX_DRAWS && 'draws', stall > MAX_STALL && 'stall'].filter(Boolean); if (over.length) bad++;
    console.log(`${over.length ? 'OVER' : 'ok  '} ${name.padEnd(18)} ${d.tris}k triangles, ${d.draws} draws, longest stall ${stall} ms${over.length ? '   <- ' + over.join(', ') : ''}`);
  }
  console.log(errs.length ? 'errors: ' + [...new Set(errs)].join(' | ') : 'no errors'); await b.close(); process.exit(bad || errs.length ? 1 : 0);
})().catch(e => { console.error('could not run:', e.message); process.exit(1) });
