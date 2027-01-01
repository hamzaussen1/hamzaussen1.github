# Ответы для Play Console — «Карманные миры»

Проверено по коду игры (game/index.html) и сборке Android 01.01.2027:

- **Реклама.** Есть. В Android-приложении стоит библиотека **Yandex Mobile Ads 8.6.0** (`android/app/.../PwAdsPlugin.java`): полноэкранная реклама иногда между забегами и видео за награду по кнопке «Удвоить за видео». В версии для Яндекс Игр рекламу показывает SDK платформы. В веб-версии рекламы нет.
- **Сеть.** Сама игра в сеть не ходит: нет `fetch`, WebSocket и `sendBeacon`, единственный `XMLHttpRequest` читает встроенную музыку. В сеть ходит только библиотека рекламы.
- **Аналитика, покупки.** Нет: ни Firebase, ни gtag, ни платёжных библиотек.
- **Разрешения Android.** В манифесте игры своих разрешений нет. Библиотека рекламы при сборке добавляет `INTERNET`, `ACCESS_NETWORK_STATE` и `com.google.android.gms.permission.AD_ID`.
- **Хранение.** Только `localStorage` на устройстве: прогресс, рекорды, настройки.
- **«Поделиться».** По нажатию игрока открывается системное окно `navigator.share` с коротким текстом результата. Если окна нет, текст копируется в буфер обмена.

---

## 1. Политика конфиденциальности (Policy → App content → Privacy policy)

Google нужна **публичная ссылка** на страницу. Файл `store/privacy.html` готов, его нужно где-то выложить. Варианты:

- **GitHub Pages этого репозитория.** Settings → Pages → Deploy from branch. Ссылка будет вида `https://hamzaussen1.github.io/hamzaussen1.github/store/privacy.html`.
- **Google Сайты** или любой хостинг: скопировать текст страницы.

Перед публикацией впиши свою почту вместо `[адрес почты разработчика]` и `[developer email address]`: Google требует контакт.

## 2. Безопасность данных (App content → Data safety)

Из-за рекламы ответ теперь **Yes**: Google считает, что данные, которые собирает рекламная библиотека внутри приложения, собирает приложение.

Перед отправкой сверь с официальной страницей Яндекса «Data safety in Google Play» для Mobile Ads SDK: https://boost.yandex.ru/doc/en/ad-monetization/dev/android/app-privacy-android . Если там указан другой список, бери их список. Ниже типовой набор для рекламной библиотеки.

| Вопрос | Ответ |
|---|---|
| Does your app collect or share any of the required user data types? | **Yes** |
| Is all of the user data collected by your app encrypted in transit? | **Yes** (HTTPS) |
| Do you provide a way for users to request that their data is deleted? | **No**: у разработчика данных нет. Рекламный ID игрок сбрасывает в настройках телефона. |

Типы данных (в каждом отметь **Collected** и **Shared**, обработка **не эфемерная**, сбор **обязательный** (required), цели **Advertising or marketing** и **Fraud prevention, security, and compliance**; для Diagnostics ещё **Analytics**):

| Категория | Тип |
|---|---|
| Location | **Approximate location** (по IP) |
| App activity | **App interactions** (показы и нажатия рекламы) |
| App info and performance | **Crash logs**, **Diagnostics** |
| Device or other IDs | **Device or other IDs** (рекламный ID) |

Всё остальное (имя, почта, контакты, фото, файлы, точное местоположение, платежи, здоровье) отмечай **No**.

Прогресс игры, рекорды и настройки по-прежнему хранятся только на устройстве: их указывать не нужно.

## 3. Возрастной рейтинг (App content → Content rating, анкета IARC)

**Категория:** Game (Игры).
**Email для сертификата:** твоя почта.

