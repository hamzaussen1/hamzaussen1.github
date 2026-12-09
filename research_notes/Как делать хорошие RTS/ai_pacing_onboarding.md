# ИИ противника, туман войны, темп партии, обучение и ошибки инди-RTS

Ограничения сбора: в этой облачной сессии WebFetch не открыл trac.wildfiregames.com, pcgamesn.com, gameaipro.com и ranu-in.pages.dev (хосты не разрешены сетевыми настройками). Поэтому почти все пункты ниже взяты из сниппетов поиска (WebSearch), а не из полного текста страниц. Где источник — форум или пересказ, это сказано явно.

Целевой проект: небольшая RTS в духе AoE на Rust/Bevy. Цивилизации Каганат и Альдмарк, туман войны с опцией раскрытия карты, сеточный A* с разведением юнитов (separation), 3 уровня сложности. В симуляции ИИ против ИИ 3-я эпоха наступает примерно к 20-й минуте.

## 1. Как устроен ИИ противника в RTS (AoE II, AoE IV, SC2, BAR/Spring, 0 A.D.)

### Вывод
Все рабочие ИИ в RTS — это иерархия менеджеров плюс заранее написанные сценарии: экономика и очередь построек, затем менеджер атак, который собирает «план атаки» (цель, состав армии, путь), и менеджер обороны. Обучаемый или «умный» ИИ используют только исследователи. ИИ AoE2 — система правил «условие → действие» и стратегических чисел; Petra в 0 A.D. — штаб (HQ) с базами, очередями производства и планами атак трёх размеров.

