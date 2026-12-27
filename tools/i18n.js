// Вшивает переводы в game/index.html.
// game/i18n/en.txt — все английские строки игры, по одной в строке (порядок важен).
// game/i18n/<язык>.txt — переводы: строки вида «номер|перевод»; «=» значит «как по-английски».
// {0}, {1}… — места для чисел и имён, они должны остаться в переводе.
// Запуск: node tools/i18n.js
const fs = require('fs');
const path = require('path');
const root = path.join(__dirname, '..');
const dir = path.join(root, 'game', 'i18n');
const htmlPath = path.join(root, 'game', 'index.html');

const en = fs.readFileSync(path.join(dir, 'en.txt'), 'utf8').replace(/\n$/, '').split('\n');
const langs = fs.readdirSync(dir).filter(f => /^[a-z]{2}\.txt$/.test(f) && f !== 'en.txt').map(f => f.slice(0, 2)).sort();
const out = {};
let bad = 0;
for (const lg of langs) {
  const arr = new Array(en.length).fill('');
  const lines = fs.readFileSync(path.join(dir, lg + '.txt'), 'utf8').split('\n');
  for (const ln of lines) {
    if (!ln.trim()) continue;
    const m = ln.match(/^(\d+)\|(.*)$/);
    if (!m) { console.warn(lg, 'не разобрал строку:', ln.slice(0, 60)); bad++; continue; }
    const i = +m[1];
    let v = m[2].trim();
    if (i >= en.length) { console.warn(lg, 'номер вне списка:', i); bad++; continue; }
    if (v === '=') v = en[i];
    if ((v.match(/\{\d\}/g) || []).some(x => !en[i].includes(x))) { console.warn(lg, i, 'не совпадают {n}:', en[i], '→', v); bad++; v = ''; }
    arr[i] = v;
  }
  const done = arr.filter(Boolean).length;
  console.log(lg + ': ' + done + '/' + en.length);
  // trailing empty entries are dropped to keep the page smaller
  while (arr.length && !arr[arr.length - 1]) arr.pop();
  out[lg] = arr;
}

const block = '/*I18N-START*/const I18N_EN=' + JSON.stringify(en) + ';\nconst I18N={};\n' +
  langs.map(lg => 'I18N.' + lg + '=' + JSON.stringify(out[lg]) + ';').join('\n') + '/*I18N-END*/';
let html = fs.readFileSync(htmlPath, 'utf8');
if (html.includes('/*I18N-START*/')) html = html.replace(/\/\*I18N-START\*\/[\s\S]*?\/\*I18N-END\*\//, () => block);
else {
  const at = html.indexOf('/* ---------- languages:');
  if (at < 0) throw new Error('не нашёл место для переводов');
  html = html.slice(0, at) + block + '\n' + html.slice(at);
}
fs.writeFileSync(htmlPath, html);
if (bad) console.warn('предупреждений:', bad);
