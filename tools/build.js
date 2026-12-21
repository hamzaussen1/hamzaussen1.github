// Собирает игру из game/index.html:
//  - dist/index.html: сжатая версия для публикации (CSS и JS минифицированы, лишние пробелы убраны)
//  - desktop/app/index.html: та же сжатая страница для Electron
// Музыка копируется рядом в папку music.
const fs = require('fs');
const path = require('path');
const zlib = require('zlib');

const root = path.join(__dirname, '..');
const src = fs.readFileSync(path.join(root, 'game', 'index.html'), 'utf8');

let esbuild = null;
try { esbuild = require('esbuild'); } catch (e) { console.warn('esbuild не установлен: сборка без сжатия (npm i)'); }

function minify(html) {
  if (!esbuild) return html;
  html = html.replace(/<style>([\s\S]*?)<\/style>/g, (m, css) =>
    '<style>' + esbuild.transformSync(css, { loader: 'css', minify: true, charset: 'utf8' }).code.trim() + '</style>');
  // the game code is minified, then packed with deflate and unpacked by the browser on load (DecompressionStream)
  html = html.replace(/<script>([\s\S]*?)<\/script>/g, (m, js) => {
    if (js.length < 5000) return m;
    const code = esbuild.transformSync(js, { loader: 'js', minify: true, charset: 'utf8', target: 'es2020' }).code;
    // packing needs a dynamically added <script>, which a strict page policy (like claude.ai artifacts) blocks: only pack when asked
    if (!process.env.PACK) return '<script>' + code.trim().replace(/<\/script/gi, '<\\/script') + '</script>';
    const packed = zlib.deflateRawSync(Buffer.from(code, 'utf8'), { level: 9 }).toString('base64');
    return '<script>(async()=>{try{const b=Uint8Array.from(atob("' + packed + '"),c=>c.charCodeAt(0));' +
      'const t=await new Response(new Blob([b]).stream().pipeThrough(new DecompressionStream("deflate-raw"))).text();' +
      'const e=document.createElement("script");e.textContent=t;document.body.appendChild(e)}catch(err){document.body.innerHTML="<p style=\'color:#fff;padding:24px;font:16px sans-serif\'>Обнови браузер, чтобы запустить игру.</p>"}})()</script>';
  });
  // whitespace between tags in the markup (scripts and styles are already compact)
  const parts = html.split(/(<script>[\s\S]*?<\/script>|<style>[\s\S]*?<\/style>)/);
  return parts.map((p, i) => i % 2 ? p : p.replace(/>\s+</g, '><').replace(/\s{2,}/g, ' ')).join('');
}

// built-in fonts: game/fonts/*.woff2 become data: addresses, so the page needs no internet for its look
function inlineFonts(html) {
  return html.replace(/url\(fonts\/([\w.-]+\.woff2)\)/g, (m, f) =>
    'url(data:font/woff2;base64,' + fs.readFileSync(path.join(root, 'game', 'fonts', f)).toString('base64') + ')');
}

const body = minify(inlineFonts(src));
const page = `<!doctype html><html lang="ru"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><title>Карманные миры</title></head><body>${body}</body></html>`;

// dist/ is published as a claude.ai artifact, which wraps the page in its own document: keep it a fragment there
for (const [dir, html] of [[path.join(root, 'dist'), body], [path.join(root, 'desktop', 'app'), page]]) {
  fs.mkdirSync(dir, { recursive: true });
  fs.writeFileSync(path.join(dir, 'index.html'), html);
  fs.cpSync(path.join(root, 'game', 'music'), path.join(dir, 'music'), { recursive: true });
}
console.log(`Built dist/ and desktop/app/: ${(src.length / 1024).toFixed(0)} KB → ${(Buffer.byteLength(page) / 1024).toFixed(0)} KB`);