### Найденные факты с источниками
**0 A.D. — Petra**
- Petra произошла от AegisBot. Aegis был ИИ по умолчанию до alpha-16 и сменён Petra в alpha-17 — [Wildfire Trac: AegisBot](https://trac.wildfiregames.com/wiki/AegisBot)
- В исходниках headquarters.js штаб (HQ) описан как место, где «делается большая часть интересного». Штаб управляет базами; база = опорное здание (например, CC) плюс территория — [Petra headquarters.js](https://docs.wildfiregames.com/javascript/petra/headquarters.js.html)
- Менеджер атак выбирает тип атаки и создаёт план атаки: раш малым числом юнитов, стандартная атака средней армией или атака огромной армией — [PetraBot wiki v12](https://trac.wildfiregames.com/wiki/PetraBot?version=12)
- План атаки выбирает игрока-цель и главную вражескую сущность. Производство идёт через три очереди: солдаты, чемпионы, осадные орудия. Класс плана ведёт атаку целиком, от выбора цели до пути к ней. Когда главная цель уничтожена, план берёт новую цель того же игрока, доступную по суше — [Petra attackPlan.js](https://docs.wildfiregames.com/javascript/petra/attackPlan.js.html)
- В alpha 19 Petra получила координацию атак, в alpha 22 — дипломатию и новые стратегии атак. Коммит 2023 года заставляет план ждать, если все его юниты сидят в зданиях — [changelog 0 A.D. (Softpedia)](https://games.softpedia.com/progChangelog/0-A-D-Changelog-91440.html); [gitea wildfiregames](https://gitea.wildfiregames.com/Itms/0ad/src/commit/11c9e33d0f95774e51f35dc1b57820e46e3af4b7)

**AoE II — скриптовый ИИ на правилах**
- Скрипт ИИ — набор правил `defrule` (факты → действия). Помимо этого есть цели (goals), константы (defconst) и около 200 «стратегических чисел» (SN), которыми можно пользоваться как дополнительными целями. Часть SN не работает: это наследие AoE1 или они так и не были доделаны — [AI Scripting Encyclopedia: Strategic Numbers](https://airef.github.io/strategic-numbers/sn-index.html); [airef: Defconsts, Goals, SNs](https://airef.github.io/resources/articles/defconsts-goals-sns-1.html)
- Значения SN по умолчанию часто бессмысленны и путают новичков-скриптеров. Есть отдельная статья о 17 SN, которые стоит сменить сразу — [airef: 17 SN defaults](https://airef.github.io/resources/articles/sn-defaults-to-change.html)
- Сообщество описывает ИИ как серию команд, которые говорят, что строить и (очень окольно) когда. Пример — правило «строй дом, когда запас населения мал» — [форум AoE: build orders](https://forums.ageofempires.com/t/how-can-i-go-about-creating-an-ai-to-execute-build-orders/91242); [форум AoE: three ways to get the AI to attack](https://forums.ageofempires.com/t/three-ways-to-get-the-ai-to-attack/205476)
- Есть внешний инструмент Build Order Workbench: билд-ордер пишется на своём скриптовом языке и сразу симулируется — [Build Order Workbench](https://wraitii.github.io/build-order-workbench/aoe2-scout-report.html)

**BAR / Spring**
- Shard — Lua-фреймворк ИИ поверх обёртки C++ AI-интерфейса Spring, не привязанный к движку. Код разбит на behaviour (поведение юнита) и module (глобальные модули); точка входа ai.lua подключает behaviourfactory, unit, module. Shard — официальный ИИ Evolution RTS и наследник NTai — [Spring wiki: AI:Shard](https://springrts.com/wiki/AI:Shard); [GitHub Shard](https://github.com/spring/Shard); [tomjn: Shard](https://tomjn.com/projects/shard/)
- STAI — Lua-ИИ BAR на базе Shard. Автор и мейнтейнер — Pandaro — [BAR: team](https://www.beyondallreason.info/team)

**StarCraft / академические ИИ**
- Churchill и Buro: оптимизация билд-ордера в StarCraft как задача поиска — [aiide11-bo.pdf](https://www.cs.mun.ca/~dchurchill/publications/pdf/aiide11-bo.pdf); [GameDev.net: Build-Order Optimization](https://gamedev.net/tutorials/programming/artificial-intelligence/build-order-optimization-in-starcraft-r3175)
- Game AI Pro 2, глава 30 (Dave Mark), «Modular Tactical Influence Maps»: карты влияния для тактических и позиционных решений отдельных агентов и малых групп. Бесплатный PDF — [GameAIPro2 Ch30](https://www.gameaipro.com/GameAIPro2/GameAIPro2_Chapter30_Modular_Tactical_Influence_Maps.pdf)
- Карта влияния — пространственное представление того, что ИИ знает о мире — [лекция U. Michigan](https://web.eecs.umich.edu/~sugih/courses/eecs494/fall06/lectures/lecture19-strategy.pdf)

### Выводы для проекта
- Для маленького проекта самая подходящая схема — как у Petra: `Штаб → {Экономика (очередь построек/юнитов по билд-ордеру), Разведка, Атаки (план = цель + состав + сбор в точке + марш + отход), Оборона}`. Каждый менеджер — отдельная Bevy-система, запускаемая раз в 0,5–1 с, а не каждый кадр.
- Билд-ордер лучше держать данными (RON/TOML) на каждую цивилизацию и сложность, как правила `defrule` в AoE2. Тогда баланс меняется без перекомпиляции.
- Простую карту влияния (сетка: сила своих минус сила врага) удобно использовать для выбора цели атаки, места сбора и решения «отступать или нет».
- BT, GOAP и utility AI в коммерческих RTS по найденным источникам не встречаются. Utility-оценка уместна для «что строить дальше», но это мой вывод, а не практика с источником.

### Пробелы
- Устройство ИИ AoE IV (Relic) и встроенного ИИ SC2 (скрипты Blizzard) в доступных источниках не описано.
- Про «AI Ivan» и записи о ИИ The Viper ничего не нашлось.
- Внутренняя архитектура BARb и STAI не найдена.
- Отдельной главы Game AI Pro о билд-ордерах в RTS не нашлось. Оглавление gameaipro.com недоступно из-за сети.

## 2. Сложность: задержка реакции, лимиты APM, бонусы ресурсов, время атак

### Вывод
Задокументирован только читерский уровень SC2: обзор всей карты и +2 к каждой ходке рабочего. Сложность AoE2 DE выражена в поведении (микро, группировка, ранние раши); официальных цифр бонусов нет. Сообщество калибрует уровни через долю ладдер-игроков, которые их побеждают.

### Найденные факты с источниками
- SC2 (Heart of the Swarm): вместо Insane появились три уровня Cheater — Vision (видит ваши юниты), Resources (видит + позже добывает больше) и Insane (видит + добывает больше) — [StarCraft Wiki: AI script](https://starcraft.fandom.com/wiki/AI_script)
- По той же вики читерские уровни добывают +2 минерала и +2 газа за ходку, не истощая месторождения быстрее — [StarCraft Wiki](https://starcraft.fandom.com/wiki/AI_script). Пользователь форума Blizzard утверждает, что Elite видит всю карту всю игру; это не подтверждено — [Blizzard forum](https://us.forums.blizzard.com/en/sc2/t/elite-ai-cheats-vision/2955). В старой ветке упоминается множитель ресурсов 1,5×; версия игры неясна.
- Три старших уровня встроенного ИИ SC2 читерские. Исследователи Tencent (TStarBots) писали, что побеждают именно их — [TNW](https://thenextweb.com/news/tencent-created-ai-agents-that-can-beat-starcraft-2s-cheater-ai); [arXiv 1809.07193](https://arxiv.org/abs/1809.07193v3)
- По оценке на форуме AoE2 DE: около 80% 1v1-ладдера побеждают Hard, около 50% — Extreme; DE AI на Moderate ≈ 600 Elo. Результат сильно зависит от карты (Arena и водные карты легче Arabia) — [форум AoE: AOE 2 AI difficulty](https://forums.ageofempires.com/t/aoe-2-ai-difficulty/133062)
- Самый заметный скачок называют Hard → Hardest; на Extreme ИИ уворачивается от снарядов, использует формации, делает drush. Об оригинальном ИИ сказано, что на Hardest он «читерит, но не умеет контрить юниты» — [форум AoE](https://forums.ageofempires.com/t/aoe-2-ai-difficulty/133062/7); [Steam DE discussions](https://steamcommunity.com/app/813780/discussions/0/2260186248415419759/)
- Жалобы «Hard is way too hard» и «Difficulty is way too hard» на форуме AoE2 DE: игроки жалуются на резкие скачки сложности — [форум AoE](https://forums.ageofempires.com/t/hard-is-way-too-hard/233965); [форум AoE](https://forums.ageofempires.com/t/difficultly-is-way-too-hard/54416)
- AoE IV: ветка «Sweaty AI» — одиночные игроки жалуются на слишком потный ИИ — [форум AoE](https://forums.ageofempires.com/t/feedback-on-singleplayer-sweaty-ai/219399)
- Tempest Rising (2025): рецензент GameWatcher считает ИИ в схватке слишком агрессивным и негибким даже на Easy — [GameWatcher](https://www.gamewatcher.com/tempest-rising/review)
- Исследователи ИИ считают обязательным ограничение APM для ИИ в реальном времени — [CNRS news](https://news.cnrs.fr/print/1083)

### Выводы для проекта
- В 3 уровнях сложности стоит менять в первую очередь честные параметры: (а) задержку реакции на атаку и угрозу (например, 8 / 4 / 1,5 с); (б) лимит приказов в минуту (например, 20 / 60 / 150); (в) сколько рабочих делать до первой атаки и время первой атаки (лёгкий не атакует до 2-й эпохи плюс N минут); (г) микро — фокус огня и отвод раненых только на «тяжёлом». Бонус ресурсов (×1,2–1,5) лучше вынести в отдельный явно подписанный уровень вроде «Безумный (читерит)», как Cheater в SC2. Конкретные цифры — моё предложение, а не данные из источников.
- Лёгкий уровень не должен рашить: жалобы на Tempest Rising и AoE4 — именно на агрессивный Easy и «потный» ИИ.
- Для калибровки уровней стоит гонять ИИ против ИИ и смотреть процент побед и время до первого боя (у вас это уже настроено).

### Пробелы
- Официальные цифры AoE2 DE и AoE IV о ресурсных бонусах и времени реакции ИИ не найдены.
- Документированных лимитов APM по уровням сложности ни в одной игре не нашлось.

## 3. Туман войны и карты: дальность обзора, состояния «разведано / видно», размер карты и ресурсы

### Вывод
Стандарт — три состояния: «не разведано» (чёрное), «разведано, но не видно» (серое: рельеф плюс здания в последнем увиденном состоянии, юниты скрыты) и «видно». Здания в сером тумане — «призраки»: последнее увиденное состояние без анимации. Обзор в AoE2 измеряется в тайлах; разведчик видит дальше всех, здания усиливаются технологиями. В DE обзор зданий ограничен 20 (по данным форума).

### Найденные факты с источниками
- Wiki Warcraft: серые «разведанные» области хранят рельеф и здания, стоявшие на момент разведки. Всё построенное или передвинутое позже скрыто до новой разведки. Неразведанное — отдельная чёрная пелена (shroud) — [warcraft.wiki.gg: Fog of War](https://warcraft.wiki.gg/wiki/Fog_of_War)
- Документация движка BFME: у каждого здания две битовые маски — «видно сейчас» и «когда-либо разведано». Ранее увиденные здания остаются видимыми, но их анимация замораживается. Маска разведки обновляется каждый кадр и никогда не сбрасывается — [BFME docs: Fog of War](https://bfme-docs.pages.dev/documentation/gameplay/fog-of-war)
- Обзор техник: противник в тумане показан устаревшим, в последнем увиденном состоянии — [FOW research](https://petermcp.github.io/FOW-research)
- Реализация: три состояния (hidden, explored, visible) со своими текстурами и оттенками — [FogOfWar RTS docs](https://rts-fogofwar.netlify.app/FogOfWar_RTS_Documentation.pdf). Дешёвый способ — две render-текстуры: статичная для разведанного и сбрасываемая для видимого — [Unity discussions](https://discussions.unity.com/t/cheap-way-in-making-fog-of-war-718249/718249). Сеточный FoW в UE4 с плавным угасанием; осторожно, обзор может «просвечивать» через тонкие стены — [minmax devlog](https://minmax.itch.io/operators/devlog/222177/rendering-grid-based-fog-of-war-in-unreal-engine-4-part-1)
- AoE2: линии Eagle Scout и Scout Cavalry — лучшие разведчики благодаря большому обзору и скорости — [Liquipedia: Scouting](https://liquipedia.net/ageofempires/Scouting); [Liquipedia: Eagle Scout](https://liquipedia.net/ageofempires/Eagle_Scout)
- AoE2: Town Watch даёт +4 к обзору зданий, City Watch +3 (кроме ферм). У тевтонов TC получает +5 к обзору. Апгрейды Fletching увеличивают обзор TC — [AoE wiki: City Watch](https://ageofempires.fandom.com/wiki/City_Watch); [AoE wiki: Town Center](https://ageofempires.fandom.com/wiki/Town_Center_(Age_of_Empires_II)); [Forgotten Empires changelog](https://www.forgottenempires.net/age-of-empires-2-hd/changelog)
- Пехота AoE2 получает +2 к обзору в Феодальную эпоху (в одной из версий) — [Liquipedia](https://liquipedia.net/ageofempires/Scouting)
- AoE2 DE: обзор зданий ограничен 20 тайлами (форумная тема; версия неясна) — [форум AoE: LOS of buildings is limited to 20](https://forums.ageofempires.com/t/los-of-buildings-is-limited-to-20/69974)
- Высота рельефа в AoE2 влияет на бой (бонус урона с возвышенности) — [AoE wiki: Elevation](https://ageofempires.fandom.com/wiki/Elevation)
- Официальный урок AoE2 «Exploring the Map» учит выводить разведчика в первые секунды — [ageofempires.com: Learn to play](https://ageofempires.com/learn-to-play/expanding-your-empire-aoe2)

### Выводы для проекта
- Ориентиры обзора по памяти (не проверены, см. пробелы): крестьянин ~4, пехота ~4–6, лучник ~6–8, конный разведчик ~4 (+ апгрейды) … TC ~8. Порядок величин в тайлах: здание ≥ разведчик > дальнобойные > ближний бой ≥ рабочий. Дальность атаки должна быть меньше или равна обзору, иначе юнит стреляет «вслепую».
- Если в проекте ещё нет «призраков» зданий в сером тумане, их стоит добавить: хранить для каждого игрока снимок (тип, позиция, владелец, % HP) на момент последнего наблюдения. Это нужно и ИИ, чтобы «честный» ИИ атаковал по знаниям, а не по истинному состоянию.
- Видимость считать на сетке раз в 0,2–0,25 с, а не каждый кадр. Шейдер плавно интерполирует между состояниями.

### Пробелы
- Точной таблицы базового обзора AoE2 (крестьянин, разведчик, TC, лучники) из Liquipedia или AoE2 Sheet получить не удалось: страницы не открылись, сниппеты неполные.
- Данных о размерах карт и раскладке ресурсов (число тайлов, расстояние между стартами, количество золота и камня) не найдено. Вопрос не закрыт.

## 4. Темп партии: длительность, первый бой, переходы между эпохами, контроль снежного кома

### Вывод
Медиана рейтинговой 1v1 в AoE IV — около 22 минут (на некоторых патчах 25). AoE2: Феодальная эпоха ≈ 9:10–11:00, Замки ≈ 17 мин при буме; многие ранкед-игры кончаются в Феодальной или в начале Замков. SC2 (про-GSL 2011–12): в среднем ≈ 18–19 игровых минут, зеркальные матчапы 11–13. Ваш темп «3-я эпоха к 20-й минуте» близок к AoE2/AoE4, если 3-я эпоха ≈ Замки (AoE2) или Castle (AoE4).

### Найденные факты с источниками
- AoE IV, рейтинговые 1v1 (AoE4World, патч 3327): медиана 22,2 мин по 54 430 играм, по цивилизациям 21–24 мин. На патче 4553 у House of Lancaster медиана 25,4 мин (77 556 игр) — [AoE4World stats](https://aoe4world.com/stats/rm_solo/civilizations/chinese?patch=3327); [AoE4World patch 4553](https://aoe4world.com/stats/rm_solo/civilizations/house_of_lancaster?patch=4553)
- AoE2: идеальная Феодальная эпоха без бонусов цивилизации — около 10:00–11:xx; в соревновательной игре нажимают переход в 9:10–10:25. Замки ≈ 17:xx при буме 28+2 жителя — [Steam AoE2 HD discussion](https://steamcommunity.com/app/221380/discussions/0/144513670979166692); [форум AoE: Age up times](https://forums.ageofempires.com/t/age-up-times/111097); [GuildOrder: Castle age timings](https://guildorder.com/games/aoe2/wiki/castle-age-timings)
- AoE2: на турнире Wololo четыре игры шли дольше 40 мин. Утверждается, что в ранкеде почти все игры заканчиваются в Феодальной эпохе или в первые 3–4 минуты Замков (форум) — [форум AoE: What is the multiplayer battle length targeted?](https://forums.ageofempires.com/t/what-is-the-multiplayer-battle-lenght-targeted/128897). На форуме также предлагали стандартизировать игры до 30 минут — [форум AoE](https://forums.ageofempires.com/t/standardize-games-to-30-minutes/218364)
- SC2: средняя игра GSL ≈ 18:43 игрового времени; ZvZ 13,0, PvP 11,2 мин; Blizzard якобы хотела 20–30 игровых минут. «Игровые минуты» тогда шли на Normal speed и были длиннее реальных на Faster (×1,4) — [TL.net: Average game length in GSL](https://tl.net/forum/starcraft-2/240774-average-game-length-in-gsl); [Liquipedia: Game Speed](https://liquipedia.net/starcraft2/Game_Speed); [TL.net: ideal match duration](https://tl.net/blogs/307142-gsl-what-is-the-ideal-match-duration)
- Northgard: раунд может закончиться быстрее обычной RTS, потому что не обязательно уничтожать соперника; победные условия разнообразны, как в 4X — [Gamereactor: Northgard review](https://www.gamereactor.eu/northgard-review/); [TechRaptor preview](https://techraptor.net/gaming/previews/northgard-preview-viking-smoothie)

### Выводы для проекта
- Целевые цифры, если ориентир — AoE: 1v1 против ИИ 20–30 мин; 2-я эпоха 8–11 мин; 3-я эпоха 16–20 мин; первая разведка врага до 3–5 мин; первый контакт армий (харасс) около 7–10 мин, то есть в начале 2-й эпохи. Ваши ~20 мин до 3-й эпохи — на верхней границе; для «весёлого» skirmish против ИИ это нормально.
- Против снежного кома: (а) TC/главное здание сильно стреляет при укрытии рабочих (Town Bell в AoE); (б) бесплатный или дешёвый ремонт; (в) рост стоимости вторых и третьих баз; (г) альтернативные победные условия (Northgard). Это общая практика; конкретных статей о «comeback mechanics» с цифрами я не нашёл.

### Пробелы
- Время первого военного контакта со статистикой (медиана по реплеям) не найдено.
- Свежего среднего по ладдеру SC2 не найдено, только про-GSL 2011–12.

## 5. Обучение: AoE IV Art of War, SC2, Northgard, Against the Storm

### Вывод
AoE IV: обязательная «Миссия ноль» при первом запуске (сбор ресурсов, войска, переход в новую эпоху) → испытания Art of War с медалями (бронза, серебро, золото) по измеримым целям → кампании и схватки. Испытания учат конкретным мультиплеерным навыкам (ранняя экономика, бой) и дают повод перепроходить ради золота.

### Найденные факты с источниками
- AoE IV: «Mission Zero» запускается автоматически при первом входе и учит сбору ресурсов, производству и управлению войсками, переходу в следующую эпоху — [ageofempires.com: Quickstart guide AoE IV](https://ageofempires.com/news/quickstart-guide-age-of-empires-iv)
- Art of War — испытания, которые помогают расти и проверяют навыки. Пример — «Early Economy»: построить Landmark и перейти из I во II эпоху. Есть медали и достижения («Precious Medals» — медали в 3 испытаниях, «Challenge Taker» — первое золото) — [Xbox Wire: AoE IV achievements](https://news.xbox.com/en-us/2021/10/11/age-of-empires-iv-achievements-revealed/); [AoE wiki: Early Economy](https://ageofempires.fandom.com/wiki/Early_Economy_(Age_of_Empires_IV))
- Порог золота в «Advanced Combat»: потерять меньше 16 юнитов — [AoE wiki: Advanced Combat](https://ageofempires.fandom.com/wiki/Advanced_Combat)
- Позже добавили Art of War для конкретных цивилизаций (Адам Изгрин: цивилизации сильнее различаются) — [ageofempires.com: Art of War plus plus](https://www.ageofempires.com/news/art-of-war-plus-plus/); [Tom's Guide](https://www.tomsguide.com/features/age-of-empires-iv-best-civilization-beginners)
- Tom's Guide: кампания и схватки учат стратегии и тактике, а Art of War готовит к мультиплеерной мете — [Tom's Guide](https://www.tomsguide.com/features/age-of-empires-iv-best-civilization-beginners)
- AoE2 DE: официальные уроки «Learn to play» (разведка, оборона) на ageofempires.com — [ageofempires.com: defending](https://ageofempires.com/learn-to-play/defending-your-empires-aoe2)
- Northgard: в раннем доступе (с 22.02.2017) была только схватка; одиночная кампания добавлена к релизу — [PC Gamer: Northgard leaves EA with campaign](https://www.pcgamer.com/au/viking-rts-northgard-stomps-out-of-early-access-with-new-campaign-mode); [TechRaptor](https://techraptor.net/gaming/previews/northgard-preview-viking-smoothie)

### Выводы для проекта
- Минимальная лестница обучения для маленькой команды: (1) 10-минутная «Миссия ноль» на Каганат: собрать еду и дерево → дом → казарма → 5 воинов → отбить волну → перейти во 2-ю эпоху; (2) 3–4 испытания с медалями по времени или потерям (например, «2-я эпоха до 9:00 — золото, до 11:00 — серебро»; «отбить раш, потеряв меньше N крестьян»); (3) лёгкий ИИ без раннего раша. Испытания дёшевы в разработке: это сценарии на существующих системах.
- Подсказки в интерфейсе: предупреждения о простое крестьян, о нехватке домов, о том, что TC ничего не производит. Это частый «тихий учитель» в AoE, но здесь это мой вывод без источника.

### Пробелы
- Подробности о туториалах и кампании SC2 (Wings of Liberty, тренировочный режим) и об онбординге Against the Storm найти не успел — источники не проверены.

## 6. Ошибки и удачи инди- и средних RTS (постмортемы и разборы)

### Вывод
Повторяющиеся причины неудач — переобещание и «недоваренный» ранний доступ (Stormgate), ставка на PvP и киберспорт при массовом спросе на одиночную игру и кооператив, отказ от ожиданий жанра (MOBA-элементы в DoW3), малый стартовый контент (две фракции у Tempest Rising) и производительность. Успехи (They Are Billions, Northgard) брали свежий хук (выживание, сезоны и погода), выходили в ранний доступ с крепким skirmish/survival-режимом и добавляли большую кампанию к релизу.

### Найденные факты с источниками
**Stormgate (Frost Giant)**
- CEO Тим Мортен признал, что студия «переобещала и недодала». Причины — масштаб, скорость и финансирование, из-за которых ранний доступ вышел «undercooked». Восстановление он назвал «крайне сложным» — [DBLTap](https://www.dbltap.com/news/frost-giant-overhyped-and-underdelivered-with-stormgate-ceo-admits); [PCGamesN](https://www.pcgamesn.com/stormgate/potential-recovery); [FinalBoss](https://finalboss.io/stormgates-ceo-calls-early-access-undercooked-can-frost)
- Около 40 млн долларов финансирования; громкий маркетинг (трейлер 2023 года с Симу Лю) — [NoobFeed](https://www.noobfeed.com/news/stormgates-40m-dream-crumbles); [Esports Insider](https://esportsinsider.com/what-happened-to-stormgate)
- Студия винила индустрию, хотя отзывы указывали на качество игры — [Windows Central](https://www.windowscentral.com/gaming/pc-gaming/stormgate-dev-blames-flop-industry-issues-reviews-suggest-otherwise); [Gamepressure](https://www.gamepressure.com/newsroom/starcrafts-co-creators-are-blaming-players-and-the-modern-market/z485d3)
- В 2026 году Stormgate теряет онлайн-мультиплеер: партнёра по серверам купила ИИ-компания — [Aftermath](https://aftermath.site/stormgate-multiplayer-servers-ai-frost-giant-starcraft-blizzard.md)

**Dawn of War III (Relic, 2017)**
- Критики приняли игру положительно, фанаты — очень неоднозначно. Relic прекратила поддержку из-за слабого приёма и продаж. Спорили, были ли MOBA-элементы (герои, «элиты») попыткой расширить аудиторию — [TV Tropes: YMMV DoW3](https://www.tvtropes.org/pmwiki/pmwiki.php/YMMV/DawnOfWarIII); [PC Games (DE): DoW 3 und der MOBA-Fehler](https://www.pcgames.de/Warhammer-40000-Dawn-of-War-Spiel-41762/Specials/dawn-of-war-neue-chance-retro-1480366/6/)
- Героев критиковали: DoW2 и WC3 сделали их хорошо, DoW3 — нет. Игра «провалилась по вовлечённости, если не по продажам» — [Destructoid](https://www.destructoid.com/review-warhammer-40000-dawn-of-war-iii/); [SegaNerds: In defence of DoW3](https://www.seganerds.com/?p=35609)

**Tempest Rising (2025)**
- Хорошие оценки (PC Gamer 85, Game8 86, Gamereactor 8/10). Сильнее всего — кампания с разнообразными миссиями и побочными целями. Слабые места: мультиплеер «догоняет» кампанию, ИИ в схватке агрессивен даже на Easy, только две фракции на старте, оптимизация и вылеты — [PC Gamer](https://www.pcgamer.com/games/strategy/tempest-rising-review); [Game8](https://game8.co/articles/reviews/tempest-rising-review); [GameWatcher](https://www.gamewatcher.com/tempest-rising/review); [Prima Games](https://primagames.com/reviews/tempest-rising-review)

**They Are Billions (Numantian)**
- Ранний доступ в декабре 2017 без Kickstarter. По GamesBeat продано более 750 тыс. копий; SteamSpy даёт 2–5 млн владельцев (оценки). Из раннего доступа вышла в июне 2019 с кампанией «The New Empire»: 48 миссий, более 60 часов — [GamesBeat: making of They Are Billions](https://gamesbeat.com/the-making-of-early-access-hit-they-are-billions/); [PC Gamer: leaves EA with campaign](https://pcgamer.com/they-are-billions-leaves-early-access-and-gets-a-big-campaign); [SteamSpy](https://www.steamspy.com/dev/Numantian+Games)
- Как игра стала вирусной (жанровый хук «RTS плюс выживание») — [PC Gamer](https://pcgamer.com/how-zombie-plague-rts-they-are-billions-went-viral)

**Northgard (Shiro)**
- Ранний доступ 22.02.2017; на следующий день вершина топ-продаж Steam; позже более 500 тыс. владельцев по SteamSpy. Успех связывают с системой погоды и сезонов (давление, как в survival) и с незанятой нишей RTS. В EA был только skirmish, кампания пришла к релизу — [Game Developer: niche game survival mechanics](https://gamedeveloper.com/business/why-your-niche-game-might-need-survival-mechanics-to-survive-on-steam); [ComicBook: 500,000 sold](https://comicbook.com/gaming/news/northgard-pc-500-000-copies-sold/?nb=1); [Wccftech](https://wccftech.com/northgard-goes-early-access-today/)

**Manor Lords**
- Издатель (Hooded Horse) называет «ренессанс стратегий»: Manor Lords принесла больше половины из 4,5 млн годовых продаж издателя — [GamesRadar](https://gamesradar.com/games/strategy/manor-lords-publisher-leads-a-strategy-game-renaissance-with-the-medieval-city-builder-racking-up-more-than-half-of-its-4-5-million-yearly-sales)

**Одиночная игра и PvP**
- Официальных данных о доле AoE4-игроков, играющих только кампанию или против ИИ, Microsoft не публикует. Трекеры вроде Keiras учитывают только quickmatch. На форумах считают, что игроки «только против ИИ» — большинство, но это мнение — [форум AoE](https://forums.ageofempires.com/t/before-people-start-crying-about-death-of-aoe4/205323); [Keiras AoE4 report](https://keiras.github.io/aoe4-report.html)
- Форум AoE4: «вот что бывает, когда выпускаешь игру без функций прошлых частей» — [форум AoE](https://forums.ageofempires.com/t/this-is-what-happens-when-you-release-a-game-missing-features-from-previous-titles/194056)

### Выводы для проекта
- Для маленькой RTS приоритет: хороший skirmish против ИИ с понятной лестницей сложности плюс короткая кампания или испытания. Конкурентный PvP с ранговой системой — в последнюю очередь. Так прошли They Are Billions и Northgard; от обратного проиграли Stormgate и мультиплеер Tempest Rising.
- Не обещать больше, чем есть в билде. Две полноценные цивилизации лучше трёх сырых, но к релизу стоит иметь третью или яркий режим: на две фракции жаловались у Tempest Rising.
- Не ломать ожидания жанра (урок DoW3): если ориентир — AoE, держать экономику, эпохи и массовые армии, а не героев в духе MOBA.
- Нужен уникальный хук (у них — погода и сезоны, орды зомби). Для Каганата и Альдмарка это может быть асимметрия: кочевая подвижность против оседлых укреплений.

### Пробелы
- Подробных постмортемов Grey Goo (Petroglyph), Iron Harvest (KING Art), 8-Bit Armies, Diplomacy is Not an Option, Kingdom Wars и Spellforce 3 найти не удалось: поиск по Grey Goo вернул мусор, по Iron Harvest — ничего.
- Конкретных постмортемов о производительности на тысячах юнитов найти не успел.

## 7. Поиск пути: flow fields против A*, обход юнитов, как избежать слипания и застревания

### Вывод
Для групп большие RTS используют иерархию: грубый путь по секторам или навмешу плюс локальные flow fields по тайлам (Supreme Commander 2, Planetary Annihilation). Для сотен юнитов выгоднее одно поле на цель, чем A* на каждого юнита. Каноническая глава — Elijah Emerson, «Crowd Pathfinding and Steering Using Flow Field Tiles» (Game AI Pro / 360).

### Найденные факты с источниками
- Supreme Commander 2 и Planetary Annihilation используют flow fields. Схема: высокоуровневый путь по секторам, затем низкоуровневые flow fields; тайлы экономят память. Это анализ сообщества, а не слова разработчиков — [форум Wildfire: SC2 pathfinding](https://wildfiregames.com/forum/topic/16018-supreme-commander-2-pathfinding/); [GameDev.net](https://gamedev.net/forums/topic/563819-whats-starcraft2s-pathfinding-tech/)
- Глава Emerson в Game AI Pro 360 решает задачу перемещения сотен и тысяч агентов по огромным картам — [Taylor & Francis: chapter](https://www.taylorfrancis.com/books/9780429055096/chapters/10.1201/9780429055096-8); [GitHub flow-field (ссылается на главу)](https://github.com/vonwolfehaus/flow-field)
- Учебный сайт howtorts.github.io с постами о базовых flow fields и Continuum Crowds — [howtorts: basic flow fields](https://howtorts.github.io/2014/01/04/basic-flow-fields.html); [howtorts: continuum crowds](https://howtorts.github.io/2014/01/09/continuum-crowds.html)
- На форуме разбирали, что маркетинговые «crowd continuum» в SC2 (StarCraft II) — по сути не то, что заявлено; автор просил поправить, если ошибается — [GameDev.net, стр. 2](https://www.gamedev.net/forums/topic/563819-whats-starcraft2s-pathfinding-tech/?page=2)
- 0 A.D. обсуждала переход на flow fields — [форум Wildfire: flow fields for pathfinding](https://wildfiregames.com/forum/topic/17161-flow-fields-for-pathfinding)
- Девлог инди-RTS: почему поиск пути в RTS — отдельная проблема — [itch.io: Neon Marble Rust devlog](https://veterannewb.itch.io/neon-marble-rust/devlog/692942/pathfinding-in-rts-why-its-a-challenge); исследование групповых движений — [Research into Group Movement](https://aitorsimona.github.io/Research_GroupMovement)
- Photon Quantum (детерминированный движок) предлагает аддон flow fields — пример промышленной реализации для детерминированного сетевого кода — [Photon Quantum: flow fields](https://doc.photonengine.com/quantum/v2/addons/flow-fields/overview)

### Выводы для проекта
- Оставить A* для одиночных юнитов (крестьяне, разведчики). Для групп от ~8 юнитов с одной целью строить одно поле расстояний (Dijkstra/BFS от цели) и flow field на сетке, кэшировать по клетке цели и инвалидировать при постройке или сносе зданий.
- От слипания: (1) формация или раскладка целей — каждому юниту своя клетка вокруг точки клика (спираль), а не одна точка; (2) separation, alignment и arrival с замедлением у цели; (3) «пришёл — стоп»: если сосед с той же целью уже стоит и ты в радиусе R, тоже остановиться (иначе бесконечная толкотня); (4) детект застревания: если за 1–2 с продвинулся меньше чем на 0,2 клетки, перепланировать или временно пропускать сквозь своих; (5) на марше юнитов не толкают, стоящих — можно.
- В Bevy поле — `Vec<u8 направление>` на сетку; несколько полей в кэше LRU. Обновление — асинхронной задачей (AsyncComputeTaskPool).

### Пробелы
- Полный текст главы Emerson недоступен; детали (размер тайла 10×10, порталы) не проверены.
- Точная техника SC2 (StarCraft II: Boids плюс навмеш?) в источниках не подтверждена.
