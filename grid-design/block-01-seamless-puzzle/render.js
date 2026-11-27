// Renders master.html to master.png (3104 x 2700). Usage: node render.js
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 3104, height: 3150 }, deviceScaleFactor: 1 });
  await page.goto('file://' + path.join(__dirname, 'master.html'));
  await page.evaluate(() => document.fonts.ready);
  await page.waitForTimeout(500);
  await page.screenshot({ path: path.join(__dirname, 'master.png'), clip: { x: 0, y: 0, width: 3104, height: 3150 } });
  await browser.close();
  console.log('wrote master.png');
})();
