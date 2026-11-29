// List the visible slots of one rig at one moment: attachment, page, blend, colour, dark colour.
// NODE_PATH=... node slots.js <run> <runtime> <rig folder rel to raw> <rig> <animation> <time>
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');
const [run, runtime, dir, name, anim, t] = process.argv.slice(2);
(async () => {
  const b = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader'] });
  const p = await b.newPage();
  await p.route('http://pack.local/**', (route) => {
    const rel = decodeURIComponent(new URL(route.request().url()).pathname.slice(1));
    if (rel === '') return route.fulfill({ status: 200, contentType: 'text/html', body: '<canvas id="c"></canvas>' });
    const file = rel.endsWith('.skel') ? path.join(run, 'spine', path.basename(rel)) : path.join(run, 'raw', rel);
    if (!fs.existsSync(file)) return route.fulfill({ status: 404, body: '' });
    route.fulfill({ status: 200, body: fs.readFileSync(file), contentType: file.endsWith('.jpg') ? 'image/jpeg' : file.endsWith('.webp') ? 'image/webp' : 'application/octet-stream' });
  });
  await p.goto('http://pack.local/');
  await p.addScriptTag({ path: runtime });
  const out = await p.evaluate(async ([dir, name, anim, t]) => {
    const gl = document.getElementById('c').getContext('webgl');
    const am = new spine.AssetManager(gl, '/' + dir + '/');
    am.loadBinary(name + '.skel');
    am.loadTextureAtlas(name + '.atlas');
    await new Promise((ok) => { const i = setInterval(() => { if (am.isLoadingComplete()) { clearInterval(i); ok(); } }, 50); });
    const atlas = am.require(name + '.atlas');
    const data = new spine.SkeletonBinary(new spine.AtlasAttachmentLoader(atlas)).readSkeletonData(am.require(name + '.skel'));
    const sk = new spine.Skeleton(data); const named = data.skins.filter((x) => x !== data.defaultSkin); if (named.length) sk.setSkin(named[0]);
    const st = new spine.AnimationState(new spine.AnimationStateData(data));
    sk.setToSetupPose();
    st.setAnimation(0, anim, false); st.update(Number(t)); st.apply(sk); sk.updateWorldTransform();
    const rows = [];
    for (const s of sk.drawOrder) {
      const a = s.attachment; if (!a) continue;
      const c = s.color; const d = s.darkColor;
      if (c.a < 0.01) continue;
      const page = a.region && a.region.page ? a.region.page.name : (a.region && a.region.texture ? '?' : '-');
      rows.push([s.data.name, a.name, a.constructor.name, page, ['normal','additive','multiply','screen'][s.data.blendMode], c.r.toFixed(2)+','+c.g.toFixed(2)+','+c.b.toFixed(2)+','+c.a.toFixed(2), d ? d.r.toFixed(2)+','+d.g.toFixed(2)+','+d.b.toFixed(2) : '']);
    }
    return rows;
  }, [dir, name, anim, t]);
  for (const r of out) console.log(r.join(' | '));
  await b.close();
})();
