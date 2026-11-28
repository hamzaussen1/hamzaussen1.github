// Собирает game/index.html в полноценную HTML-страницу для Electron (desktop/app/index.html).
const fs = require('fs');
const path = require('path');

const root = path.join(__dirname, '..');
const src = fs.readFileSync(path.join(root, 'game', 'index.html'), 'utf8');
const out = `<!doctype html>
<html lang="ru">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
</head>
<body>
${src}
</body>
</html>
`;
const dir = path.join(root, 'desktop', 'app');
fs.mkdirSync(dir, { recursive: true });
fs.writeFileSync(path.join(dir, 'index.html'), out);
fs.cpSync(path.join(root, 'game', 'music'), path.join(dir, 'music'), { recursive: true });
console.log('Built desktop/app/index.html (+ music)');
