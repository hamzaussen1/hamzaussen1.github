// Собирает версию для Яндекс Игр: release/yandex-build/ и архив store/yandex/karmannye-miry-yandex.zip
// (index.html в корне архива, рядом папка music).
//  - подключает SDK (/sdk.js), вызывает YaGames.init, LoadingAPI.ready, GameplayAPI start/stop;
//  - язык берётся из SDK (environment.i18n.lang) через window.__ylang, если игрок не выбрал язык сам в настройках;
//  - прогресс (ключи echoloop_* в localStorage) копируется в данные игрока (player.setData) и при запуске
//    берётся оттуда, если облачная копия новее; без SDK или без сети игра работает на localStorage;
//  - при сворачивании вкладки и по событию game_api_pause игра ставится на паузу и звук выключается;
//  - реклама: window.__yaAds (полноэкранная между забегами и видео за награду) для рекламного слоя игры AD;
//  - нет контекстного меню, выделения текста и прокрутки страницы; тестовая кнопка «Открыть всё» скрыта.
// Запуск: node tools/build-yandex.js
const fs = require('fs');
const path = require('path');
const { execFileSync } = require('child_process');

const root = path.join(__dirname, '..');
const src = fs.readFileSync(path.join(root, 'game', 'index.html'), 'utf8');

let esbuild = null;
try { esbuild = require('esbuild'); } catch (e) { console.warn('esbuild не установлен: сборка без сжатия (npm i)'); }

const inlineFonts = html => html.replace(/url\(fonts\/([\w.-]+\.woff2)\)/g, (m, f) =>
  'url(data:font/woff2;base64,' + fs.readFileSync(path.join(root, 'game', 'fonts', f)).toString('base64') + ')');

function minify(html) {
  if (!esbuild) return html;
  html = html.replace(/<style>([\s\S]*?)<\/style>/g, (m, css) =>
    '<style>' + esbuild.transformSync(css, { loader: 'css', minify: true, charset: 'utf8' }).code.trim() + '</style>');
  html = html.replace(/<script>([\s\S]*?)<\/script>/g, (m, js) => {
    if (js.length < 5000) return m;
    const code = esbuild.transformSync(js, { loader: 'js', minify: true, charset: 'utf8', target: 'es2020' }).code;
    return '<script>' + code.trim().replace(/<\/script/gi, '<\\/script') + '</script>';
  });
  const parts = html.split(/(<script>[\s\S]*?<\/script>|<style>[\s\S]*?<\/style>)/);
  return parts.map((p, i) => i % 2 ? p : p.replace(/>\s+</g, '><').replace(/\s{2,}/g, ' ')).join('');
}

let body = minify(inlineFonts(src));
// the game script waits until the SDK and the saved progress are ready: it is kept as text and started by the bridge
const big = [...body.matchAll(/<script>([\s\S]*?)<\/script>/g)].sort((a, b) => b[1].length - a[1].length)[0];
if (!big || big[1].length < 100000) throw new Error('game script not found');
body = body.slice(0, big.index) + '<script type="text/plain" id="yaGame">' + big[1] + '</script>' + body.slice(big.index + big[0].length);

