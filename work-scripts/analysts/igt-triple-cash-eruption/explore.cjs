// explore: node explore.cjs "<steps>"  steps: c:x,y | w:sec | s:name
const { chromium } = require('playwright');
(async () => {
  const L = "https://platform.ka.rgsgames.com/skb/gateway?channel=INT&countrycode=AT&currencycode=FPY&language=en&nscode=OLGP&skincode=OLB1&softwareid=200-1700-082&uniqueid=0&locale=en&technology=HTML&presenttype=STD";
  const b = await chromium.launch();
  const p = await (await b.newContext({ viewport: { width: 1280, height: 720 } })).newPage();
  await p.goto(L, { waitUntil: 'domcontentloaded', timeout: 90000 });
  const out = process.argv[3];
  for (const st of process.argv[2].split(/\s+/)) {
    const [k, v] = st.split(':');
    if (k === 'c') { const [x, y] = v.split(',').map(Number); await p.mouse.click(x, y); }
    else if (k === 'w') await p.waitForTimeout(Number(v) * 1000);
    else if (k === 's') await p.screenshot({ path: `${out}/${v}.png` });
    else if (k === 'k') await p.keyboard.press(v);
  }
  await b.close();
})();
