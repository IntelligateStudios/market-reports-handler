const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const S='/tmp/claude-0/-home-user/87a00f0f-3dd7-525d-9bec-e6c2d6e9173b/scratchpad/';
  for (const w of [1280,390]) {
    const p = await b.newPage({ viewport: { width: w, height: 900 } });
    const errs=[]; p.on('pageerror',e=>errs.push(e.message));
    await p.goto('file:///home/user/market-reports-handler/site/index.html#backgrounds');
    await p.waitForTimeout(800);
    const info = await p.evaluate(()=>{const sec=[...document.querySelectorAll('section')].find(s=>!s.hidden); const tb=sec.querySelector('table'); if(tb) tb.scrollIntoView(); return {sw:document.documentElement.scrollWidth,cw:document.documentElement.clientWidth,tables:sec.querySelectorAll('table').length,h:sec.scrollHeight,nav:[...document.querySelectorAll('[data-nav]')].map(a=>a.textContent)}});
    await p.screenshot({ path: S+`bg-${w}.png` });
    console.log(w,JSON.stringify(info),errs);
    await p.close();
  }
  await b.close();
})();
