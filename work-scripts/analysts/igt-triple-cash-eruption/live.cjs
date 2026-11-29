// A browser kept open on the demo: runs the steps appended to <out>/cmd.txt (c:x,y | w:sec | s:name | k:Key | q), one line at a time.
const { chromium } = require('playwright');
const fs = require('fs');
(async () => {
  const L = "https://platform.ka.rgsgames.com/skb/gateway?channel=INT&countrycode=AT&currencycode=FPY&language=en&nscode=OLGP&skincode=OLB1&softwareid=200-1700-082&uniqueid=0&locale=en&technology=HTML&presenttype=STD";
  const out = process.argv[2];
  const b = await chromium.launch();
  const p = await (await b.newContext({ viewport: { width: 1280, height: 720 } })).newPage();
  await p.goto(L, { waitUntil: 'domcontentloaded', timeout: 90000 });
  let done = 0;
  for (;;) {
    const lines = fs.existsSync(`${out}/cmd.txt`) ? fs.readFileSync(`${out}/cmd.txt`, 'utf8').split('\n').filter(Boolean) : [];
    if (done >= lines.length) { await p.waitForTimeout(500); continue; }
    for (const st of lines[done].split(/\s+/)) {
      const [k, v] = st.split(':');
      if (k === 'c') { const [x, y] = v.split(',').map(Number); await p.mouse.click(x, y); }
      else if (k === 'w') await p.waitForTimeout(Number(v) * 1000);
      else if (k === 's') await p.screenshot({ path: `${out}/${v}.png` });
      else if (k === 'k') await p.keyboard.press(v);
      else if (k === 'q') { await b.close(); process.exit(0); }
    }
    done += 1; fs.writeFileSync(`${out}/done.txt`, String(done));
  }
})();
