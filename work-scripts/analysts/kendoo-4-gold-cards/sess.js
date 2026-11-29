// Does a Kendoo demo session close by time or because someone else opens the game? Opens the page, then repeats the client's own
// sync call every 8 s from inside the page and prints the status code with the time. Ids stay in memory.
const { chromium } = require('playwright');
(async()=>{ const link=process.argv[2]; const b=await chromium.launch(); const ctx=await b.newContext({viewport:{width:1280,height:720},userAgent:'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36'});
 const p=await ctx.newPage(); const t0=Date.now(); const s=()=>((Date.now()-t0)/1000).toFixed(1); let url=null, sid=null, logins=0;
 p.on('request',r=>{ if(/gsc=/.test(r.url())) console.log(s(),'client sends',r.url().split('gsc=')[1]); });
 p.on('response',async r=>{ const u=r.url(); if(/gsc=/.test(u)){ try{ const j=JSON.parse(await r.text()); if(j.command==='login'){ logins++; url=u.replace('gsc=login','gsc=sync'); sid=j.session_id; } console.log(s(),'answer',j.command,j.status&&j.status.code);}catch(e){} }});
 await p.goto(link);
 for(let i=0;i<Number(process.argv[3]||14);i++){ await p.waitForTimeout(8000); if(!sid) continue;
   const code=await p.evaluate(async([url,sid])=>{ const r=await fetch(url,{method:'POST',body:JSON.stringify({command:'sync',request_id:crypto.randomUUID().replace(/-/g,''),session_id:sid,client_command_timestamp:Date.now()})}); const j=await r.json(); return j.status&&j.status.code; },[url,sid]).catch(e=>'err '+e.message.slice(0,80));
   console.log(s(),'my sync ->',code); if(code!=='OK') break; }
 await b.close();})();
