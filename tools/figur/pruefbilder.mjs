// Pruefbilder der Figurenansicht (docs/figur/index.html?test), ohne Grafikkarte.
// Aufruf: node tools/figur/pruefbilder.mjs BREITE HOEHE "grad,look,nah,hoch,ziel" ...   -> /tmp/f_0.jpg, /tmp/f_1.jpg, ...
//   look: 0 Spruehdose, 2 Form, 3 Netz, 4 Textur; nah: Abstand als Anteil (1 = ganze Figur); hoch: Kamerahoehe; ziel: Blickhoehe
// Braucht: npm i puppeteer-core three@0.170 (Ordner in NODE_PFAD, Vorgabe: neben diesem Skript), Google Chrome unter CHROME.
// three.js kommt aus dem lokalen Ordner statt von jsDelivr; Schriften werden nicht geladen. Umgebung DPR = Pixeldichte.
import http from 'http'; import fs from 'fs'; import path from 'path'; import { fileURLToPath, pathToFileURL } from 'url';
const hier = path.dirname(fileURLToPath(import.meta.url)), root = path.join(hier, '../../docs/figur');
const pfad = process.env.NODE_PFAD || path.join(hier, 'node_modules');
const p = (await import(pathToFileURL(path.join(pfad, 'puppeteer-core/lib/esm/puppeteer/puppeteer-core.js')).href)).default;
const T = { '.html': 'text/html', '.js': 'text/javascript', '.glb': 'model/gltf-binary', '.jpg': 'image/jpeg' };
const s = http.createServer((q, r) => { const f = path.join(root, q.url.split('?')[0] == '/' ? 'index.html' : q.url.split('?')[0]); if (!fs.existsSync(f)) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'Content-Type': T[path.extname(f)] || 'application/octet-stream' }); r.end(fs.readFileSync(f)); }).listen(8124);
const [W, H] = [+process.argv[2], +process.argv[3]];
const b = await p.launch({ executablePath: process.env.CHROME || '/usr/bin/google-chrome', headless: 'new', args: ['--no-sandbox', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', `--window-size=${W},${H}`] });
const g = await b.newPage(); await g.setViewport({ width: W, height: H, deviceScaleFactor: +(process.env.DPR || 1) });
await g.setRequestInterception(true);
g.on('request', q => { const u = q.url(), m = u.match(/cdn\.jsdelivr\.net\/npm\/three@[\d.]+\/(.*)$/);
  if (m) return q.respond({ status: 200, contentType: 'text/javascript', headers: { 'Access-Control-Allow-Origin': '*' }, body: fs.readFileSync(path.join(pfad, 'three', m[1])) });
  if (u.includes('fonts.g')) return q.abort(); q.continue(); });
g.on('pageerror', e => console.log('SEITENFEHLER', e.message));
await g.goto('http://localhost:8124/?test'); await g.waitForFunction(() => window.__bereit, { timeout: 120000, polling: 300 });
let i = 0; for (const a of process.argv.slice(4)) { const v = a.split(',').map(Number);
  await g.evaluate(v => { window.__bild(...v); }, v); await g.evaluate(() => new Promise(r => requestAnimationFrame(() => r())));
  await g.screenshot({ path: `/tmp/f_${i++}.jpg`, type: 'jpeg', quality: 90 }); }
await b.close(); s.close();
