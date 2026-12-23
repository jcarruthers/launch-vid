// node capture.cjs <film folder>   Takes sharp pictures of the real product, as listed in <film folder>/capture.js. See references/capture.md
// The browser blocks every request that is not GET or HEAD, so a capture cannot change data in the product.
const fs=require('fs'),path=require('path'),{browser}=require('./lib.cjs');
(async()=>{const dir=path.resolve(process.argv[2]),cfg=require(dir+'/capture.js'),out=dir+'/shots';fs.mkdirSync(out,{recursive:true});const b=await browser([dir,cfg.playwrightFrom]),boxes={};let bad=0;
 await Promise.all(cfg.shots.map(async s=>{const w=s.width||1600,h=s.height||1000,cx=await b.newContext({viewport:{width:w,height:h},deviceScaleFactor:s.scale||3,locale:cfg.locale||'en-GB'}),p=await cx.newPage(),blocked=[];
  await cx.route('**/*',r=>['GET','HEAD'].includes(r.request().method())?r.continue():(blocked.push(r.request().method()+' '+r.request().url().split('?')[0]),r.abort()));
  try{await p.goto(new URL(s.url,cfg.base||'file://'+dir+'/').href,{waitUntil:'load'});await p.waitForTimeout(s.wait||900);if(s.steps)await s.steps(p);await p.evaluate(async()=>{document.activeElement?.blur();await document.fonts.ready;await Promise.all([...document.images].map(i=>i.decode().catch(()=>{})))});await p.mouse.move(2,2);await p.waitForTimeout(350);
   const f={};for(const[k,q]of Object.entries(s.find||{})){const l=typeof q=='string'?p.locator(q):q(p);f[k]=(await l.evaluateAll(a=>a.map(e=>{const r=e.getBoundingClientRect();return[r.x,r.y,r.width,r.height].map(n=>Math.round(n*4)/4)}))).filter(r=>r[2]&&r[3])}
   await p.screenshot({path:`${out}/${s.name}`});boxes[s.name]={width:w,height:h,...f};console.log('ok',s.name,`${w}×${h}`,blocked.length?`(blocked ${blocked.length}: ${[...new Set(blocked)].slice(0,3).join(', ')})`:'')}catch(e){bad=1;console.log('FAILED',s.name,e.message.split('\n')[0])}await cx.close()}));
 fs.writeFileSync(out+'/boxes.json',JSON.stringify(boxes,null,1));await b.close();process.exit(bad)})();
