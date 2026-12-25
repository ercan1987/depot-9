// Testbilder der Figurenansicht: node figur.mjs BREITE HOEHE "grad,look,nah,hoch,ziel" ...
import p from 'puppeteer-core'; import http from 'http'; import fs from 'fs'; import path from 'path';
const root='/home/claude/depot-9/docs/figur', T={'.html':'text/html','.js':'text/javascript','.glb':'model/gltf-binary'};
const s=http.createServer((q,r)=>{const f=path.join(root,q.url.split('?')[0]=='/'?'index.html':q.url.split('?')[0]);if(!fs.existsSync(f)){r.writeHead(404);return r.end()}r.writeHead(200,{'Content-Type':T[path.extname(f)]||'application/octet-stream'});r.end(fs.readFileSync(f))}).listen(8124);
const [W,H]=[+process.argv[2],+process.argv[3]];
const b=await p.launch({executablePath:'/usr/bin/google-chrome',headless:'new',args:['--no-sandbox','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist',`--window-size=${W},${H}`]});
const g=await b.newPage(); await g.setViewport({width:W,height:H,deviceScaleFactor:+(process.env.DPR||1)});
await g.setRequestInterception(true);
g.on('request',q=>{const u=q.url(); const m=u.match(/cdn\.jsdelivr\.net\/npm\/three@[\d.]+\/(.*)$/);
  if(m){const f='/home/claude/tools/node_modules/three/'+m[1]; return q.respond({status:200,contentType:'text/javascript',headers:{'Access-Control-Allow-Origin':'*'},body:fs.readFileSync(f)});}
  if(u.includes('fonts.g')) return q.abort(); q.continue();});
g.on('console',m=>console.log('['+m.type()+']',m.text().slice(0,600))); g.on('pageerror',e=>console.log('PAGEERR',e.message));
await g.goto('http://localhost:8124/?test'); await g.waitForFunction(()=>window.__bereit,{timeout:120000,polling:300});
let i=0; for(const a of process.argv.slice(4)){ const v=a.split(',').map(Number); const t0=Date.now();
  await g.evaluate((v)=>{window.__puppe(v[0])},v); await g.evaluate(()=>new Promise(r=>requestAnimationFrame(()=>r())));
  await g.screenshot({path:`/tmp/f_${i++}.jpg`,type:'jpeg',quality:93}); console.log(a,'ms',Date.now()-t0); }
await b.close(); s.close();
