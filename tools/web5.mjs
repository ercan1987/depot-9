import p from 'puppeteer-core'; import http from 'http'; import fs from 'fs'; import zlib from 'zlib'; import path from 'path';
const root='/home/claude/depot-9/docs', T={'.html':'text/html','.js':'text/javascript','.wasm':'application/wasm'};
const s=http.createServer((q,r)=>{const f=path.join(root,q.url=='/'?'index.html':q.url.split('?')[0]);if(!fs.existsSync(f)){r.writeHead(404);return r.end()}const z=zlib.gzipSync(fs.readFileSync(f),{level:1});r.writeHead(200,{'Content-Type':T[path.extname(f)]||'application/octet-stream','Content-Encoding':'gzip','Content-Length':z.length});r.end(z)}).listen(8123);
const b=await p.launch({executablePath:'/usr/bin/google-chrome',headless:'new',args:['--no-sandbox','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--autoplay-policy=no-user-gesture-required','--window-size=960,540'],protocolTimeout:300000});
const g=await b.newPage(); await g.setViewport({width:960,height:540}); const seen={};
g.on('console',m=>{const t=m.text(); if((seen[t]=(seen[t]||0)+1)<3) console.log('['+m.type()+']',t.slice(0,400))}); g.on('pageerror',e=>console.log('PAGEERR',e.message)); g.on('requestfailed',r=>console.log('FAIL',r.url()));
const t0=Date.now(); await g.goto('http://localhost:8123/'); await g.waitForFunction(()=>!document.getElementById('load'),{timeout:240000,polling:500}); console.log('geladen nach',Date.now()-t0);
const w=ms=>new Promise(r=>setTimeout(r,ms)); const shot=n=>g.screenshot({path:'/tmp/w_'+n+'.jpg',type:'jpeg',quality:88});
await w(5000); const k=async(c,n=1)=>{for(let i=0;i<n;i++){await g.keyboard.down(c);await w(350);await g.keyboard.up(c);await w(500)}};
await k('ArrowDown',2); await k('Enter'); await w(1500); await shot('p0'); await k('ArrowRight',+(process.argv[4]||3)); const t1=Date.now(); await k('Enter'); await w(1200); await shot('p1');
await w(+(process.argv[2]||45)*1000); await shot('p2'); await k('ArrowUp',0); await k('Enter'); await w(9000); await shot('p3'); await g.keyboard.down('ArrowUp'); await w(9000); await g.keyboard.up('ArrowUp'); await shot('p4');
if(process.argv[3]){ await k('Escape'); await w(800); await k('ArrowUp'); await k('Enter'); await w(2000); await k('ArrowDown',2); await k('Enter'); await w(800); await k('ArrowUp'); await k('Enter'); await w(20000); await shot('p5'); }
await b.close(); s.close();
