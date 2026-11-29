// Print the links of a Slotslaunch listing page that match a word (reads the page given, writes nothing).
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const ctx = await b.newContext({ userAgent: 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36' });
  const p = await ctx.newPage();
  for (const u of process.argv.slice(3)) {
    const r = await p.goto(u, { waitUntil: 'domcontentloaded', timeout: 60000 }).catch(e => null);
    await p.waitForTimeout(2500);
    const links = await p.$$eval('a', els => els.map(e => e.href + ' | ' + (e.innerText || '').trim().slice(0, 60)));
    const re = new RegExp(process.argv[2], 'i');
    console.log(u, r && r.status(), links.length, [...new Set(links.filter(l => re.test(l)))].join('\n  '));
  }
  await b.close();
})();
