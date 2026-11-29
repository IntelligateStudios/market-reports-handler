const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const S='/tmp/claude-0/-home-user/87a00f0f-3dd7-525d-9bec-e6c2d6e9173b/scratchpad/';
  for (const [name,w] of [['art-report',1280],['next-steps',1280],['next-steps',390]]) {
    const p = await b.newPage({ viewport: { width: w, height: 900 } });
    const errs=[]; p.on('pageerror',e=>errs.push(e.message));
    await p.goto('file:///home/user/market-reports-handler/site/index.html#'+name);
    await p.waitForTimeout(800);
    await p.screenshot({ path: S+`doc-${name}-${w}.png` });
    const info = await p.evaluate(()=>({sw:document.documentElement.scrollWidth,cw:document.documentElement.clientWidth,broken:[...document.querySelectorAll('.doc a[href^="#"]')].filter(a=>!document.getElementById(a.getAttribute('href').slice(1))&&!document.querySelector('[data-page="'+a.getAttribute('href').slice(1)+'"]')).map(a=>a.getAttribute('href')).slice(0,5), notes:[...document.querySelectorAll('section:not([hidden]) .note')].map(n=>n.textContent.slice(0,120))}));
    console.log(name,w,JSON.stringify(info),errs);
    await p.close();
  }
  await b.close();
})();
