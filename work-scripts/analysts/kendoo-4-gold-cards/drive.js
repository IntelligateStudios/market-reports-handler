// A played session of the Kendoo demo, driven from a command file so it can be steered step by step.
//   node drive.js "<link>" <out dir>      then append lines to <out dir>/cmd.txt:
//   spin N [wait ms] | click x,y [label] | wait s [label] | shot label | wheel dy | key Name | burst n ms label | quit
// Keeps the session alive while the client loads by repeating the client's own `sync` call every 12 s (a session
// with no call for about a minute is closed with GAME_REOPENED; loading takes longer than that on a busy container).
// Static files are kept in <out dir>/../cache (body, headers, address) and served from there the next time.
// Writes frames as <n>-<label>.png and a log line per game-server answer (ids are never printed or written).
const { chromium } = require('playwright'); const fs=require('fs'); const cp=require('child_process'); const crypto=require('crypto');
(async()=>{ const [link,out]=process.argv.slice(2); fs.mkdirSync(out,{recursive:true}); const CACHE=out+'/../cache'; fs.mkdirSync(CACHE,{recursive:true});
 const b=await chromium.launch(); const ctx=await b.newContext({viewport:{width:1280,height:720},userAgent:'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36'});
 const p=await ctx.newPage(); const cdp=await ctx.newCDPSession(p); const t0=Date.now(); const s=()=>((Date.now()-t0)/1000).toFixed(1); let dead=false, syncUrl=null, sid=null, lastCall=Date.now();
 const log=(...a)=>{ const l=[s(),...a].join(' '); console.log(l); fs.appendFileSync(out+'/log.txt',l+'\n'); };
 await ctx.route(/static\.kendoo\.pro\//, async route=>{ const u=route.request().url(); const k=CACHE+'/'+crypto.createHash('sha1').update(u).digest('hex');
   if(fs.existsSync(k+'.b')){ return route.fulfill({status:200,headers:JSON.parse(fs.readFileSync(k+'.h')),body:fs.readFileSync(k+'.b')}); }
   try{ const r=await route.fetch(); const body=await r.body(); if(r.status()===200){ const h=r.headers(); delete h['content-encoding']; delete h['content-length']; fs.writeFileSync(k+'.b',body); fs.writeFileSync(k+'.h',JSON.stringify(h)); fs.writeFileSync(k+'.u',u); log('new file',u.split('static.kendoo.pro')[1].slice(0,140)); } return route.fulfill({response:r,body}); }catch(e){ return route.continue().catch(()=>{}); } });
 p.on('request',r=>{ if(/gsc=/.test(r.url())) lastCall=Date.now(); });
 p.on('response',async r=>{ const u=r.url(); if(/gsc=/.test(u)){ try{ const j=JSON.parse(await r.text()); const c=j.status&&j.status.code; if(j.command==='login'){ syncUrl=u.replace('gsc=login','gsc=sync'); sid=j.session_id; }
   const x=j.context||{}; const sp=x.spins||x.bonus||{}; if(j.command!=='sync'||c!=='OK') log('server',j.command,c,x.current?('state='+x.current+' actions='+JSON.stringify(x.actions||'')+' win='+(sp.round_win??'')+' total='+(sp.total_win??'')+' balance='+(j.user&&j.user.balance)):''); if(c!=='OK') dead=true; }catch(e){} }});
 await p.goto(link);
 const keep=setInterval(async()=>{ if(dead||!sid||Date.now()-lastCall<12000) return; lastCall=Date.now(); try{ const code=await p.evaluate(async([url,sid])=>{ const r=await fetch(url,{method:'POST',body:JSON.stringify({command:'sync',request_id:crypto.randomUUID().replace(/-/g,''),session_id:sid,client_command_timestamp:Date.now()})}); const j=await r.json(); return j.status&&j.status.code; },[syncUrl,sid]); if(code!=='OK') log('keep-alive answered',code); }catch(e){} },3000);
 const sum=async(x,y)=>{ const buf=Buffer.from((await cdp.send('Page.captureScreenshot',{format:'png',clip:{x,y,width:4,height:4,scale:1}})).data,'base64'); fs.writeFileSync(out+'/px.png',buf); return Number(cp.execFileSync('python3',['-I','-c',"from PIL import Image;import sys;print(sum(Image.open(sys.argv[1]).convert('RGB').getpixel((1,1))))",out+'/px.png']).toString()); };
 for(let i=0;i<120;i++){ await p.waitForTimeout(2000); const c=await sum(60,90); if(c>250&&c<700){ log('intro up'); break; } }
 let n=0; const shot=async(l)=>{ const f=`${out}/${String(++n).padStart(3,'0')}-${l}.png`; try{ const r=await Promise.race([cdp.send('Page.captureScreenshot',{format:'png'}), new Promise((_,rej)=>setTimeout(()=>rej(new Error('slow')),60000))]); fs.writeFileSync(f,Buffer.from(r.data,'base64')); }catch(e){ log('frame missed',l); n--; } return f; };
 await p.waitForTimeout(3000); await shot('intro');
 for(let i=0;i<20;i++){ await p.mouse.click(640,600); await p.waitForTimeout(2500); const c=await sum(1192,98); if(c>700){ log('in game'); break; } }
 await shot('main'); log('ready');
 let done=0; const cmdFile=out+'/cmd.txt'; if(!fs.existsSync(cmdFile)) fs.writeFileSync(cmdFile,'');
 for(;;){ const lines=fs.readFileSync(cmdFile,'utf8').split('\n').filter(x=>x.trim()); if(done>=lines.length){ await p.waitForTimeout(500); if(Date.now()-t0>3600e3) break; continue; }
  const line=lines[done++].trim(); const [k,a,b2,c2]=line.split(/\s+/); if(k==='quit') break; if(dead){ log('session closed; skipped',line); continue; }
  if(k==='spin'){ for(let i=0;i<Number(a);i++){ if(dead) break; await p.mouse.click(1194,390); await p.waitForTimeout(700); await shot('spin-a'); await p.waitForTimeout(Number(b2||3500)); await shot('spin-b'); } }
  else if(k==='click'){ const [x,y]=a.split(',').map(Number); await p.mouse.click(x,y); await p.waitForTimeout(Number(c2||2000)); await shot(b2||('click-'+x+'-'+y)); }
  else if(k==='wait'){ await p.waitForTimeout(Number(a)*1000); await shot(b2||'wait'); }
  else if(k==='wheel'){ await p.mouse.move(640,400); await p.mouse.wheel(0,Number(a)); await p.waitForTimeout(1500); await shot(b2||'wheel'); }
  else if(k==='key'){ await p.keyboard.press(a); await p.waitForTimeout(1500); await shot(b2||'key'); }
  else if(k==='burst'){ for(let i=0;i<Number(a);i++){ await shot(c2||'burst'); await p.waitForTimeout(Number(b2)); } }
  else if(k==='shot'){ await shot(a); }
  log('did',line); }
 clearInterval(keep); log('done'); await b.close(); })();
