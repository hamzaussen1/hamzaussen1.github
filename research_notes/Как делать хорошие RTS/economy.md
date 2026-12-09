# Economy design in RTS games (AoE-style villager economy)

> Research note, Dec 2026. **Important caveat on sourcing:** in this session the main reference hosts (ageofempires.fandom.com, aoe4world.com, liquipedia.net, news.blizzard.com, classic.battle.net, gamedeveloper.com, guildorder.com, aoe2-guide.pages.dev) were blocked by the network sandbox, so I could not fetch them. Cited findings below come from search-result extracts. Numbers marked **[UNVERIFIED]** are widely quoted community values that I recall but could not confirm here. Check them in-game or on the wikis before relying on them.

## 1. How do the reference games structure gathering, drop-off and spending?

### Takeaway
Every successful RTS economy is a loop: **worker walks → gathers at a rate → carries a fixed load → walks to drop-off → resource enters the stockpile → stockpile is spent on workers, buildings, units, ages.** Games differ mainly in where they add friction: walking distance (AoE), saturation caps (SC2/WC3), taxes (WC3 upkeep), seasons and consumption (Northgard), or physical haulage (Settlers/Manor Lords/Against the Storm).

### Cited Findings
**Age of Empires II**
- AoE2 villager base gather rates (resources/second): sheep (shepherd) 0.33, hunter 0.41, berries (forager) 0.31, wood (lumberjack) 0.39, farmer 0.32 (footnoted as a special case) — [AoE fandom wiki, via search extract](https://ageofempires.fandom.com/wiki/Villager_(Age_of_Empires)); see also [AoE forum thread on gather rates](https://forums.ageofempires.com/t/villager-resource-gather-rates/33158)
- Farms have an inherent work rate of 0.4 food/s, which differs from the 0.32 villager figure. The farm rate caps how fast food accumulates — [AoE fandom: Farm (AoE II)](https://ageofempires.fandom.com/wiki/Farm_(Age_of_Empires_II)) (search extract)
- Conflict: a forum thread gives woodcutting 0.55, fishing 0.55, farming 0.45. The game version is unclear and these may be modded or other-game values — [AoE forums](https://forums.ageofempires.com/t/villager-resource-gather-rates/33158)
- Villager cost is 50 food. The recommended production rhythm is one villager every ~25 s for the first 8–10 minutes — [aoe2-guide: Resources & Villagers](https://aoe2-guide.pages.dev/en/learn/01-resources) (search extract)
- Carry capacity is **35 for hunted food** and **10 for all other resources** — [aoe2-guide](https://aoe2-guide.pages.dev/en/learn/01-resources) (search extract). The hunt exception is deliberate. Hunt is far from the TC and high-value, so a bigger load compensates for the walk.
- A house gives +5 population room, and a Town Center gives 5 population — [AoE fandom: Town Center (AoE II)](https://ageofempires.fandom.com/wiki/Town_Center_(Age_of_Empires_II)) (search extract)
- The default starting resources include 200 stone — [AoE2DE UGC Guide: Player Resources](https://divy1211.github.io/AoE2DE_UGC_Guide/general/resources/resources/) (search extract)
- Advancing to Feudal requires 500 food. The official guide says "keeping the majority of your Villagers on Food will help you advance faster" — [ageofempires.com Learn to Play](https://ageofempires.com/learn-to-play/expanding-your-empire-aoe2)
- Standard Feudal openings click up at **21–22 population** after Loom (scout rush and men-at-arms builds) — [Joh's AoE2 build order reference](https://johsaoe2debuildorderreference.site44.com/22-pop-men-at-arms-archers.html); [guildorder build orders](https://guildorder.com/games/aoe2/wiki/build-orders-economic-timings)
- One timing guide lists the Feudal click at about 7:00 — [guildorder economic timings](https://guildorder.com/games/aoe2/wiki/build-orders-economic-timings) (search extract)
- Knight rush guidance is to reach 24–26 villagers before advancing, to balance income against a fast Castle Age — [gameslikefinder knight rush](https://gameslikefinder.com/article/age-of-empires-2-knight-rush-build-order/)
- A classic fast Feudal split puts villagers 1–15 on food and 16–22 on wood, the first 6 on sheep, with the TC rally on berries — [A Fast Feudal Rush (oocities)](https://www.oocities.org/swnclan/Feudal_strategy.html)

**Age of Empires IV**
- Community-measured food rates (2021, pre-patch): deep-sea fish ~1.1 f/s, deer ~0.83, sheep 0.75, fishing boats ~0.75, berries ~0.66, farm ~0.625 f/s — [Steam discussion](https://steamcommunity.com/app/1466860/discussions/0/3199240042196097418)
- English Farm Enclosure: each worked farm gives +1 gold every 6 s. Specialized Pick gives +15% gold/stone gather rate — [aoe4world villager explorer](https://aoe4world.com/explorer/units/villager) (search extract)
- AoE4 rates are ~2× AoE2 rates. The design goal was a faster tempo with fewer, more valuable actions.

**StarCraft II**
- Blizzard's guide says saturation is typically reached at about 3 workers per mineral cluster or geyser. It gives the ideal as **22 workers (16 minerals + 6 gas) up to 30 (24 + 6)** — [Blizzard game guide: Resources](https://news.blizzard.com/en-us/article/4488900/game-guide-resources) (search extract)
- 3 workers per geyser is optimal and gives 163 gas/min. Per-worker gas income is higher with 1–2 workers, but 3 is still standard — [Liquipedia: Resources](https://liquipedia.net/starcraft2/Resources) (search extract)
- Community: 2 per patch (16 on 8 patches) is the efficient baseline because the close patches are perfectly paired. A third worker per patch gives diminishing returns — [TL.net optimal saturation](https://tl.net/forum/starcraft-2/113577-sc2-optimal-worker-saturation); [TL.net LotV worker pairing](https://tl.net/forum/starcraft-2/479750-lotv-economy-worker-pairing)
- One analysis argues that 27 workers maximises raw mineral income on one base when measured by marginal return — [TL.net craftonomics](https://tl.net/forum/starcraft-2/192072-craftonomics-optimal-saturation)

**Warcraft III**
- Upkeep is a tax that is "automatically deducted from all Gold you gather." It rises with army food. At 81–100 food you keep 40% of income — [Blizzard classic: Upkeep](https://classic.battle.net/war3/basics/upkeep.shtml) (search extract)
- Example: under high upkeep a peasant pulls 10 gold but delivers only 4 — [Blizzard WC3 forums](https://us.forums.blizzard.com/en/warcraft3/t/will-unit-upkeep-still-be-a-thing/1024)
- Night Elves and Undead need only 5 workers per gold mine, and more are wasted. Human and Orc players may need more if the hall is far from the mine — [Hive Workshop: economy basics](https://www.hiveworkshop.com/threads/basic-knowledge-of-warcraft-iii-the-economy.33364)
- WC3 needs far fewer workers than StarCraft, to fit its smaller hero-focused scale — [corerunner WC3 review](https://corerunner.substack.com/p/warcraft-iii-review)

**Northgard**
- Each villager produces about +4 food and each unit consumes −1 food. A lumberjack makes about +4 wood per 10 s. Wood is also burned as firewood, and that draw rises in winter — [bloxodes Northgard resources](https://bloxodes.com/wiki/northgard/resources) (treat as unreliable; dates inconsistent)
- Kröwns pay building upkeep, construction and upgrades. The Town Hall gives a small trickle and the Trading Post raises it — [GameSkinny Northgard guide](https://www.gameskinny.com/tips/northgard-guide-tips-and-tricks-for-getting-started-with-your-first-settlement/)
- Winter cuts food production and raises wood use, and warriors fight worse. Players stockpile before it arrives — [HyperX blog](https://blog.hyperx.com/article/2726/northgard---how-to-build-your-first-settlement); [PC Gamer review](https://www.pcgamer.com/uk/northgard-review/)
- There are no unit queues. You assign villagers to jobs in buildings, so the economy is about balance rather than unit production — [Gamepressure hands-on](https://www.gamepressure.com/e.asp?ID=1378)

**Manor Lords (logistics)**
- Granary and Storehouse worker slots were unified to 3 families at level 1 and 6 at level 2 (patch 0.7.972) — [Hooded Horse wiki 0.7.972](https://wiki.hoodedhorse.com/Manor_Lords/0.7.972_-_Update_1)
- The market panel shows "granary supply capacity" and "storehouse supply capacity" bars. As they fill, you need more storage worker families. This makes hauler throughput a visible meter — [Hooded Horse wiki 0.7.972](https://wiki.hoodedhorse.com/Manor_Lords/0.7.972_-_Update_1)
- Oxen were changed to prioritise plowing over hauling back to storage, to cut back-and-forth walking. The hitching post was made free again "to reduce chances of players getting stuck with no ox" — [Dexerto 0.7.960 notes](https://dexerto.com/gaming/manor-lords-0-7-960-patch-notes-kings-tax-oxen-optimization-and-more-2716065)
- Storage workers supply their market stalls only from their own storehouse or granary, a change made after tester feedback. This gives a simple, predictable rule — [Hooded Horse wiki 0.8.024](https://wiki.hoodedhorse.com/Manor_Lords/0.8.024_-_Update_4); [PCGamesN Dec 2025](https://www.pcgamesn.com/manor-lords/update-december-2025)

**Against the Storm (logistics)**
- Haulers are unlocked by meta-progression (level 13 for the main warehouse, 17 for small warehouses). Hauling Carts are automated carts that move goods between warehouses and workplaces with 100% uptime and use no worker slots — [Hooded Horse wiki: Hauling Cart](https://wiki.hoodedhorse.com/Against_the_Storm/Special:WhatLinksHere/Hauling_Cart); [Warehouse](https://hoodedhorse.com/wiki/Against_the_Storm/Warehouse)
- Players report that distance appears to use straight-line distance, and that haulers prefer nearby tasks. The common advice is to "build warehouses everywhere" because walking is expensive — [Steam discussion](https://steamcommunity.com/app/1336490/discussions/0/4039231510647801597); [Steam discussion 2](https://steamcommunity.com/app/1336490/discussions/0/3728449142712849899)

### Inferences
- **Widely quoted AoE2 values [UNVERIFIED this session]:**
  - Villager: 50 food, 25 s train.
  - Standard start: 3 villagers + scout, 200 of each resource.
  - Population: house 25 wood, +5 pop; cap 200.
  - Age costs and research times: Feudal 500F, 130 s; Castle 800F + 200G, 160 s; Imperial 1000F + 800G, 190 s.
  - Loom: 50G.
  - Economy techs: Wheelbarrow +10% speed and +25% carry; Hand Cart adds more. Double-Bit Axe +20% wood. Horse Collar +75 food per farm.
  - Resource nodes: farm 60 wood for 175 food in DE; sheep 100F; deer 140F; boar 340F; berry bush 125F × 6; gold pile 800; stone pile 350.
  - Drop-off camps: 100 wood each.
  - Pro Feudal click: ~8:30–9:45 game time at 21–22 pop. The ~7:00 figure is a very fast/unusual timing.
- **Widely quoted AoE4 values [UNVERIFIED]:**
  - Villager: 50F, 20 s train.
  - Start: 6 villagers + scout, roughly 200F/150W/100G.
  - Ages: Feudal 400F + 200G (via landmark build); Castle 1200F + 600G; Imperial 2400F + 1200G.
  - Population: house 50 wood, +10 pop; cap 200.
  - Typical Feudal around 4:00–5:30.
- **Widely quoted SC2 values [UNVERIFIED]:**
  - Worker: 50 minerals, 12 s.
  - Start: 12 workers and 50 minerals.
  - Trips: 5 minerals per trip (7 on rich patches), 4 gas per trip.
  - Base (LotV): 8 patches (4×1800 + 4×900), 2 geysers × 2250.
  - Supply cap 200.
- **Widely quoted WC3 values [UNVERIFIED]:**
  - Gold: 10 gold per trip; mine holds 12,500.
  - Upkeep: none at 0–50 food, 70% income at 51–80, 40% at 81–100.
  - Food cap: 100.
- Design pattern across the AoE series: about **half the early economy is food** (villagers and age-ups cost food), wood is the second key resource (drop sites, houses, farms), and gold/stone come in later. Each new food source is slower but lasts longer (sheep → hunt → berries → farms), which creates a natural transition clock.

### Gaps
- Exact AoE2 DE gold and stone rates, current AoE4 per-resource rates, and the SC2 trip and patch values could not be fetched because the wikis were blocked.

## 2. How do good games create meaningful economic decisions?

### Takeaway
Decisions come from **opportunity cost under time pressure**. Every food spent on a villager is not spent on soldiers. Every second a villager walks is lost income. The age-up is a big, deliberate sink that halts villager production or diverts resources. Saturation caps force expansion. Taxes (upkeep) and seasons (winter) punish over-building.

### Cited Findings
- AoE2 boom vs rush: at age-up the player chooses between a pop number (21–22 for a Feudal rush, 24–26 for a knight rush / fast Castle), trading early pressure against later economy — [Joh's build reference](https://johsaoe2debuildorderreference.site44.com/22-pop-men-at-arms-archers.html); [knight rush guide](https://gameslikefinder.com/article/age-of-empires-2-knight-rush-build-order/)
- Loom is a deliberate pause in villager production for safety: "cut down villager production at 21 pop to research loom instead" — [guildorder build orders](https://guildorder.com/games/aoe2/wiki/build-orders-economic-timings) (search extract)
- SC2's 16/24 mineral saturation means that past ~2 workers per patch the marginal worker is worth less. Players are pushed to take a new base rather than over-build workers, so expansion becomes the core risky decision — [TL.net saturation thread](https://tl.net/forum/starcraft-2/113577-sc2-optimal-worker-saturation); [Blizzard guide](https://news.blizzard.com/en-us/article/4488900/game-guide-resources)
- WC3 upkeep makes a big army tax your income (down to 40% at 81–100 food). This pushes players toward small armies and hero play and lets the trailing player catch up — [Blizzard classic: Upkeep](https://classic.battle.net/war3/basics/upkeep.shtml); [WC3 forum](https://us.forums.blizzard.com/en/warcraft3/t/will-unit-upkeep-still-be-a-thing/1024)
- Northgard's winter turns stockpiling vs expanding into a seasonal decision: food drops, wood use rises, and the army fights worse — [HyperX blog](https://blog.hyperx.com/article/2726/northgard---how-to-build-your-first-settlement)
- In Northgard, food upkeep per unit (−1) against villager output (+4) makes each new person a net-positive but finite investment — [bloxodes](https://bloxodes.com/wiki/northgard/resources)
- In AoE, hunt carry (35 vs 10) rewards scouting and risky luring. A high-rate, far-away source gives an incentive to leave the TC — [aoe2-guide](https://aoe2-guide.pages.dev/en/learn/01-resources)

### Inferences
- Levers that create decisions, with suggested targets for a small AoE-like game:
  1. **Walking distance as tax.** A lumber camp costs ~100 wood but cuts walking. It should pay for itself in ~1–2 minutes at 4–6 villagers. Players then choose where to put camps and when to move them.
  2. **Food source ladder.** Order food sources from fast but short to slow but infinite. Sheep ~0.33/s near the TC, then hunt ~0.41/s far away with big carry, then berries 0.31/s requiring a mill, then farms ~0.32/s at an up-front wood cost. Each switch is a decision with a visible timer (the source runs out).
  3. **Age-up as a pause.** Make the age cost about 10 villagers' worth (AoE2: 500F = 10 × 50F) and take ~2 minutes, during which the TC cannot train villagers. This forces a boom-or-advance choice.
  4. **Saturation per node** (SC2 2–3 per patch; WC3 5 per mine) gives "efficient count" targets and a reason to expand. In an AoE-like game, the equivalent is a camp crowding penalty or a limited number of slots per resource node.
  5. **Upkeep/consumption** (WC3 tax, Northgard food upkeep and winter) keeps late economies from snowballing.
- For two asymmetric civilisations:
  - **Sedentary kingdom:** classic AoE ladder. Farms and warehouses are strong, slow start, high ceiling.
  - **Steppe nomads:** herd-based food (sheep/horses as mobile food that reproduces, but needs pasture), mobile drop-off (yurt/cart camps that can be packed and moved), weaker farms. This mirrors AoE4's Mongols (packable buildings, no stone) [UNVERIFIED detail] and gives the nomads a "move toward resources" decision instead of "build a camp."

### Gaps
- I found no primary developer postmortem explaining how Ensemble or Relic arrived at the specific numbers (e.g. why carry = 10 or why villager train = 25 s).

## 3. How are logistics/carrier systems made readable and fun?

### Takeaway
Logistics stops being tedious when (a) throughput is a **visible meter** rather than inferred from walking ants, (b) rules are **local and predictable** (a worker serves its own building), (c) the player controls **placement** rather than individual trips, and (d) the game **prevents soft-locks** (always one free hauler, ox or cart).

### Cited Findings
- Manor Lords shows "supply capacity" bars per storage type, and tells you to add storage families as they fill. The hidden hauling bottleneck becomes a UI meter — [Hooded Horse wiki 0.7.972](https://wiki.hoodedhorse.com/Manor_Lords/0.7.972_-_Update_1)
- Manor Lords made storage workers supply only their own stalls, after tester feedback. Locality makes behaviour predictable — [PCGamesN](https://www.pcgamesn.com/manor-lords/update-december-2025)
- Manor Lords made oxen prioritise their main job (plowing) over hauling, to stop wasteful back-and-forth. The hitching post was made free so players cannot be locked out of hauling — [Dexerto](https://dexerto.com/gaming/manor-lords-0-7-960-patch-notes-kings-tax-oxen-optimization-and-more-2716065)
- Manor Lords unified granary and storehouse slots (3/6 families) to simplify mental math — [Hooded Horse wiki](https://wiki.hoodedhorse.com/Manor_Lords/0.7.972_-_Update_1)
- Against the Storm: haulers and automated hauling carts move goods between warehouses and workplaces. The carts never take a worker slot. Players fix distance problems by placing more small warehouses near production — [Hooded Horse wiki](https://hoodedhorse.com/wiki/Against_the_Storm/Warehouse); [Steam discussion](https://steamcommunity.com/app/1336490/discussions/0/4039231510647801597)
- Against the Storm haulers prefer nearby tasks, which is a simple, readable heuristic — [Steam discussion](https://steamcommunity.com/app/1336490/discussions/0/3728449142712849899)

### Inferences
- **The Settlers model [UNVERIFIED, from general knowledge; not found in search]:**
  - The road network is divided into segments between flags, with one carrier per segment.
  - Goods queue at flags, so congestion is visible as piles of goods at flags.
  - Players fix bottlenecks with extra roads, shorter segments, or donkeys.
  - Readability comes from goods being physically visible on the road.
- **Stronghold [UNVERIFIED]:** workers carry each produced item personally to the stockpile or granary, so stockpile placement next to industry is the core optimisation. Stockpile contents are rendered as visible stacks.
- Techniques for a small Bevy RTS with carriers (camps → warehouses → construction sites):
  1. **Render every stock physically:** piles at camps and goods on the carrier's back, with pile size proportional to amount. The project already does this.
  2. **One meter per bottleneck:** a camp tooltip showing "stored X / cap Y, carriers assigned N, inflow/outflow per minute." Warn when the camp is full, because gatherers then go idle.
  3. **Local rules:** a carrier belongs to a warehouse/TC and serves camps within radius R. Nearest-request-first with a fixed priority (construction > warehouse) is easy to predict.
  4. **Soft-lock guards:** the TC always has ≥1 free carrier. Villagers can self-deliver if no carrier comes within N seconds.
  5. **Hybrid for an AoE feel:** villagers drop at the nearest camp (AoE-style, 10 carry), and carriers only move goods camp → warehouse/site. This keeps the familiar RTS micro and adds a strategic logistics layer.
  6. **Construction-site needs:** the site shows "needs: 40/100 wood" with an icon on the site itself, and builders wait visibly. This makes logistic failures obvious.
  7. **Avoid per-item AI churn:** carriers take batches (e.g. 10–20 units) so trip count stays low and the game is readable and cheap on CPU.

### Gaps
- No primary Settlers (Blue Byte) or Stronghold (Firefly) design sources were found. Settlers carrier rules come from general knowledge only.

## 4. What economy mistakes do indie RTS make, and how are they fixed?

### Takeaway
The typical failures are a **passive economy** (set and forget, no decisions), **too many resources** (cognitive load without trade-offs), **invisible bottlenecks** (stockpiles or haul throughput you cannot see), **missing idle signals**, and **snowballing** (no saturation, upkeep or consumption). The reference games fix these with a small number of resources (2–4), saturation and distance taxes, explicit idle and capacity UI, and sinks such as age-ups and upkeep.

### Cited Findings
- AoE players have asked for an in-game display of gather rate per second, which shows that hidden income rates frustrate players — [AoE forums: show gather rate per second](https://forums.ageofempires.com/t/show-the-resource-gather-rate-per-second/120838)
- Manor Lords' patch history is largely about making logistics predictable and visible (supply capacity bars, local supply rules, ox priorities, a free hitching post to avoid soft-locks). The early versions had exactly these indie problems — [Hooded Horse wiki](https://wiki.hoodedhorse.com/Manor_Lords/0.7.972_-_Update_1); [Dexerto](https://dexerto.com/gaming/manor-lords-0-7-960-patch-notes-kings-tax-oxen-optimization-and-more-2716065)
- In Against the Storm, players learn to spam small warehouses because walking is expensive. This shows that distance is a strong lever, but it can turn into a single dominant strategy — [Steam discussion](https://steamcommunity.com/app/1336490/discussions/0/4039231510647801597)
- The WC3 resource system deliberately uses far fewer workers than SC to fit its scale, so worker count should scale to the game's intended army size and micro focus — [corerunner](https://corerunner.substack.com/p/warcraft-iii-review)
- A Game Developer article ("How do we improve resource harvesting in RTS games?") discusses harvesting tedium. I could not fetch it — [Game Developer](https://gamedeveloper.com/design/how-do-we-improve-resource-harvesting-in-real-time-strategy-games-)

### Inferences
Mistake → fix checklist for the target game:
- **No idle signal** → an idle-villager button with a count, a hotkey (AoE uses `.`), an audio cue, and an "idle TC" indicator. This is the AoE standard.
- **Passive economy** → finite resource nodes, a food ladder with timers, distance penalties and age costs that pause production. Something should need attention every 20–40 s in the early game, e.g. the next villager every 25 s.
- **Too many resources** → keep 4 (food, wood, gold, stone), or 3 with stone merged. Add intermediate goods only if they are visible and serve one clear decision.
- **Unreadable stocks** → top-bar totals plus income per minute per resource, villagers-per-resource counts (as AoE2 DE shows), and camp/warehouse capacity bars.
- **Snowballing** → saturation caps per node or camp, upkeep or food consumption (Northgard-style for the nomads), and finite gold/stone.
- **Logistic soft-locks** → free starting carriers, villager fallback self-delivery, and guaranteed drop-off at the TC.
- **Pacing targets (adapted from AoE2/AoE4)** [derived, not sourced]:
  - First age-up around 7–10 min (AoE2-like) or 4–6 min (AoE4-like faster tempo).
  - Age cost ≈ 8–10 villagers' worth of food.
  - Villager train 20–25 s.
  - Carry 10 per trip, with a higher cap (~25–35) for hunting.
  - Drop-off camps at ~100 wood, paying back within ~2 minutes.
  - Pop cap 200 with houses at +5 or +10.

### Gaps
- I found no sourced, specific indie RTS postmortem listing economy mistakes; the checklist is synthesised. Stormgate/Frost Giant and Northgard developer blogs on economy could not be fetched.