| Раздел анкеты | Ответ | Комментарий |
|---|---|---|
| Violence (насилие) | **Yes** | Мультяшное, фантастическое: светлячок стреляет по существам в «Эхо», клетки уничтожают микробов, на «Кухне» отгоняют жуков. |
| — Realistic violence / people harmed | No | Людей и животных не ранят, крови нет («кровь» есть только как фон-сосуды в «Иммунитете»). |
| — Cartoon / fantasy violence only | Yes | |
| — Blood, gore | No | |
| Fear (страх, хоррор) | No | |
| Sexuality, nudity | No | |
| Language (ругательства) | No | |
| Controlled substances (наркотики, алкоголь, табак) | No | |
| Gambling (азартные игры, имитация казино) | No | Монеты внутри игры не покупаются за деньги и не выводятся. |
| Loot boxes / random paid items | No | |
| User interaction: users can communicate / share content | No | Чата нет. Кнопка «Поделиться» отправляет текст через системное окно, это не общение внутри игры. |
| Shares user location | No | |
| Digital purchases | No |
| Contains ads | Yes | Если анкета спросит про рекламу. | |
| Unrestricted internet access / web browser | No | |

Ожидаемый результат: **PEGI 7 / ESRB Everyone 10+ / «6+» или «7+»** в зависимости от региона, из-за мультяшного насилия. Если какой-то регион даст 3+, тоже нормально.

## 4. Другие разделы «App content»

| Раздел | Ответ |
|---|---|
| Ads (реклама) | **Yes, my app contains ads** |
| App access (доступ к приложению) | **All functionality is available without special access**: входа и пароля нет. |
| Target audience and content (целевая аудитория) | Возраст **13+**: 13–15, 16–17, 18+. Детские группы младше 13 не отмечай, иначе включатся строгие правила Families Policy и проверка «Подходит для детей». Позже можно расширить. |
| Appeals to children? | No |
| News app | No |
| COVID-19 contact tracing | No |
| Government app | No |
| Financial features | No features |
| Health | No health features (в «Иммунитете» только игровой сюжет, не медицинский совет) |
| Data deletion URL | Не требуется: аккаунтов нет, у разработчика данных нет. |
| Advertising ID (Policy → App content → Advertising ID) | **Yes**, приложение использует рекламный ID. Цель: **Advertising or marketing**. |

## 5. Карточка в магазине (Main store listing)

- **Название, описания:** `store/listing-ru.md`, `store/listing-en.md`.
- **Графика:** `store/graphics/`. Иконка `icon-512.png`, баннер `feature-1024x500.png`, скриншоты `4k/` (2160×3840).
- **Категория:** Игры → Казуальные. Теги: Аркады, Головоломки, Офлайн.
- **Контакты:** почта обязательна, сайт по желанию (можно ссылку на веб-версию игры).

## 6. Реклама: как начать получать деньги

Сейчас в `android/app/src/main/res/values/ads.xml` стоят **тестовые ID Яндекса** (`demo-interstitial-yandex`, `demo-rewarded-yandex`). Реклама показывается, но денег не приносит. Чтобы реклама платила:

1. Зарегистрируйся в Рекламной сети Яндекса: https://partner.yandex.ru (вход через Яндекс ID). Оформи выплаты как самозанятый, ИП или юрлицо.
2. Добавь приложение (Android, пакет `io.github.hamzaussen1.pocketworlds`; ссылку на Google Play можно указать после публикации).
3. Создай два рекламных блока: **Interstitial** (полноэкранный) и **Rewarded** (с вознаграждением). У каждого будет ID вида `R-M-1234567-1`.
4. Пришли мне эти два ID: это не секрет, их можно писать в чат. Я вставлю их в `ads.xml` и соберу новую версию.
5. После публикации добавь на сайт разработчика, указанный в Google Play, файл `app-ads.txt` со строкой, которую даст кабинет РСЯ.

**Яндекс Игры.** Там реклама уже подключена через SDK платформы: деньги начисляются на аккаунт разработчика Яндекс Игр, отдельные ID не нужны.
