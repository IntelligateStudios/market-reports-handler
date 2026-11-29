const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
const [pack, runtime, name, anim, out] = process.argv.slice(2);
(async () => {
  const b = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  const p = await b.newPage();
  await p.route('http://pack.local/**', (route) => { const n = decodeURIComponent(new URL(route.request().url()).pathname.slice(1)); if (n === '') return route.fulfill({ status: 200, contentType: 'text/html', body: '<canvas id="c" width=1500 height=700></canvas>' }); route.fulfill({ status: 200, body: fs.readFileSync(path.join(pack, n)) }); });
  await p.goto('http://pack.local/'); await p.addScriptTag({ path: runtime });
  const info = await p.evaluate(async ([name, anim]) => {
    const canvas = document.getElementById('c'); const gl = canvas.getContext('webgl', { alpha: false });
    const am = new spine.AssetManager(gl, '/'); am.loadBinary(name + '.skel'); am.loadTextureAtlas(name + '.atlas');
    await new Promise((ok) => { const t = setInterval(() => { if (am.isLoadingComplete()) { clearInterval(t); ok(); } }, 50); });
    const data = new spine.SkeletonBinary(new spine.AtlasAttachmentLoader(am.require(name + '.atlas'))).readSkeletonData(am.require(name + '.skel'));
    const r = new spine.SceneRenderer(canvas, gl); gl.clearColor(0.25, 0.25, 0.3, 1); gl.clear(gl.COLOR_BUFFER_BIT);
    r.camera.position.x = 0; r.camera.position.y = 150; r.camera.viewportWidth = 1500; r.camera.viewportHeight = 700; r.camera.update(); r.begin();
    const out = [];
    data.skins.forEach((skin, i) => { const sk = new spine.Skeleton(data); sk.setSkin(skin); sk.setSlotsToSetupPose(); const st = new spine.AnimationState(new spine.AnimationStateData(data)); st.setAnimation(0, anim, false); st.update(0.3); st.apply(sk); sk.x = -550 + i * 370; sk.updateWorldTransform(); r.drawSkeleton(sk, false);
      const tb = sk.slots.filter((s) => s.attachment && /text/.test(s.attachment.name)).map((s) => [s.data.name, s.attachment.name, s.bone.data.name, s.bone.a.toFixed(2), s.bone.d.toFixed(2), s.bone.data.scaleX, s.bone.data.transformMode]); out.push([skin.name, tb]); });
    r.end(); return out;
  }, [name, anim]);
  console.log(JSON.stringify(info));
  await p.screenshot({ path: out }); await b.close();
})();
