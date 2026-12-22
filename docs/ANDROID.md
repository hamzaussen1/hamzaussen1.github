# Сборка для Google Play

Игра упакована в Android-приложение через Capacitor 8. Все файлы (страница, шрифты, музыка) лежат внутри приложения, разрешения INTERNET нет: игра работает без сети.

- Пакет: `io.github.hamzaussen1.pocketworlds` (после первой загрузки в Play Console поменять нельзя)
- minSdk 24 (Android 7), targetSdk 36 (Android 16)
- Иконка и заставка: светлячок Люм, `android/app/src/main/res/mipmap-*`, `drawable*/splash.png`

## Что нужно

- Node 22+, JDK 21, Android SDK (platforms;android-36, build-tools;36.0.0), путь в `android/local.properties` (`sdk.dir=...`)
- Ключ загрузки `upload-keystore.jks` и файл `android/keystore.properties` (в git не попадают):

```
storeFile=/полный/путь/upload-keystore.jks
storePassword=...
keyAlias=upload
keyPassword=...
```

## Сборка

```
npm install
npm run android
```

Готовый файл: `android/app/build/outputs/bundle/release/app-release.aab`.

Перед каждой новой загрузкой в Play Console увеличьте `versionCode` (и при желании `versionName`) в `android/app/build.gradle`.

## Кнопка «Открыть всё»

В релизе она скрыта. Открыть её для проверки можно только в браузерной версии с `?dev` в адресе.
