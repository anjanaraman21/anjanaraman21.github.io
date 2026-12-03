// Renders every <svg> in posts.html at exact size:
//   posts/upload-N_tile-T-<slug>_<format>.png   (final file per post, in upload order)
//   posts/4x5-all/tile-T-<slug>-4x5.png          (4:5 version of every post)
const { chromium } = require('playwright');
const path = require('path');
const fs = require('fs');
const ORDER = ['thailand-in-colour', 'meet-pulse', 'cafe-pomelli', '86-percent', 'ai-angel', '3-free-ai-tools'];
(async () => {
  const out = path.join(__dirname, 'posts');
  fs.rmSync(out, { recursive: true, force: true });
  fs.mkdirSync(path.join(out, '4x5-all'), { recursive: true });
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
  await page.goto('file://' + path.join(__dirname, 'posts.html'));
  await page.evaluate(() => document.fonts.ready);
  await page.waitForTimeout(600);
  const ids = await page.$$eval('svg', els => els.map(e => e.id));
  for (const id of ids) {
    const fmt = id.endsWith('9x16') ? '9x16' : '4x5';
    const slug = id.slice(0, -(fmt.length + 1));
    const tile = ORDER.indexOf(slug) + 1;
    const isReel = ids.includes(slug + '-9x16');
    const shot = p => page.locator(`[id="${id}"]`).screenshot({ path: path.join(out, p) });
    if (fmt === '4x5') {
      await shot(`4x5-all/tile-${tile}-${slug}-4x5.png`);
      if (!isReel) await shot(`upload-${7 - tile}_tile-${tile}-${slug}_4x5-first-slide.png`);
    } else {
      await shot(`upload-${7 - tile}_tile-${tile}-${slug}_9x16-reel-cover.png`);
    }
  }
  await browser.close();
  console.log('rendered', ids.length);
})();
