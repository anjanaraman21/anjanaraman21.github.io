// Renders samples.html: one contact sheet + one PNG per style.
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1920, height: 1000 }, deviceScaleFactor: 1.2 });
  await page.goto('file://' + path.join(__dirname, 'samples.html'));
  await page.evaluate(() => document.fonts.ready);
  await page.waitForTimeout(600);
  await page.screenshot({ path: path.join(__dirname, 'all-styles.png'), fullPage: true });
  for (const k of ['A', 'B', 'C', 'D', 'E', 'F']) {
    await page.locator('#style-' + k).screenshot({ path: path.join(__dirname, `style-${k}.png`) });
  }
  await browser.close();
  console.log('rendered');
})();