// the bridge between the game and the Yandex Games SDK (plain ES5, runs before the game)
const bridge = `(function(){
var KEY=/^echoloop/,TS='echoloop__ya_ts',ysdk=null,player=null,booted=false,readySent=false,playing=false,timer=null,lastSave=0,P=Storage.prototype,oSet=P.setItem,oRem=P.removeItem;
function ls(){try{return window.localStorage}catch(e){return null}}
function own(k){return KEY.test(k)&&k!==TS}
function stamp(){try{oSet.call(ls(),TS,String(Date.now()))}catch(e){}}
P.setItem=function(k,v){oSet.call(this,k,v);if(this===ls()&&own(k)){stamp();queue()}};
P.removeItem=function(k){oRem.call(this,k);if(this===ls()&&own(k)){stamp();queue()}};
function snapshot(){var L=ls(),o={},total=0;if(!L)return o;for(var i=0;i<L.length;i++){var k=L.key(i);if(!own(k))continue;var v=L.getItem(k);if(v.length>60000)continue;total+=v.length+k.length;if(total>180000)break;o[k]=v}o.__ts=+(L.getItem(TS)||Date.now());return o}
function applyCloud(d){var L=ls();if(!L||!d||!d.__ts)return;if(d.__ts<=+(L.getItem(TS)||0))return;
 var drop=[];for(var i=0;i<L.length;i++){var k=L.key(i);if(own(k)&&!(k in d)&&L.getItem(k).length<=60000)drop.push(k)}for(i=0;i<drop.length;i++)oRem.call(L,drop[i]);
 for(var k2 in d)if(own(k2)&&typeof d[k2]==='string')oSet.call(L,k2,d[k2]);oSet.call(L,TS,String(d.__ts))}
function flush(now){timer=null;if(!player)return;lastSave=Date.now();try{player.setData(snapshot(),!!now).catch(function(){})}catch(e){}}
function queue(){if(!player||timer)return;timer=setTimeout(flush,Math.max(1500,5000-(Date.now()-lastSave)))}
/* the game's own detectLang() reads window.__ylang first; a language the player picked by hand in the settings still wins */
function setLang(){if(!ysdk)return;try{var lang=ysdk.environment.i18n.lang||'';if(lang)window.__ylang=String(lang).toLowerCase()}catch(e){}}
/* ads for the game's AD layer: a fullscreen ad between runs and a rewarded video; the game mutes itself while one plays */
function setAds(){if(!ysdk||!ysdk.adv)return;window.__yaAds={
 inter:function(){return new Promise(function(res){var open=false;try{ysdk.adv.showFullscreenAdv({callbacks:{onOpen:function(){open=true},onClose:function(w){res(open||!!w)},onError:function(){res(false)},onOffline:function(){res(false)}}})}catch(e){res(false)}})},
 reward:function(){return new Promise(function(res){var got=false;try{ysdk.adv.showRewardedVideo({callbacks:{onRewarded:function(){got=true},onClose:function(){res(got)},onError:function(){res(false)}}})}catch(e){res(false)}})}}}
function sendReady(){if(readySent||!booted||!ysdk)return;readySent=true;try{ysdk.features.LoadingAPI.ready()}catch(e){}}
function boot(){if(booted)return;booted=true;var s=document.createElement('script');s.textContent=document.getElementById('yaGame').textContent;document.body.appendChild(s);
 requestAnimationFrame(function(){requestAnimationFrame(sendReady)});setInterval(tick,500)}
function inPlay(){try{return !!(window.__pw&&__pw.playing())}catch(e){return false}}
function tick(){var p=!document.hidden&&inPlay();if(p===playing||!ysdk)return;playing=p;try{var G=ysdk.features.GameplayAPI;if(G)p?G.start():G.stop()}catch(e){}}
function pauseAll(){try{window.__pw&&__pw.pause()}catch(e){}mute(true)}
function mute(on){try{window.__pw&&__pw.mute(on)}catch(e){}}
/* the game itself pauses and mutes when the tab hides; here the progress is also saved to the cloud right away */
document.addEventListener('visibilitychange',function(){if(document.hidden&&player)flush(true);tick()});
document.addEventListener('contextmenu',function(e){e.preventDefault()});
var fallback=setTimeout(boot,5000);
function start(){clearTimeout(fallback);boot()}
if(window.YaGames&&YaGames.init){YaGames.init().then(function(s){ysdk=s;setLang();sendReady();setAds();
  try{s.on('game_api_pause',pauseAll);s.on('game_api_resume',function(){mute(false)})}catch(e){}
  return s.getPlayer({scopes:false}).then(function(p){player=p;return p.getData()}).then(function(d){if(!booted)applyCloud(d);if(booted)queue()})})
 .catch(function(){}).then(start)}else start();
})();`;

const css = '<style>html,body{overscroll-behavior:none;-webkit-user-select:none;user-select:none;-webkit-touch-callout:none;-webkit-tap-highlight-color:transparent}#setAll{display:none!important}</style>';
const page = `<!doctype html><html lang="ru"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover,user-scalable=no"><title>Карманные миры</title><script src="/sdk.js"></script>${css}</head><body>${body}<script>${bridge}</script></body></html>`;

const out = path.join(root, 'release', 'yandex-build');
fs.rmSync(out, { recursive: true, force: true });
fs.mkdirSync(out, { recursive: true });
fs.writeFileSync(path.join(out, 'index.html'), page);
fs.cpSync(path.join(root, 'game', 'music'), path.join(out, 'music'), { recursive: true });

const zipDir = path.join(root, 'store', 'yandex');
const zipFile = path.join(zipDir, 'karmannye-miry-yandex.zip');
fs.mkdirSync(zipDir, { recursive: true });
fs.rmSync(zipFile, { force: true });
execFileSync('zip', ['-q', '-r', '-X', zipFile, 'index.html', 'music'], { cwd: out });
const mb = n => (n / 1048576).toFixed(1) + ' МБ';
console.log(`Built release/yandex-build/ and store/yandex/karmannye-miry-yandex.zip: ${mb(fs.statSync(zipFile).size)} (limit 100 МБ)`);
