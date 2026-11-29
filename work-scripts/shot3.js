const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1280, height: 900 } });
  await p.goto('file:///home/user/market-reports-handler/site/index.html#summary');
  await p.waitForTimeout(600);
  await p.evaluate(()=>{const h=[...document.querySelectorAll('h3')].find(h=>h.textContent.startsWith('From the')); h.scrollIntoView();});
  await p.screenshot({ path: '/tmp/claude-0/-home-user/87a00f0f-3dd7-525d-9bec-e6c2d6e9173b/scratchpad/board.png' });
  for (const w of [1280,390]) { await p.setViewportSize({width:w,height:900}); console.log(w, await p.evaluate(()=>[document.documentElement.scrollWidth,document.documentElement.clientWidth])); }
  await b.close();
})();
