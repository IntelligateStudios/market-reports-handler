// Play the demo: wait for the intro, start, then run the steps given as argv (spin:N, click:x,y, wait:s, shot:label, wheel:dy), a frame after each.
// Logs game-server commands with times (ids hidden). Stops when the server answers GAME_REOPENED.
const { chromium } = require('playwright'); const fs=require('fs'); const cp=require('child_process');
(async()=>{ const [link,out,...steps]=process.argv.slice(2); fs.mkdirSync(out,{recursive:true});
 const ctx=await chromium.launchPersistentContext(process.env.PROFILE||out+'/../profile',{viewport:{width:1280,height:720},userAgent:'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36'});
 const p=ctx.pages()[0]||await ctx.newPage(); const t0=Date.now(); const s=()=>((Date.now()-t0)/1000).toFixed(1); let dead=false; let last=null;
 p.on('response',async r=>{ const u=r.url(); if(/gsc=/.test(u)){ try{ const j=JSON.parse(await r.text()); const c=j.status&&j.status.code; last=j; const sp=j.context&&j.context.spins; console.log(s(), j.command, c, j.context? 'cur='+j.context.current+' '+(sp?('win='+(sp.round_win??sp.total_win??'')+' '+Object.keys(sp).join(',')):Object.keys(j.context).join(',')):''); if(c!=='OK') dead=true; }catch(e){} }});
 const crypto=require('crypto'); const CACHE=out+'/../cache'; fs.mkdirSync(CACHE,{recursive:true}); let hit=0,miss=0;
 await ctx.route(/static\.kendoo\.pro\//, async route=>{ const u=route.request().url(); const k=CACHE+'/'+crypto.createHash('sha1').update(u).digest('hex');
   if(fs.existsSync(k+'.b')){ hit++; const m=JSON.parse(fs.readFileSync(k+'.h')); return route.fulfill({status:200,headers:m,body:fs.readFileSync(k+'.b')}); }
   try{ const r=await route.fetch(); const body=await r.body(); if(r.status()===200){ const h=r.headers(); delete h['content-encoding']; delete h['content-length']; fs.writeFileSync(k+'.b',body); fs.writeFileSync(k+'.h',JSON.stringify(h)); } miss++; return route.fulfill({response:r,body}); }catch(e){ return route.continue().catch(()=>{}); } });
 await p.goto(link);
 const sum=async(x,y)=>{ const buf=await p.screenshot({clip:{x,y,width:4,height:4}}); fs.writeFileSync(out+'/px.png',buf); return Number(cp.execFileSync('python3',['-I','-c',"from PIL import Image;import sys;print(sum(Image.open(sys.argv[1]).convert('RGB').getpixel((1,1))))",out+'/px.png']).toString()); };
 for(let i=0;i<80;i++){ await p.waitForTimeout(2000); const c=await sum(60,90); if(c>250&&c<700){ console.log(s(),'intro up, cache hit',hit,'miss',miss); break; } }
 for(let i=0;i<20;i++){ await p.waitForTimeout(1500); await p.mouse.click(640,600); await p.waitForTimeout(1500); const c=await sum(1236,410); if(c>600){ console.log(s(),'in game'); break; } }
 let n=0; const shot=async(l)=>{ const f=`${out}/${String(++n).padStart(3,'0')}-${l}.png`; await p.screenshot({path:f}); };
 await shot('main');
 for(const st of steps){ if(dead){ console.log(s(),'session closed, stopping at',st); break; } const [k,v]=st.split(':');
  if(k==='spin'){ for(let i=0;i<Number(v)&&!dead;i++){ await p.mouse.click(1194,390); await p.waitForTimeout(900); await shot('spin'+i+'-a'); await p.waitForTimeout(Number(process.env.SPINWAIT||4000)); await shot('spin'+i+'-b'); } }
  else if(k==='click'){ const [x,y]=v.split(',').map(Number); await p.mouse.click(x,y); await p.waitForTimeout(2500); await shot('click-'+x+'-'+y); }
  else if(k==='wait'){ await p.waitForTimeout(Number(v)*1000); await shot('wait'); }
  else if(k==='wheel'){ await p.mouse.move(640,400); await p.mouse.wheel(0,Number(v)); await p.waitForTimeout(1500); await shot('wheel'); }
  else if(k==='shot'){ await shot(v); } }
 if(last) fs.writeFileSync(out+'/last-keys.txt', JSON.stringify(Object.keys(last.context||{})));
 console.log(s(),'done'); await ctx.close();})();
