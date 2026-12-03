// Renders every <svg> in posts.html at exact size into posts/<id>.png
//   <grid position>_<slug>-9x16.png  -> reel cover (use this one)
//   <grid position>_<slug>-4x5.png   -> 4:5 version (for a photo post / carousel)
const { chromium } = require('playwright');
const path = require('path');
const fs = require('fs');
(async () => {
  const out = path.join(__dirname, 'posts');
  fs.rmSync(out, { recursive: true, force: true });
  fs.mkdirSync(path.join(out, '4x5'), { recursive: true });
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
  await page.goto('file://' + path.join(__dirname, 'posts.html'));
  await page.evaluate(() => document.fonts.ready);
  await page.waitForTimeout(600);
  const ids = await page.$$eval('svg', els => els.map(e => e.id));
  for (const id of ids) {
    const file = id.endsWith('4x5') ? path.join('4x5', id + '.png') : id + '.png';
    await page.locator(`[id="${id}"]`).screenshot({ path: path.join(out, file) });
  }
  await browser.close();
  console.log('rendered', ids.length);
})();
