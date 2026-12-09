# Unit Design, Counter Systems and Balance in RTS Games

Research note on network access: WebFetch could not reach ageofempires.fandom.com or liquipedia.net from this session (DNS blocked by the session's network policy). All findings below come from WebSearch result summaries, which quote those and other pages indirectly. Numbers were cross-checked across result sets where possible. Where sources disagree (patch drift is common), the note says so. Figures that came only from my own background knowledge and could not be verified are marked **[unverified]** and kept to Inferences/Gaps.

---

## 1. How do AoE II, AoE IV, SC2, WC3, CoH and Iron Harvest structure their counter systems?

### Takeaway
Every successful RTS layers a simple, readable "triangle" (spear > cav > archer > infantry/spear) on top of a **damage-type × armor-class** model. AoE uses flat armor subtraction plus class-specific bonus damage. SC2 uses a few unit tags (Light/Armored/Biological) and bonus damage on a minority of units ("light rock-paper-scissors", soft counters that micro can change). WC3 uses a percentage matrix of attack type × armor type. CoH and Iron Harvest use a penetration-chance model for vehicles plus cover and suppression for infantry, so position matters as much as unit type.

### Cited Findings
**AoE II (bonus damage + armor classes)**
- The Spearman (35 food, 25 wood) has 3 melee attack, 0 melee armor and **+15 vs cavalry**. The upgrade line scales the bonus: Pikeman +22, Halberdier 6 base + 32 vs cavalry. — [AoE Fandom: Armor class Spearman / comparison tables via search](https://ageofempires.fandom.com/wiki/Armor_class:_Spearman); [AoE forums](https://forums.ageofempires.com/t/who-exactly-asked-the-developers-to-increase-archer-damage-against-spearmen/290748)
- The Knight is strong against Archer, Skirmisher and Steppe Lancer and is countered by Spearman, Camel Rider and Monk. — [ageofnotes Knight counters](https://ageofnotes.com/units-counters/knight-counters-38)
- The Mangonel has bonus damage of **+35 vs all buildings and +12 vs siege units**, with 0 melee / 6 pierce armor. It is the anti-blob tool against massed archers. — [towncenter Mangonel](https://towncenter.vercel.app/units/280-mangonel); [aoe2db Mangonel](https://aoe2db.com/units/mangonel)

**AoE IV (unit-type tags + bonus vs tag + flat armor)**
- The AoE4 Spearman (60 food, 20 wood) has a base attack of 7 with **+17 vs cavalry**. The Fandom unit-type page gives the cavalry bonus by age as +17/+20/+23/+28. — [aoe4units Spearman](https://aoe4units.com/units/en/spearman); [AoE Fandom Unit type (AoE IV)](https://ageofempires.fandom.com/wiki/Unit_type_(Age_of_Empires_IV)); [aoe4world explorer](https://aoe4world.com/explorer/units)
- The AoE4 Archer is light ranged infantry with an attack bonus vs **light melee infantry** (spearmen, militia, Landsknecht, etc.). So in AoE4, archers counter spearmen and are not merely countered by skirmishers. — [AoE Fandom Ranged infantry unit (AoE IV)](https://ageofempires.fandom.com/wiki/Ranged_infantry_unit_(Age_of_Empires_IV))
- Castle Age Man-at-Arms: 155 HP, 4 melee / 4 ranged armor, **+11 vs ranged units**. It kills an Archer or Crossbowman in 4 strikes. The Horseman's **3 ranged armor** means an Archer needs **39 shots** to kill one. Bonus damage is added **before** armor, so armor also reduces the bonus. Example: Spearman 9 + 23 bonus = 32, minus the Knight's 4 melee armor = 28, so **9 thrusts kill a 230-HP Knight**. — [aoescout: AoE4 Castle Age Matchups: Armor and Time to Kill](https://aoescout.com/blog/age-of-empires-4/aoe4-castle-age-unit-matchups)
- AoE4 Horseman (Veteran): 155 HP, 11 melee attack, **+11 vs ranged and siege**. — [AoE4 search summary of aoe4world / Fandom](https://aoe4world.com/explorer/units)

**StarCraft II (light RPS, attribute tags)**
- Browder (2010) described SC2 as "a light version of rock-paper-scissors" in which some relationships, especially between early units, "can be changed fundamentally with micro". Units were made distinct so that "when you see an enemy unit, you know immediately what you have to do to stop it." — [Game Informer interview with Dustin Browder, 2010](https://gameinformer.com/b/features/archive/2010/04/08/an-extensive-interview-with-starcraft-ii-design-director.aspx)
- GDC 2011 example of layered counters: the Baneling beats the Marine, Stim Marines beat Banelings, and upgraded Banelings beat Stim Marines. — [Game Developer: GDC 2011 Developing StarCraft II like inventing "Basketball 2"](https://www.gamedeveloper.com/game-platforms/gdc-2011-developing-i-starcraft-ii-i-like-inventing-basketball-2-)
- Only a minority of core units carry bonus damage. The Marauder has +10 vs Armored and the Stalker +5 vs Armored (LotV). Marine, Zealot and Zergling have none. Tags: Zealot/Zergling/Marine are Light; Marauder is Armored and Biological. — [Liquipedia Unit Statistics (LotV), via search](https://liquipedia.net/starcraft2/Unit_Statistics_(Legacy_of_the_Void))

**Warcraft III (attack type × armor type percentage matrix)**
- Piercing does **75% vs Medium** and **35% vs Fortified**. Sources conflict on Light/Heavy: the Hive TFT chart gives Piercing 200% vs Light and 100% vs Heavy, while a Reforged guide describes it differently. This reflects patch changes. — [classic.battle.net armor and weapon types](https://classic.battle.net/war3/basics/armorandweapontypes.shtml); [Warcraft wiki](https://warcraft.wiki.gg/wiki/Warcraft_III_armor_and_attack_types); [Hive Workshop](https://www.hiveworkshop.com/threads/advanced-knowledge-of-warcraft-iii-armor-attack-types.59070)

**Company of Heroes / Iron Harvest (penetration + cover + suppression)**
- CoH2 community-derived rule: **chance to penetrate = weapon penetration / target armor**, capped at 100%. Example: AT gun 240 pen vs 300 armor gives 80%. Penetration varies with range (short/medium/long), and chances of 3% or less reportedly round to 0. These are community findings, not official docs. — [coh2.org armor thread](https://www.coh2.org/topic/4696/title/post/47933); [coh2.org penetration system](https://www.coh2.org/topic/68795/title/post/661478)
- CoH2 cover: firing at infantry in **light cover gives a 50% accuracy penalty, heavy cover 75%** (patch changelog). — [CoH2 Steam changelog](https://steamcommunity.com/sharedfiles/filedetails/changelog/341279469?p=18)
- Iron Harvest uses per-armor-class damage multipliers (light/heavy/structure). In Changelog #20 KING Art cut mortar damage vs light armor from 100 to 50, made suppression "more intuitive" by nerfing non-primary suppressors, and raised HMG suppression. Players criticised that "we can use everything against everything", i.e. counters were too soft. Critics also said the two factions' anti-armor mechs worked identically. — [KING Art Iron Harvest Change Log #20](https://kingart-games.com/article/110-iron-harvest-change-log-20); [Steam discussion](https://steamcommunity.com/app/826630/discussions/0/2943620809079940889/); [Cultured Vultures review](https://culturedvultures.com/iron-harvest-review/)

### Inferences
- **For the Aldmark/Kaganate game:** a two-layer model is enough. (1) A small set of tags: `Infantry`, `Ranged`, `Cavalry`, `Siege`, `Building`, plus maybe `Light`/`Heavy`. (2) Bonus damage keyed to a tag, plus flat melee/pierce armor (AoE style, bonus applied before armor, minimum damage 1). This is far more transparent to players than a WC3-style % matrix. It is also easy to put in a data table (RON/TOML) and read from a Bevy `Component`.
- Recommended triangle: Spearman > Cavalry (incl. horse archers in melee range) > Archers > Spearmen/light infantry. Mangonel > massed archers/horse archers in a blob. Cavalry/melee > Mangonel/Ram. Ram > buildings, but helpless vs melee.
- Iron Harvest's criticism ("everything kills everything", identical mirrored units) is the clearest cautionary data point. Make counters ~1.5–3x cost-efficiency differences, not 1.1x.

### Gaps
- No primary source for the AoE4 in-game "counter" tooltips/tables (the UI shows "strong vs / weak vs" icons). Fandom was unreachable.
- WC3's full matrix (Normal/Pierce/Siege/Magic/Chaos/Hero vs Light/Medium/Heavy/Fortified/Hero/Unarmored) could not be confirmed per patch.
- No official Relic document on the CoH penetration formula.

---

## 2. Representative stats (AoE II feudal units, AoE IV equivalents, SC2 core)

### Takeaway
AoE2 feudal units are cheap (~60–80 res), have low HP (30–45), deal low raw damage (3–6) and get large class bonuses (+15 vs cav). AoE4 units have about 2x the HP (70–230), with bonus damage scaling by age. SC2 core units have 35–125 HP, 18–27 s build times and DPS of roughly 8–12.

### Cited Findings
**AoE II DE (Dark/Feudal Age base stats)**

| Unit | Cost | HP | Attack | Armor (m/p) | Range | Train time | Notes | Source |
|---|---|---|---|---|---|---|---|---|
| Spearman | 35F 25W | (45 [unverified]) | 3 | 0/0 | melee | — | +15 vs cavalry | [Fandom via search](https://ageofempires.fandom.com/wiki/Armor_class:_Spearman) |
| Archer | 25W 45G | 30 | 4 | 0/0 | 4 | 35 s | speed 0.96 | [aoe2db](https://aoe2db.com/units); [towncenter](https://towncenter.vercel.app/units/4-archer) |
| Skirmisher | 25F 35W | 30 | 2 | 0/3 | 4 | 26 s | bonus vs archers (and spears) | [towncenter](https://towncenter.vercel.app/units/7-skirmisher); [aoecoach](https://aoecoach.com/en/resources/units/skirmisher) |
| Scout Cavalry | 80F | 45 | 3 | 0/2 | melee | — | speed 1.55, fastest Feudal unit | [aoe2db](https://aoe2db.com/units) |
| Man-at-Arms | (60F 20G [unverified]) | 45 | 6 | 0/1 | melee | — | speed 0.9 | [aoedb](https://aoedb.net/aoe2/units/) |
| Knight | (60F 75G [unverified]) | 100 | 10 | 2/(2) | melee | — | beats archers/skirms, loses to spears/camels/monks | [ageofnotes](https://ageofnotes.com/units-counters/knight-counters-38) |
| Longbowman (Britons UU) | 35W 40G | 35 | 6 | — | long | — | HP 35 Castle / 40 Imperial (DE) | [aoecoach](https://aoecoach.com/en/resources/units/longbowman) |
| Mangonel | 160W 135G | 50 | 40 | 0/6 | 7 | 46 s | +35 vs buildings, +12 vs siege, area damage | [towncenter](https://towncenter.vercel.app/units/280-mangonel); [aoe2db](https://aoe2db.com/units/mangonel) |
| Cavalry Archer | 40W 60G (older: 65G) | — | — | — | — | 34 s | | [Fandom via search](https://ageofempires.fandom.com/wiki/Cavalry_Archer_(Age_of_Empires_II)) |

- The Scout Cavalry's Feudal upgrade was reported as +2 attack, +2 LOS and +0.35 speed. A later patch changed it to a %-based attack bonus, so sources conflict. — [AoE2 search summary](https://ageofempires.fandom.com/wiki/Scout_Cavalry_(Age_of_Empires_II))

**AoE IV**

| Unit | Cost | HP | Attack | Armor | Notes | Source |
|---|---|---|---|---|---|---|
| Spearman | 60F 20W | 80 base (aoe4world 80–106; Fandom 90/110/135/160 by tier) | 7, +17 vs cav (scales +20/+23/+28) | — | atk interval 1.875 s, speed 1.25 tiles/s | [aoe4units](https://aoe4units.com/units/en/spearman); [aoe4world](https://aoe4world.com/explorer/units); [Fandom](https://ageofempires.fandom.com/wiki/Spearman_(Age_of_Empires_IV)) |
| Archer | 30F 50W | 70 | 5 ranged | — | interval 1.625 s; bonus vs light melee infantry | [Fandom ranged infantry](https://ageofempires.fandom.com/wiki/Ranged_infantry_unit_(Age_of_Empires_IV)) |
| Longbowman (English) | 40F 50W | 70 | 6 | — | range 7, outranges generic archers | [Fandom Longbowman AoE IV](https://ageofempires.fandom.com/wiki/Longbowman_(Age_of_Empires_IV)) |
| Horseman | 100F 20W (one source) | 125 (Veteran 155) | 9 (Veteran 11), +11 vs ranged & siege | 0/0 per one DB, but 3 ranged armor per aoescout | sources conflict by patch | [aoedb](https://aoedb.net/aoe4/units/); [aoescout](https://aoescout.com/blog/age-of-empires-4/aoe4-castle-age-unit-matchups) |
| Knight | 140F 100G | 190 (one DB), 230 Castle (aoescout) | 24 | 3/3 or 4/4 | | [aoedb](https://aoedb.net/aoe4/units/); [aoescout](https://aoescout.com/blog/age-of-empires-4/aoe4-castle-age-unit-matchups) |
| Man-at-Arms (Castle) | — | 155 | +11 vs ranged | 4/4 | 4 hits kill an archer | [aoescout](https://aoescout.com/blog/age-of-empires-4/aoe4-castle-age-unit-matchups) |
| Mangudai (Mongol) | — | fragile | 5 per shot | — | fires ~3x faster than a horse archer | [note.com unit tips](https://note.com/hunksandesu/n/nf37ae035091c?hl=en) |

**StarCraft II (LotV)**

| Unit | Cost | Build time | HP | Damage | Cooldown | Bonus | Source |
|---|---|---|---|---|---|---|---|
| Marine | 50 | 18 | 45 (55 w/ Combat Shield) | 6 | 0.61 | — | [Liquipedia LotV table via search](https://liquipedia.net/starcraft2/Unit_Statistics_(Legacy_of_the_Void)) |
| Zergling | 25 (half a pair) | 17 | 35 | 5 | 0.497 | — | same |
| Marauder | 100/25 | 21 | 125 | 10 | 1.07 | +10 vs Armored | same |
| Stalker | 125/50 | 27 | 80 HP + 80 shields | 13 | 1.34 | +5 vs Armored | same |
| Zealot (WoL/HotS) | 100 | 38 | 100 + 50 shields | 8 x2 | 1.2 | — | [Liquipedia Zealot WoL/HotS](https://liquipedia.net/starcraft2/Zealot_(Wings_of_Liberty_and_Heart_of_the_Swarm)) |

### Inferences
- Derived DPS: Marine 6/0.61 ≈ 9.8. Marauder vs armored 20/1.07 ≈ 18.7, vs non-armored ≈ 9.3. Stalker vs armored 18/1.34 ≈ 13.4. The bonus roughly doubles DPS vs the favoured class. This ~2x figure is a good reference strength for a "hard-ish" counter.
- AoE2 spearman vs knight: 3+15 = 18 raw, minus 2 armor = 16 per hit vs 100 HP, so ~7 hits. The knight takes ~3–4 hits (10 − 0 armor vs 45 HP [unverified HP]). Yet spearmen cost ~60 res vs the knight's ~135, so per resource the spear wins clearly.
- AoE4 HP ×2 vs AoE2 gives longer fights and more time to micro/retreat. For a small Bevy game that wants readable fights, **AoE4-scale HP (70–230)** with attack intervals of 1.5–2 s is a good baseline.
- Suggested starting stats for the target game (to be tuned): Spearman 60F 20W, 80 HP, 6 atk, +16 vs cavalry, 0/0 armor. Archer 30F 50W, 70 HP, 5 ranged, range 5, +bonus vs light infantry. Aldmark Longbowman: range +1–2 over the archer, slightly more cost. Knight ~240 res, 220 HP, 20 atk, 4/4 armor. Kaganate Horse Archer ~ AoE4 Mangudai-like (fast, fragile, low per-shot damage, high rate). Horseman-style light cav: +bonus vs ranged & siege, ranged armor 2–3.

### Gaps
- AoE2 Spearman HP (believed 45), Man-at-Arms cost (60F 20G), Knight cost (60F 75G) and pierce armor (2), Skirmisher bonus values (+3 vs archers, +3 vs spearmen DE) and the AoE2 damage formula (max(1, Σ(attack−armor per class)), with pierce/melee as classes) are **[unverified]** this session. They are from background knowledge only; Fandom/aoe2techtree were unreachable.
- AoE4 horse archer / Keshik / Mongol cavalry stats and building times were not found.

---

## 3. Asymmetric civilizations: different but fair

### Takeaway
The best practice is to anchor each civ on one or two **core mechanics that change how you play** (not just stat tweaks), keep a shared readable roster underneath, and accept that strong asymmetry creates balance problems that need ongoing patching. AoE4's Mongols (pack up the whole base, steppe mobility) vs English (static defence, longbows, farms) is the canonical example. SC2's lesson is that distinctiveness came first and tuning second, which left gaps in army diversity.

### Cited Findings
- AoE4 Mongols can pack up their whole base and relocate. Only the Ovoo and outposts are static. — [AoE Fandom Mongols (AoE IV)](https://ageofempires.fandom.com/wiki/Mongols_(Age_of_Empires_IV)); [History Tools review](https://www.historytools.org/stories/age-of-empires-iv-review-a-masterclass-in-bringing-history-to-life)
- Game director Quinn Duffy said the goal was to reflect how each culture's geography, traditions and technology shaped how it fought. Duffy also acknowledged the nomadic mechanic is ahistorical (later Mongols built cities), so it is a deliberate gameplay abstraction. Creative director Adam Isgreen said the team wanted to push civ diversity, with the Mongols as the clearest case. Interviews note this asymmetry brings both appeal and balance problems. — [TechRadar AoE4 reveal](https://www.techradar.com/news/xbox-game-studios-finally-reveals-all-about-age-of-empires-4); [PC Gamer "New Age" via Magzter](https://www.magzter.com/stories/Puzzle-Gaming/PC-Gamer/NEW-AGE)
- The AoE4 English Longbowman outranges all generic ranged units (range 7). This is a civ identity expressed through a single stat on a familiar unit. — [Fandom Longbowman AoE IV](https://ageofempires.fandom.com/wiki/Longbowman_(Age_of_Empires_IV))
- SC2: the team first built units for distinctiveness, then tuned them. This led to some imbalance and a lack of Zerg army diversity in many matchups. The Shredder was cut because it stifled unit diversity. — [Game Informer Browder interview](https://gameinformer.com/b/features/archive/2010/04/08/an-extensive-interview-with-starcraft-ii-design-director.aspx)
- SC2 as a spectator sport: Browder said simplicity must still support skill. The Zerg rush was kept because it "provides a degree of uncertainty right off the bat". — [Game Developer GDC 2011](https://www.gamedeveloper.com/game-platforms/gdc-2011-developing-i-starcraft-ii-i-like-inventing-basketball-2-)
- Counter-example: Iron Harvest was criticised because two factions' anti-armor mechs perform "in the exact same manner with only minor differences". — [Cultured Vultures review](https://culturedvultures.com/iron-harvest-review/)

### Inferences
- **Kaganate (nomad):** identity = mobility + mounted economy. Cheap-but-fragile horse archers, mounted carriers (faster logistics), yurts that can be packed and moved (AoE4 Mongol precedent), and the batyr hero as a force multiplier (an aura or a duel-capable unit, capped at one). Weaknesses to compensate: weak static defence, expensive or weak heavy infantry, costly siege.
- **Aldmark (sedentary):** identity = defence + range + armour. Longbowmen with +1–2 range, knights as a heavy shock unit with high armour, strong walls/towers, a better late-game economy (farms). Weaknesses: slower army, poor at raiding, vulnerable to map control loss.
- Fairness lever: give both civs the same *counter answers* (both have spearmen, archers, cavalry, rams and mangonels, as the brief says). Vary the *best* answer, timing and efficiency, not the existence of an answer. Each civ should have a plan that beats every enemy composition, even if it is not their favourite.
- The hero (batyr) is a known balance risk (see WC3 hero-centric design). Keep heroes as a cost-efficient but killable unit, give them a respawn cost/time, and avoid stacking global auras.

### Gaps
- No GDC talk on AoE4 civ design specifically was found (e.g. a Relic GDC talk on civ asymmetry). The English design rationale was not found in primary sources.
- WC3 race-design sources (upkeep, heroes) were not fetched this session.

---

## 4. How is balance tested?

### Takeaway
Combine (a) spreadsheet math (DPS × HP per cost, time-to-kill matrices, a Lanchester-style "strength = N² × effectiveness" check), (b) automated seeded AI-vs-AI simulations with win-rate bands and confidence intervals, and (c) human playtests and telemetry. Simulation finds outliers fast. Humans judge feel.

### Cited Findings
- Lanchester's square law: fighting strength ∝ (number of units)² × per-unit effectiveness. To beat an enemy 3x as numerous you need 9x the per-unit effectiveness. — [Wikipedia Lanchester's laws](https://en.wikipedia.org/wiki/Lanchester%27s_laws); [Cambridge excerpt](https://assets.cambridge.org/97811089/77876/excerpt/9781108977876_excerpt.pdf)
- RTS adaptations use per-unit effectiveness ≈ DPS × HP. A StarCraft combat-prediction paper uses damage per frame and HP. The Achron analysis computes `hp * dps`. — [AAAI: Lanchester attrition laws for combat prediction in StarCraft](https://cdn.aaai.org/ojs/12780/12780-52-16297-1-2-20201228.pdf); [Achron Lanchester gist](https://gist.github.com/Muon/5657395); [arXiv Combat Models for RTS Games](https://arxiv.org/pdf/1605.05305)
- Limits: the square law assumes every unit can hit any enemy. This fails for anti-air restrictions, melee frontage, splash damage and range advantages. Empirically the square law "has not stood up to empirical scrutiny". — [arXiv 1605.05305](https://arxiv.org/pdf/1605.05305); [Cambridge excerpt](https://assets.cambridge.org/97811089/77876/excerpt/9781108977876_excerpt.pdf)
- Time-to-kill (TTK) as a balance lens: aoescout computes hits-to-kill per matchup, assuming continuous fire in range with bonus applied before armor (e.g. 39 archer shots per horseman; 9 spear hits per knight). — [aoescout](https://aoescout.com/blog/age-of-empires-4/aoe4-castle-age-unit-matchups)
- Indie AI-vs-AI simulation practice (examples, not authoritative):
  - ~190k seeded 1v1 battles, flagging matchups outside a **35–65% win-rate band**, swapping sides every other game to remove positional bias. Counter pairs are reported but not flagged, since lopsided counters are intended. — [heartpatch PR #88](https://github.com/MattBaldwin/heartpatch/pull/88)
  - Report win rates with 95% confidence intervals and deterministic seeds. Also track age-up times and unit effectiveness. — [era-of-kingdoms issue #9](https://github.com/Rizukiuf/era-of-kingdoms/issues/9)
  - Check the mirror-match baseline first: one project's AI-vs-AI control mirror was already 73% skewed. Scripted bots can produce misleading results (AI turtle collapsing under rush) that need human playtest confirmation. — [ai-cyberwar-rts issue #32](https://github.com/djsoapyknuckles/ai-cyberwar-rts-game/issues/32)
  - Simulation speeds outlier detection, but "mathematically fair" can feel bad. Beware overfitting to telemetry. — [gameconsole.link](https://gameconsole.link/ai-in-rts-gaming-how-new-acquisitions-could-change-strategy-)
- Live-game telemetry sites publish civ win rates (e.g. aoescout civ win rates and leaderboards), showing the data-driven patch loop used by AoE4/AoE2 communities and developers. — [aoescout](https://aoescout.com/)

### Inferences
- Concrete pipeline for a small Rust/Bevy team:
  1. **Data-driven stats** in a RON/TOML table, hot-reloadable. Bevy asset hot-reload makes in-game tuning fast.
  2. **Spreadsheet/CLI script**: for each unit pair compute hits-to-kill, TTK, and cost-normalised strength `(DPS_vs_target × HP) / cost` (Lanchester: compare `N²·eff` at equal-resource armies). Flag counters whose advantage is below ~1.5x (too soft) or above ~4x (too hard, no comeback).
  3. **Headless combat sim**: the ECS can run without rendering (`MinimalPlugins`), with a fixed timestep and seeded RNG. Run N-vs-M equal-resource fights for every pair (e.g. 1000 res each) in open field, then with a choke/kite scenario. Record win %, survivors' residual value and fight duration.
  4. **AI-vs-AI full games** in Aldmark vs Kaganate, swapping start positions. Track win rate with 95% CI, age-up times, and army composition at death. Check the mirror first.
  5. Human playtests for feel. Log per-match telemetry (units built, units lost by killer type) to a file.
- Use Lanchester only for **ranged vs ranged / mass fights**. For melee, frontage (linear law) applies, so cheap melee units scale worse than ranged in big numbers. This is a known reason massed archers/horse archers snowball and need a splash counter (mangonel).

### Gaps
- No primary developer source (Relic/World's Edge/Blizzard GDC) describing internal balance tooling or telemetry thresholds was retrieved.
- No public data on the win-rate band AoE4/AoE2 devs consider "balanced" (community convention is roughly 45–55% for civs at high Elo, but this is unsourced here).

---

## 5. What makes army control and fights interesting?

### Takeaway
Fights are interesting when (1) counters are soft enough that micro can flip them, (2) TTK is long enough to react (seconds, not frames) but short enough to punish mistakes, (3) positional mechanics exist (range, cover, chokes, splash, formation), and (4) units are visually readable so the counter decision is immediate.

### Cited Findings
- SC2: early-unit relationships "can be changed fundamentally with micro". Readability was a goal: "you know immediately what you have to do to stop it". — [Game Informer Browder interview](https://gameinformer.com/b/features/archive/2010/04/08/an-extensive-interview-with-starcraft-ii-design-director.aspx)
- SC2 layered counter via upgrades (Baneling, Stim, Baneling speed) creates a back-and-forth micro/macro race. — [Game Developer GDC 2011](https://www.gamedeveloper.com/game-platforms/gdc-2011-developing-i-starcraft-ii-i-like-inventing-basketball-2-)
- Browder: SC2 is "a more mobile game" than the original, emphasising movement and positioning. — [GosuGamers](https://www.gosugamers.net/news/11727-browder-starcraft-ii-is-a-more-mobile-game)
- Positional mechanics in CoH: cover cuts enemy accuracy by 50%/75% (light/heavy). Suppression pins infantry. These make *where* you fight as important as *what* you fight with. — [CoH2 changelog](https://steamcommunity.com/sharedfiles/filedetails/changelog/341279469?p=18); [Iron Harvest Change Log #20](https://kingart-games.com/article/110-iron-harvest-change-log-20)
- TTK numbers in AoE4 Castle Age (4 hits for MAA vs archer, 9 for spear vs knight, 39 archer shots vs horseman) show the range of designed matchups, from fast decisive counters to hopeless trades. — [aoescout](https://aoescout.com/blog/age-of-empires-4/aoe4-castle-age-unit-matchups)
- Mangudai design: high rate of fire, low per-shot damage, very fragile. The fantasy of kiting horse archers relies on mobility, and they are punished hard when caught. — [note.com unit tips](https://note.com/hunksandesu/n/nf37ae035091c?hl=en)

### Inferences
- **TTK targets** (from the AoE4 numbers above): equal-cost even matchup ≈ 10–20 s for groups of ~10. A hard counter wins a 1:1 cost fight with ≥50% of its value surviving. A single unit vs its counter dies in 3–5 hits. Avoid one-shots outside siege-vs-buildings.
- **Horse-archer kiting** (Kaganate signature): make it a skill expression, not automatic. Give a short attack-commit/stop time (e.g. 0.3–0.5 s windup), a speed advantage over foot units but not over light cav, and low HP. Aldmark answers: longbow range (outrange), knights/light cav to catch, mangonel vs blobs, walls to limit space.
- **Focus fire and overkill:** implement projectile "pending damage" tracking so auto-targeting spreads fire sensibly. Let the player manually focus.
- **Formations:** a simple box/line formation with melee in front and ranged behind, moving at the speed of the slowest unit, gives much of AoE's feel cheaply.
- **Micro vs macro:** keep the APM tax low (auto-cast, smart targeting of bonus targets, e.g. spearmen auto-prefer cavalry). That leaves micro choices (kite, flank, retreat, focus) as the skill.

### Gaps
- No published design target (e.g. "battles should last X seconds") from a developer was found. The TTK targets above are inferences.
- No sources fetched on AoE2/AoE4 formation mechanics or SC2 unit-separation/pathing design.

---

## 6. Common unit/balance mistakes in indie RTS games

### Takeaway
The recurring failures are counters that are too soft ("everything kills everything"), mirrored factions with reskinned units, distinctiveness without later tuning, unchecked AI baselines, and over-trusting a mathematical model.

### Cited Findings
- "The problem is we can use everything against everything." Iron Harvest players asked for clearer anti-blob answers. — [Steam Iron Harvest discussion](https://steamcommunity.com/app/826630/discussions/0/2943620809079940889/)
- Mirrored roles with minor differences across factions (Iron Harvest anti-armor mechs) erode asymmetry. Pickup/doctrine systems caused balance issues. — [Cultured Vultures review](https://culturedvultures.com/iron-harvest-review/)
- Units that stifle diversity get cut (SC2 Shredder). Building for distinctiveness without tuning led to a lack of army diversity. — [Game Informer Browder interview](https://gameinformer.com/b/features/archive/2010/04/08/an-extensive-interview-with-starcraft-ii-design-director.aspx)
- Skewed AI mirror baselines (73%) invalidate balance conclusions. Scripted bots exaggerate rush/turtle effects. — [ai-cyberwar-rts issue #32](https://github.com/djsoapyknuckles/ai-cyberwar-rts-game/issues/32)
- Square-law models mispredict splash, range-restricted and melee-frontage fights. — [arXiv 1605.05305](https://arxiv.org/pdf/1605.05305)

### Inferences
- Further common mistakes (design reasoning, not sourced):
  - Too many unit types for a two-civ game. 6–8 per civ is enough.
  - Bonuses that are too small to notice (+10%). Use bonuses that change hits-to-kill visibly.
  - Unbounded massing of ranged units (Lanchester snowball) with no splash counter or pierce armor answer.
  - Heroes that are too efficient (stat-stick heroes decide fights).
  - Siege that is good vs units (rams should be ~useless vs units; mangonels need friendly fire or a minimum range as a trade-off).
  - Fast cavalry raiding with no affordable static answer (towers, garrisoning, spearmen).
  - No min damage floor, so high armor makes units invulnerable.
  - Unreadable silhouettes, so players cannot see the counter.

### Gaps
- No indie RTS postmortem (e.g. from Gamasutra/Game Developer) on unit-balance mistakes was found within the tool budget. The inference list above is based on design reasoning and the cited AAA/AA examples.
