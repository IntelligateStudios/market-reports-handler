// Screenshots the run's local report.html at 1280 and 390 wide into the scratch folder; prints the page's scroll width.
const { chromium } = require('playwright');
(async () => {
  const [file, out] = process.argv.slice(2);
  const b = await chromium.launch();
  for (const w of [1280, 390]) {
    const p = await (await b.newContext({ viewport: { width: w, height: 900 } })).newPage();
    await p.goto('file://' + file); await p.waitForTimeout(1500);
    console.log(w, await p.evaluate(() => [document.documentElement.scrollWidth, document.documentElement.scrollHeight]));
    await p.screenshot({ path: `${out}/report-${w}.png`, clip: { x: 0, y: 0, width: w, height: 2600 }, fullPage: true });
  }
  await b.close();
})();
