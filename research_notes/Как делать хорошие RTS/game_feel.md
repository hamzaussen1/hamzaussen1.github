# Game feel, juice and visual/audio readability in RTS

Research context: the target is a small Rust/Bevy RTS with low-poly KayKit-style characters and buildings. It has glTF animations Idle/Walk/Work/Attack/Death, procedural foundations and no sound yet.

Method note: WebSearch worked, but WebFetch was blocked by the session's network allowlist. These hosts failed to resolve: designingsound.org, playstormgate.com, cosmocover.com and gamedeveloper.com. Findings below come from search-result excerpts of the cited pages. Primary GDC slides were not reachable. Numbers marked "tutorial-grade" come from blogs and tutorials, not from shipped-RTS data; treat them as starting values to tune.

---

## 1. How do classic/modern RTS make units readable from a top-down camera?

### Takeaway
Every studio that has spoken on this says readability beats realism. They use strong silhouettes, exaggerated proportions (big heads, weapons and shoulders), saturated or contrasting color, and scale chosen for gameplay rather than reality. Team color is the strongest identification tool, but every studio has had to tune how much of the model it covers: too much looks garish and can itself hurt readability.

### Cited Findings
**StarCraft II (Blizzard)**
- Blizzard's art director described the house style as "strong silhouettes, exaggerated proportions, distinctive animations, and bold, saturated colors" so units can be told apart at a glance. — [GameSpot: Blizzard talks StarCraft II art design](https://www.gamespot.com/articles/blizzard-talks-starcraft-ii-art-design/1100-6171176/)
- Art director Sam Didier said that "in order to make the units read well we have added A LOT of team color", which made them look oversaturated. After community backlash, the team planned "one or more passes over all the units in the game to try to balance out team color". — [GosuGamers](https://www.gosugamers.net/news/7571-graphic-change-in-the-works-for-starcraft-ii); [Blizzplanet](https://www.blizzplanet.com/blog/comments/starcraft_2_graphical_changes_possible)
- Team color changes how a whole faction reads; Didier noted that orange team color "makes the entire Zerg look more brown and orange". — [PC Gamer: SC2 Week Zerg art](https://www.pcgamer.com/sc2-week-brand-new-zerg-art-style-revealed)

**Warcraft III**
- An early, more realistic WC3 look made units appear small next to large buildings. Didier's exaggerated style replaced it ("Everything felt heroic and mightier"). Working in 3D "forced the team to keep simplifying our style". — [Game Informer: How Blizzard has Reforged Warcraft III](https://www.gameinformer.com/2018/11/02/how-blizzard-has-reforged-warcraft-iii); [Warcraft III evolution guide](https://warcraft.wiki.gg:443/wiki/Warcraft_III_evolution_guide)
- Blizzard says its art team evaluates "scale, color, readability, and silhouette" for each model. — [Blizzard news: Warcraft III Reforged](https://news.blizzard.com/warcraft3/23150111)
- Players criticized Reforged for being "harder to tell units apart at a glance". They also suggested keeping exaggerated proportions such as enlarged heads. These are player opinions. — [Blizzard forums: graphics don't feel like WC3](https://us.forums.blizzard.com/en/warcraft3/t/feedback-graphics-dont-feel-like-warcraft-iii/275?page=4); [Should certain units be so gigantic?](https://us.forums.blizzard.com/en/warcraft3/t/should-certain-units-be-so-gigantic/4010)
- Community view: WC3 units "aren't supposed to be realistic sizes when compared to each other", and in a micro-heavy game "visual clarity is extremely important". — [Blizzard forums](https://us.forums.blizzard.com/en/warcraft3/t/blizzard-your-art-style-is-perfect-dont-change-it/562/36)

**Age of Empires IV (Relic/World's Edge)**
- Creative director Zach Schläppi: "readability and playability are top on our list in terms of the visual direction". The team pulled direct colors from AoE2 as an accent anchor, then deepened the values so the low-fidelity detail would read first, "such as the units, weapons". — [Windows Central interview](https://windowscentral.com/age-empires-4-preview-event-interview); [MobileSyrup interview](https://mobilesyrup.com/2021/04/10/age-of-empires-iv-relic-developer-interview/)
- Player criticism: when the player color is blue, "almost every part of that player's unit is blue", which "looks bad and also harms readability". Players also say some units are hard to distinguish, for example Cho-Ko-Nu vs. Chinese crossbowman. Some buildings look compressed in height, which breaks scale, and players argue scale should be consistent rather than realistic. These are forum opinions. — [AoE forums: graphics overhaul](https://forums.ageofempires.com/t/graphics-overhaul/258419?page=2); [Cho-Ko-Nu thread](https://forums.ageofempires.com/t/it-is-difficult-to-distinguish-cho-ko-nu-from-chinese-crossbow/175787?page=2); [Units seem out of place](https://forums.ageofempires.com/t/units-seem-out-of-place-graphical-and-animation-discussion/123121)

**Iron Harvest (King Art)**
- DevBlog #1: infantry must be easy to spot even in vegetation or cover, so the team chose "brighter colors and more contrast, even if it means sacrificing some realism". — [Iron Harvest DevBlog #1, May 2018](https://kingart-games.com/article/43-iron-harvest-devblog-1-may-2018)
- A reviewer called mech scale "arguably the source of Iron Harvest's biggest problem". Huge units next to small infantry hurt pathing and readability. — [PC Gamer review](https://pcgamer.com/iron-harvest-review)

**Stormgate (Frost Giant)**
- Patch 0.3.0 increased "battle readability by quickening impacts, reducing the size or opacity of effects that obscure the battlefield". — [Stormgate 0.3.0 patch notes](https://playstormgate.com/news/stormgate-patch-0-3-0) (title and summary from search; page not fetched)
- The art style ("Stylized Realism") was reportedly overhauled during development after fan feedback. Its stated focus was readability. — [Stormgate wiki (fan)](https://stormgate.fandom.com/wiki/Stormgate); [GamesBeat: more StarCraft-like look](https://gamesbeat.com/stormgate-campaign-one-ashes-of-earth-debuts-august-5-with-a-more-starcraft-like-look/)

**Age of Mythology: Retold**
- A Blood and Bones DLC patch added "an intensity adjustment for bloodied units to improve accessibility and unit readability". Gore and decals can hurt readability, so the team made them tunable. Other patches added ground detail ("flowers") to improve map readability. — [AoM Retold Update 18 notes](https://www.ageofempires.com/news/age-of-mythology-retold-update-18-21333/)

**Cross-genre (Valve TF2, GDC)**
- TF2 used a per-team color swatch with a general set of colors per team, not just flat red and blue. Readability came from team color plus distinct silhouettes. — [Game Developer: How Valve makes art to enhance gameplay](https://gamedeveloper.com/art/in-depth-how-valve-makes-art-to-enhance-gameplay)
- Diablo III's art director at GDC called legibility the most important principle of the game's visual direction. Cited in the same search results; primary not fetched.

**Indie evidence**
- Assembly RTS dev: putting team color on the whole vehicle "introduces too much visual noise", so they "only highlight the team color on the surface" (top) of each vehicle. — [itch.io thread](https://itch.io/post/15513596) (one of the itch posts in results; exact post uncertain)
- 0 A.D. players: units "blend in the terrain too much", and shields/weapons silhouettes are impossible to read when units overlap. — [Wildfire Games forum: units too small](https://wildfiregames.com/forum/topic/78723-units-too-small-hard-to-distinguish)

### Inferences
- For KayKit-style chibi models (already big heads and hands), keep the proportions; they already follow the Blizzard recipe. To make them read from an RTS camera height, scale units up relative to buildings. A common practical range in stylized RTS is that a soldier is roughly 1/3 to 1/2 the height of a house's walls. This number is not from a source; tune it in-engine.
- Put team color on large, upward-facing surfaces that the camera sees (shoulders, helmet top, shield face, banner, roof trim on buildings). Aim for a minority of the surface, not the whole mesh. This follows SC2's rebalance and Assembly RTS's top-surface approach. A cheap Bevy approach is a team-color mask channel in the texture or a vertex color, multiplied in a custom material.
- Distinguish unit types by weapon silhouette (spear vs. bow vs. axe) more than by armor detail. Weapons are what AoE4 deepened colors to highlight.
- Make terrain lower-saturation and lower-contrast than units, as Iron Harvest does. Keep VFX short and small, as in Stormgate 0.3.0.

### Gaps
- No primary GDC talk on SC2 art readability was found or fetched. The specific talk ("StarCraft II art direction", Dustin Browder's design/art trade-offs) exists, but the slides were not accessed. A rutube mirror exists: [SC2 Design / Art Trade-offs](https://rutube.ru/video/0135db070ac6097952c55b2bf633aa3b).
- No numeric unit-to-building scale ratios were found for any game.
- No official Northgard or Company of Heroes readability statements were found. Northgard sources were reviews only.
- Selection outlines/rings: no sourced specifics found. WC3/SC2 use ground selection circles and AoE4 uses outlines, but this was not verified in sources this session.

---

## 2. What feedback makes combat satisfying?

### Takeaway
Impact feel research points to three dominant levers: hit stop/timing, sound coherent with the hit, and camera behavior. In RTS, camera shake and freeze-frames must be used sparingly or not at all, because many hits happen at once and the camera is shared. The RTS-appropriate equivalents are per-unit hit flash, per-unit micro hitstop and knockback, readable projectiles, visible deaths and lingering corpses, and escalating building damage states (smoke → fire → collapse).

### Cited Findings
**General juice research**
- "Juice it or Lose it" by Martin Jonasson and Petri Purho, Nordic Game Jam 2012, layered tweening, flash, shake, particles and sound onto a plain Breakout clone. The game became far more engaging without any change to its rules. — [Wikipedia: Game feel](https://Www.wikipedia.org/wiki/Game_feel); [Itch.io juice blog](https://itch.io/blog/1059831/making-a-game-feel-juicy-with-simple-effects)
- A 2022 academic study found that "hit stop, sound coherence, and camera control may strongly influence players' impact feel", and that a lack of dedicated design on any one "may ruin" it. — [arXiv 2208.06155](https://arxiv.org/abs/2208.06155); [PDF](https://faculty.washington.edu/zkwen/articles/lin22features.pdf)
- Hit flash, tutorial-grade: whiten the hit object for about 50–100 ms. Shorter flashes go unnoticed and longer ones blur. — [eastondev: Flash, Shake, Floating Text, Sound, Particle](https://eastondev.com/blog/en/posts/dev/20260521-game-feedback-feel/)
- Screen shake, tutorial-grade: 0.1–0.3 s. Scale amplitude with power (about 2–3 px for weak hits, 8–10 px for strong ones) and match the duration to the flash. Layer the effects in this order: sound and shake at the moment of impact, then flash and particles, then floating text. — [eastondev](https://eastondev.com/blog/en/posts/dev/20260521-game-feedback-feel/); [Godot juice lesson](https://bjamba.github.io/teach-me-engineering/learn-godot/module-06-juice-polish/lesson-01-tweens-feedback.html)
- Hit stop, tutorial-grade, at 60 fps: 2–4 frames for light hits, 5–8 for standard hits, 12–20 for heavy hits. More than 20 frames "starts to feel like a bug". Another guide says 2–3 frames for light weapons and 6–10 for heavy. A single frame is too brief to register which target was hit. — [gamejuice: hit stop frame trick](https://gamejuice.pages.dev/articles/hit-stop-frame-trick); [uhiyama-lab: Godot hitstop](https://uhiyama-lab.com/en/notes/godot/hit-feedback-hitstop/)
- Obsidian's Avowed is cited as using hitstop as an animation technique to make hits punchy. — [PC Gamer](https://pcgamer.com/games/rpg/if-youve-been-worried-about-avowed-not-looking-punchy-enough-obsidians-combat-designer-has-a-hitstop-animation-superpower-that-might-reassure-you)

**RTS-specific**
- Stormgate shortened impacts and shrank effects specifically to improve battle readability. In RTS, effect size and duration trade directly against clarity. — [Stormgate 0.3.0](https://playstormgate.com/news/stormgate-patch-0-3-0)
- Company of Heroes: Relic's "Humanizing the Battlefield" pillar relies on soldier animations and audio (reactions, diving into cover, contextual speech) to make units feel like people. — [PC Gamer: 20 years of CoH](https://www.pcgamer.com/games/rts/discussing-20-years-of-company-of-heroes-with-the-team-carrying-its-torch-into-the-future/)
- CoH3 put large effort into destruction ("makes destruction an art form") and per-vehicle damage and dirt states. Tanks show accurate damage. — [PC Gamer: CoH3 destruction](https://pcgamer.com/company-of-heroes-3-makes-destruction-an-art-form); [NME: CoH3 tanks dirt and damage](https://www.nme.com/news/company-of-heroes-3-tanks-will-show-accurate-dirt-and-damage-3210943)
- Iron Harvest's building destruction is physically calculated and changes cover. Buildings "crumble to dust". — [PCGamesN](https://pcgamesn.com/iron-harvest/iron-harvest-terrain-destruction-video); [PC Gamer](https://www.pcgamer.com/alternate-history-mech-game-iron-harvest-details-destructible-environments-in-new-video)

**Deaths and corpses (WC3)**
- WC3 gameplay constants are reported by modders: "Decay Time (sec) – Flesh = 6" and "Bones = 6". The per-unit "Art – Death Time" sets the seconds between death and the start of decay. The sequence is death animation → corpse (flesh) → bones → sink and remove. One modder reported about 88 s corpse lifetime, which conflicts with this, so the exact defaults are uncertain. Corpses are also a gameplay resource for Undead (raise dead, corpse explosion). — [Hive Workshop: corpse decay problem](https://www.hiveworkshop.com/threads/corpse-decay-problem.192376); [Hive: decay time for skeletons](https://www.hiveworkshop.com/threads/decay-time-for-skeletons-resurrection.234272); [Liquipedia: Corpses](https://liquipedia.net/warcraft/Corpses)
- WC3 players asked for corpses to decay slower and building ruins to remain, so the aftermath of battles stays visible. — [Blizzard forums suggestion](https://us.forums.blizzard.com/en/warcraft3/t/suggestion-corpses-decaying-slower-building-ruins-remaining/3437)

**Buildings**
- AoE IV: a building below 25% HP catches fire, shows a flame icon and will burn down unless a villager repairs it. Buildings under construction took +50% damage in one patch. — [AoE forums: Fire attack on buildings](https://forums.ageofempires.com/t/fire-attack-on-buildings-aoe-4/135572); [aoe4world Season One patch](https://aoe4world.com/explorer/patches/patch-5.0.12973-season-one)
- Another game (Empires Mod) uses yellow smoke for unfinished buildings below 50% and fire for heavy damage. This is the same staged-damage pattern. — [Empires wiki: Structures](https://wiki.empiresmod.com/Structures)

### Inferences (actionable for the Bevy project)
- **Attack anticipation:** split the Attack clip into wind-up, strike and recovery. Fire the damage event on the strike frame, not at clip start. Typical stylized-RTS feel is a wind-up of about 0.2–0.4 s for melee and a strike of about 0.1 s. This is an inference, not sourced; read the strike frame from a glTF animation event or a hard-coded normalized time.
- **Hit flash:** on damage, set an emissive white or team-tinted overlay on the victim for about 80 ms, then lerp it out (sourced range 50–100 ms). In Bevy, swap or tween `emissive` on the StandardMaterial. Use a per-entity material handle or a shader uniform so the whole army doesn't flash.
- **Micro knockback:** translate the victim 0.05–0.15 units away from the attacker over about 60 ms and back. This is cheaper and more RTS-appropriate than a global time freeze.
- **Hit stop in RTS:** apply only per-unit (freeze the attacker's and victim's animation for 2–4 frames). Never freeze the global sim.
- **Screen shake:** only for big events seen on screen (building collapse, siege impact, hero death), with small amplitude, about 0.15–0.3 s, decaying, and an option to disable. Never for routine melee.
- **Particles:** small dust or spark bursts at the hit point (5–10 particles, under 0.3 s). Blood intensity should be optional, as in AoM Retold.
- **Projectiles:** arrows should be visibly larger than real and have a short trail. Spawn them at the hand bone on the release frame.
- **Death:** play Death, then hold the last frame as a corpse for about 5–10 s, sink it into the ground over about 1–2 s, then despawn. Optionally leave a decal or bones. WC3-like, scaled to WC3's reported 6 s constants. Corpses help players read who won a fight.
- **Building damage states:** below about 66% HP add light smoke, below about 33% (AoE4 uses 25%) add fire particles plus a flicker light. On destruction, spawn a collapse/sink animation, a debris burst, a dust cloud and a lingering rubble mesh. Procedural foundations can become the rubble footprint.
- **Health bars:** only on damaged or selected units, coloured by team, to show "who's winning". Not sourced this session.

### Gaps
- No primary data on wind-up times for AoE4, SC2 or WC3 attacks. WC3 has per-unit "Animation – Damage Point" and "Backswing Point" fields, but values were not retrieved this session.
- No sourced statement on whether SC2 or AoE4 use screen shake. The general understanding is that they use it only for nukes and big explosions, but this is unverified.
- No sourced hit-flash durations from shipped RTS games.

---

## 3. What makes the economy look alive?

### Takeaway
Classic AoE treats each job as its own visual unit: a distinct tool, a distinct work animation and a distinct carry pose that appears once the worker holds a meaningful load. This "show the job and show the cargo" rule is the core of a living economy. Ambient detail (birds, smoke, butterflies) is a small but real part of it.

### Cited Findings
- AoE2 gives each villager job its own idle, move, death and decay animations. Carrying animations replace the default walk once the villager carries more than 20% of capacity. — [freegamedev planet: AoE2 technical write-up](https://planet.freegamedev.net/?p=3481)
- In AoE2:DE each villager job is effectively a different unit with its own working, walking and carrying graphics. That comes to about 59 sprites per gender and 13 villager models per civ. Some jobs reuse sprites (oyster gatherer = gold miner, herder = shepherd). — [AoE forums: unique skins per culture](https://forums.ageofempires.com/t/we-need-official-unique-skins-for-each-culture/280214?page=7)
- AoE2 carry capacity is 10 for most resources and 35 for hunted food. This sets how often trips happen and so how much "traffic" the economy shows. — [AoE Wiki: Villager (AoE2)](https://ageofempires.fandom.com/wiki/Villager_(Age_of_Empires))
- AoE4's scenario editor includes ambient smoke, bonfires, seagulls and butterflies as separate objects. The game treats ambient life as authored content. — [AoE forums: smoke/fire/seagulls/butterflies bug](https://forums.ageofempires.com/t/scenario-editor-smoke-bon-fire-seagulls-butterflies-visual-bug/75253)
- Northgard is compared to The Settlers, a series built around visible logistics. Reviewers praise its "distinctive", detailed art. — [TechRaptor preview](https://techraptor.net/gaming/previews/northgard-preview-viking-smoothie); [PC Gamer review](https://pcgamer.com/northgard-review)

### Inferences
- Map one Work clip per job, or one Work clip plus swapped tool props attached to a hand bone: axe for wood, pickaxe for stone/gold, basket/hand-pick for berries, hammer for building. KayKit packs ship separate weapon/tool meshes, so tool swapping by job is cheap.
- Add a "carry" state: walk with the load attached (log on shoulder, sack, basket). If there is no carry clip, reuse Walk and attach the prop. Switch to it when the load exceeds about 20% of capacity, as AoE2 does.
- Add a little visual feedback per work cycle: a wood-chip or stone-spark particle on the swing's impact frame, and the resource node shrinking or changing mesh in steps (tree → stump; gold pile from 3 to 2 to 1 to empty).
- Construction: show stages based on progress, for example 0–33% foundation and scaffold poles, 33–66% walls and frame, 66–100% roof, then a small dust puff and a completion sound. Grow the building upward from the procedural foundation (a scale.y tween or a clip-plane reveal). Builders should play the hammer Work clip facing the building.
- Ambient: chimney smoke on houses and the town center, birds flushed from trees when units pass or wood is chopped, a few idle animals, and gentle cloud shadows. A day/night cycle is optional and risks readability. Unsourced design suggestion: if you add one, keep night bright and blue-tinted rather than dark.

### Gaps
- No sources found on AoE4 or Northgard construction-stage visuals or scaffolding specifics.
- No source found on day/night in these RTS titles; none of the core titles (AoE4, SC2, WC3 melee) uses a gameplay day/night cycle except WC3. WC3's day/night cycle affects vision, but this was not sourced this session.

---

## 4. Audio: acknowledgements, mixing, ambience, alerts, music

### Takeaway
RTS unit audio is organized into categories: Ready (when produced), Select ("What"), Move ("Yes"), Attack ("YesAttack"), and easter-egg "Pissed" lines after repeated clicks. Each category holds 3–5 variants, chosen randomly. Alerts must be throttled per battle area rather than per unit. In the shipped and community examples found, the cooldown is 10–30 s. Combat mixing in large battles depends on voice limiting per sound group.

### Cited Findings
- WC3 soundsets: selecting a unit plays a random Select sound, a move order plays a Yes sound, and an attack order plays a YesAttack sound. A typical WC3-style soundset is "4 Pissed lines, 3 What lines, 4 Yes lines, 5 YesAttack lines", plus a Ready line. — [Hive Workshop: Sound Help](https://www.hiveworkshop.com/threads/sound-help.325238); [Hive: Balnazzar soundset](https://www.hiveworkshop.com/threads/warcraft-iii-balnazzar-soundset.336982/)
- After repeated clicks, WC3 units play unique "Pissed" joke lines. This is widely loved and a signature of Blizzard RTS. — [PC Gamer: favorite unit click lines](https://pcgamer.com/whats-your-favorite-thing-a-unit-in-a-strategy-game-says-when-you-click-on-them); [Warcraft wiki: quotes](https://warcraft.wiki.gg/wiki/ForestTroll)
- In a comparable game (Icewind Dale), annoyed lines start after "about 8 or more" consecutive selections. A bug there failed to reset the counter on move/attack orders. The exact WC3 threshold was not found. — [Beamdog forums](https://forums.beamdog.com/discussion/comment/618046)
- Under-attack alerts: WC3's default wait after an attack notification is 30 s. — [Hive: disable attack notification](https://www.hiveworkshop.com/threads/disable-attack-notification-sounds-such-as-our-allys-base-is-under-attack.363585/)
- The openage reverse-engineering doc for AoE2 treats fighting in an area as one battle. The battle ends only after fighting stops plus a 10 s cooldown; a new fight after that triggers a new alarm. — [openage: attacking alarm](https://grok.dragonflybsd.org/xref/dports/games/openage/openage-0.3.0-1262-ga554ab49/doc/reverse_engineering/game_mechanics/attacking_alarm.md?a=true)
- AoE and 0 A.D. players complain that alerts are either too spammy (per-unit) or too throttled, which hides a second attacked location. SoundRTS proposes playing only the most important unit in a group, then a configurable ignore window of about 5 s. — [AoE forums](https://forums.ageofempires.com/t/under-attack-notifications-are-annoying-and-useless-please-fix-them/241084); [0 A.D. forum](https://wildfiregames.com/forum/topic/129162-attack-detection-dysfunctional/); [SoundRTS issue #148](https://www.github.com/soundmud/soundrts/issues/148)
- A UX essay warns that an alarming voice alert for a low-risk offscreen fight makes trivial events sound serious. Alert tone should match the stakes. — [uxdesign.cc: Disruptive Audio](https://uxdesign.cc/disruptive-audio-when-sound-works-against-the-game-design-goals-e134a9b2a117)
- Mixing: limit the number of simultaneous instances per mix group (voice limiting) and profile which groups have too many instances. — [Splice: dynamic game audio mix](https://splice.com/blog/dynamic-game-audio-mix/)
- SC2's audio director Russell Brower called SC2's sound "evolutionary rather than revolutionary", built on SC1's soundscape. Mixing specifics were not retrieved. — [Designing Sound: SC2 WoL](https://designingsound.org/2010/08/17/the-sound-of-starcraft-ii-wings-of-liberty/)
- CoH3 dev diary on audio covers individual unit voiceovers and WWII battlefield sound. Audio designer: Sam Griffin. CoH's contextual squad chatter is central to "Humanizing the Battlefield". — [Game Developer press release: CoH3 audio](https://www.gamedeveloper.com/press-release/company-of-heroes-3-como-relic-recrea-a-la-perfeccion-la-segunda-guerra-mundial-a-traves-del-audio); [PC Gamer: 20 years of CoH](https://www.pcgamer.com/games/rts/discussing-20-years-of-company-of-heroes-with-the-team-carrying-its-torch-into-the-future/)
- Free asset: "SciFi RTS Status Vocals" (status/alert announcer lines) on OpenGameArt shows the standard alert vocabulary (under attack, construction complete, unit ready, not enough resources). — [OpenGameArt](https://opengameart.org/node/5361)

### Inferences (minimal audio plan for a Bevy RTS with no sound)
- **Priority 1, UI and acknowledgement:** per unit type, 2–3 Select, 2–3 Move and 2–3 Attack lines. Play acknowledgements only for the first or "leader" selected unit, at most once per order, with a short global cooldown (about 0.3–0.5 s) so mass-clicking doesn't spam. Grunts or short words work fine and need no voice actor. Track a click counter for Pissed lines (threshold about 6–8 quick reselects).
- **Priority 2, combat:** each hit plays a short impact sound, pitch-randomized ±5–10% and volume-randomized, so repeats don't sound mechanical. Cap concurrent instances per group (for example at most 6–8 sword hits, 4 arrow releases, 2 deaths at once), and drop or steal the quietest or farthest. Attenuate by distance from the camera focus and mute off-screen combat except for alerts.
- **Priority 3, economy:** quiet chop, pick and build loops on the work impact frame, only for on-screen workers and with a low cap. Add a construction-complete chime.
- **Priority 4, alerts:** "We are under attack" for units and "Our town is under attack" for buildings. Group by area (cluster radius about 20–30 world units). Alert once per battle, then stay silent until 10 s with no combat there; 30 s minimum per same area is WC3's choice. Clicking the alert or pressing a key should jump the camera there. Add age-up and research-complete stingers.
- **Priority 5, ambience and music:** a biome ambience bed (wind, birds, distant water) that ducks during combat. Optionally, low-key music with a combat layer crossfaded in by combat intensity near the camera.
- Implementation note: in Bevy, `bevy_kira_audio` or the built-in `bevy_audio` with spatial audio. Kira supports instance limits and tweening. (General knowledge; not sourced this session.)

### Gaps
- Exact WC3 annoyed-line click threshold not confirmed.
- No primary source on SC2's or AoE4's voice-limit numbers or mixing priorities. The Designing Sound interview and Blizzard GDC audio talks were not fetchable.
- AoE (1/2/4) villager acknowledgement line counts not found.

---

## 5. What do art-direction talks and dev diaries say about RTS readability?

### Takeaway
Blizzard (SC2 and WC3), Relic (AoE4), King Art (Iron Harvest) and Frost Giant (Stormgate) all say readability is the top visual priority and that they accept losing some realism or prettiness for it. All of them later tuned team-color coverage, VFX size or proportions after player feedback.

### Cited Findings
- SC2: silhouettes, exaggerated proportions, distinctive animation, bold saturated color, heavy team color, later toned down. — [GameSpot](https://www.gamespot.com/articles/blizzard-talks-starcraft-ii-art-design/1100-6171176/); [GosuGamers](https://www.gosugamers.net/news/7571-graphic-change-in-the-works-for-starcraft-ii)
- Blizzard's SC2 lead designer has described design and art trade-offs (Dustin Browder's GDC talk "StarCraft II Design – Design/Art Trade-offs, Art Style and 3D Engine"). Content not accessed. — [rutube mirror](https://rutube.ru/video/0135db070ac6097952c55b2bf633aa3b)
- Making SC2 was described as "like inventing Basketball 2": the art could not change the game's readable language. — [PC Gamer](https://www.pcgamer.com/blizzard-say-making-starcraft-2-was-like-inventing-basketball-2)
- AoE4: "readability and playability are top on our list". Units and weapons are the priority read. — [Windows Central](https://windowscentral.com/age-empires-4-preview-event-interview)
- Iron Harvest: brighter colors and more contrast for infantry at the cost of realism. — [King Art DevBlog #1](https://kingart-games.com/article/43-iron-harvest-devblog-1-may-2018)
- Stormgate: quicker impacts and smaller or more transparent effects for battle readability. — [Patch 0.3.0](https://playstormgate.com/news/stormgate-patch-0-3-0)
- StarCraft Remastered's art write-up describes keeping the original readability while increasing fidelity. — [Blizzard: Remastering StarCraft's Art](https://news.blizzard.com/en-us/starcraft/20695698)
- Valve TF2 (GDC, cross-genre): team color plus silhouette plus a value hierarchy (characters stand out against muted backgrounds). — [Game Developer: Valve art](https://gamedeveloper.com/art/in-depth-how-valve-makes-art-to-enhance-gameplay)

### Inferences
- A usable "readability checklist" distilled from these sources:
  1. Grayscale and silhouette test at gameplay zoom: can you name each unit type?
  2. Team test: with the 2–8 team colors, can you tell sides apart on every biome?
  3. Value hierarchy: units > buildings > terrain in contrast and saturation.
  4. VFX budget: effects must not hide units, so keep them short and semi-transparent.
  5. Consistent, gameplay-driven scale.

### Gaps
- No access to primary GDC slides (SC2 art, Relic CoH art and audio, AoE4 art). "Juice it or lose it" was found only via secondary summaries.

---

## 6. Common indie RTS juice and readability problems and fixes

### Takeaway
Indie RTS feedback repeats the same complaints: units too small or blending into terrain, can't tell teams apart, battles where you can't see who is winning or why, and too much visual noise from team color or effects. The fixes are scale-up plus value contrast, limited but bold team color, per-hit feedback and health bars, readable deaths, and audio.

### Cited Findings
- "Units too small / hard to distinguish": weapons and shields are unreadable when units overlap, and units blend into terrain (0 A.D.). — [Wildfire forum](https://wildfiregames.com/forum/topic/78723-units-too-small-hard-to-distinguish)
- Zooming out makes far units unreadable. One indie scales unit icons with camera distance. — [itch.io feedback thread](https://itch.io/post/5336963)
- Battle outcomes are opaque: "didn't understand why battles turn out the way they do". The suggested fix is a combat or message log, and possibly pause. — [itch.io feedback](https://itch.io/post/5331071)
- "Can't tell who is on what team" appears in indie reviews. — [itch.io feedback](https://itch.io/post/16161924)
- Assembly RTS: full-body team color produced visual noise; the fix was team color only on top surfaces. — [itch.io](https://itch.io/post/15513596)
- One indie developer aims for battles that are "messy and chaotic, yet remain perfectly readable" and says the problem is still unsolved for them. — [itch.io](https://itch.io/post/16178284)
- An IndieDB devlog, "major visual improvements", documents an indie RTS readability pass. Details not retrieved. — [IndieDB](https://www.indiedb.com/news/major-visual-improvements)
- Strike Tactics post-mortem thread on "learning from the mistakes of Feudal Wars" (indie RTS). Details not retrieved. — [Wildfire forum](https://wildfiregames.com/forum/topic/21957-strike-tactics-learning-from-the-mistakes-of-feudal-wars/)
- Under-attack alerts done badly (spam or hidden second attack) are a frequent complaint. — [AoE forums](https://forums.ageofempires.com/t/under-attack-notifications-are-annoying-and-useless-please-fix-them/241084)

### Inferences: prioritized fix list for the Bevy/KayKit project
1. **Scale and contrast:** scale units up relative to buildings, desaturate and darken terrain slightly, and give units a subtle rim or fresnel light or outline so they pop.
2. **Team color:** about 15–30% of the visible surface (shoulders, helmet, shield, banner) and a team-colored ground ring or selection circle. Check colors on every biome and against the minimap.
3. **Per-hit feedback:** strike-frame damage, about 80 ms emissive flash, small knockback, a hit particle and a hit sound. Show health bars on damaged units, with optional "always show" on Alt.
4. **Deaths:** Death clip, then a corpse for about 5–10 s, then sink. Optional ragdoll is unnecessary; KayKit death clips suffice.
5. **Silent battles:** add sound early. Hit sounds, death sounds and acknowledgements give more perceived quality per hour than any visual effect, per the impact-feel study's emphasis on sound coherence.
6. **Who's winning:** health bars, corpses, retreat or flee animations, and optionally a floating damage number only for big hits. A battle log is possible but low priority.
7. **Economy alive:** tool props per job, carry props, chip particles, resource nodes depleting visually, chimney smoke, and staged construction from the procedural foundation.
8. **Alerts:** area-grouped attack alerts with 10–30 s cooldown and a minimap ping.
9. **VFX discipline:** every effect short (under 0.5 s), small, semi-transparent and never covering units (Stormgate lesson). Screen shake only for big events, and make it optional.

### Gaps
- Few indie devlogs with before/after readability fixes were found in full. Most evidence is player feedback threads.
- No quantitative studies on RTS unit size vs. readability were found.
