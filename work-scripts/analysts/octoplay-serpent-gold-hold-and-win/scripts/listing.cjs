// Opens a Slotslaunch listing or search page and prints links whose text or href matches a pattern.
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 1280, height: 800 }, userAgent: 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36' });
  const p = await ctx.newPage();
  for (const url of process.argv.slice(3)) {
    const r = await p.goto(url, { waitUntil: 'domcontentloaded', timeout: 60000 }).catch(e => null);
    await p.waitForTimeout(3000);
    const links = await p.$$eval('a', els => els.map(e => e.href + ' | ' + (e.innerText || '').trim().slice(0, 60)));
    console.log(url, r && r.status(), links.length);
    for (const l of [...new Set(links)]) if (new RegExp(process.argv[2], 'i').test(l)) console.log('  ', l);
  }
  await b.close();
})();
