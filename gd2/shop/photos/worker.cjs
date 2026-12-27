// One headless Chromium. Reads scene specs as JSON lines on stdin, answers one JSON line per photo on stdout.
const fs = require('fs'), path = require('path'), readline = require('readline');
const { chromium } = require('playwright');
const TYPES = { '.js': 'text/javascript', '.html': 'text/html' }, HOST = 'http://booth.local';

(async () => {
  const browser = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--disable-lcd-text', '--font-render-hinting=none', '--force-color-profile=srgb'] });
  let page = null, count = 0;
  const open = async () => {
    if (page) await page.close();
    page = await browser.newPage();
    if (process.env.TUNE) await page.addInitScript(`window.tune = ${process.env.TUNE}`);
    page.on('pageerror', (e) => console.error(String(e))); page.on('console', (m) => { if (m.type() === 'error') console.error(m.text()); });
    await page.route('**/*', (route) => { // served from this directory only, nothing else is reachable
      const file = path.join(__dirname, path.normalize(new URL(route.request().url()).pathname));
      if (!route.request().url().startsWith(HOST) || !fs.existsSync(file)) return route.fulfill({ status: 404, body: '' });
      return route.fulfill({ contentType: TYPES[path.extname(file)] ?? 'text/plain', body: fs.readFileSync(file) });
    });
    await page.goto(`${HOST}/page.html`); await page.waitForFunction('window.ready', null, { timeout: 60000 });
  };
  await open();
  for await (const line of readline.createInterface({ input: process.stdin })) {
    if (!line.trim()) continue;
    const spec = JSON.parse(line);
    if (++count % 150 === 0) await open(); // keeps memory flat
    let out;
    try { out = await page.evaluate((s) => window.photograph(s), spec); } catch (e) { out = { error: String(e).slice(0, 2000) }; await open(); }
    process.stdout.write(JSON.stringify({ photo_id: spec.photo_id, ...out }) + '\n');
  }
  await browser.close();
})().catch((e) => { console.error(e); process.exit(1); });
