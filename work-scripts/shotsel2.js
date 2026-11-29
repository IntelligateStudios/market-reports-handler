const { chromium } = require('playwright');
const fs = require('fs');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1280, height: 1600 } });
  const html = '<meta charset="utf-8">' + fs.readFileSync('/home/user/market-reports-handler/site/index.html', 'utf8');
  fs.writeFileSync('/tmp/claude-0/-home-user/87a00f0f-3dd7-525d-9bec-e6c2d6e9173b/scratchpad/site-utf8.html', html);
  await p.goto('file:///tmp/claude-0/-home-user/87a00f0f-3dd7-525d-9bec-e6c2d6e9173b/scratchpad/site-utf8.html#selected-backgrounds');
  await p.waitForTimeout(800);
  await p.evaluate(() => { const s = document.querySelector('section[data-page="selected-backgrounds"] .scroll'); s.scrollIntoView(); s.scrollLeft = s.scrollWidth; });
  await p.waitForTimeout(300);
  await p.screenshot({ path: '/tmp/claude-0/-home-user/87a00f0f-3dd7-525d-9bec-e6c2d6e9173b/scratchpad/sel-right.png' });
  await b.close();
})();
