# RTS Controls, Input, HUD/Interface and Camera Design

Research note scope: control schemes, HUD conventions, camera setups and UX techniques players expect from a modern RTS (AoE II DE, AoE IV, SC2, WC3, CoH3, Stormgate), tuned for a small Rust/Bevy AoE-like RTS. That game already has a 5x3 grid command card (QWERT/ASDFG/ZXCVB), a minimap, a top resource bar, box select, Ctrl+1..9 control groups, H for the town center, "." for idle villager, and a camera you can rotate with [ ] and Alt+MMB.

Method caveat: WebFetch could not reach most primary hosts in this session (DNS blocked for moddb.com, gamedeveloper.com, news.xbox.com, waywardstrategy.com). Findings come from search-result snippets of those pages plus Liquipedia, official Age of Empires pages, Stormgate patch notes and forums. Most exact engine numbers (camera pitch/FOV, edge-scroll speed, double-click radius) were **not** found in citable sources and are listed under Gaps. Where I give typical values from general knowledge, they are marked "(unverified)".

---

## 1. What standard RTS controls do players expect?

### Takeaway
Players expect the SC2/WC3/AoE "grammar" of controls:
- **Selection:** left-click and box select; Shift adds or removes; Ctrl+click or double-click selects every unit of that type on screen.
- **Commands:** right-click smart command, plus A-move, Stop, Hold and Patrol on fixed hotkeys. Shift queues commands and shows waypoints.
- **Groups and macro keys:** 10 control groups, an idle-worker key and a town-hall key.
- **Remapping:** hotkeys can be remapped, with a grid preset. Every hotkey action should also be doable by clicking, and the hotkey should be printed on the button.

### Cited Findings
**Selection**
- Basic rectangle selection is not enough. Some indie strategy games lack add and remove for a selection, and "these small features separate good selection systems from weak ones." Holding Shift should add units to the group. — [ModDB: Selection in strategy games](https://www.moddb.com/news/selection-in-strategy-games) (search snippet)
- Double-click selection should filter smartly so a base isn't pulled in with nearby units: "When you have few units next to a base and you select all of them, there's a high chance that you don't want the base included." This is the basis for the "units over buildings" selection priority. — [ModDB: Selection in strategy games](https://www.moddb.com/news/selection-in-strategy-games)
- In SC2, Ctrl+left-click on a unit in the selection panel selects all units of that type. — [Liquipedia SC2: Hotkeys](https://liquipedia.net/starcraft2/Hotkeys)
- Double-clicking a unit selects all units of the same type on screen (AoE II player description). — [Steam AoE II HD discussion](https://steamcommunity.com/app/221380/discussions/0/358415206092248044)
- SC2 selection cap: the Versus wiki lists 255 units. AddResources says up to 200 units fit in one control group, but the selection panel shows them in "subgroups" (pages) of 24 or 36. Older 2009 beta claims of a 24-unit cap are outdated. — [StarCraft wiki: Versus](https://starcraft.fandom.com/wiki/Versus); [AddResources](https://www.addresources.org/c/information/how-do-i-select-a-specific-unit-in-starcraft-2)

**Control groups and macro hotkeys**
- SC2 has up to 10 control groups, one per number key, holding units and/or buildings. — [Liquipedia SC2: Hotkeys](https://liquipedia.net/starcraft2/Hotkeys); [TicTacTactics beginner guide](https://tictactactics.wordpress.com/2015/07/18/the-beginners-guide-to-starcraft-2-part-ii-hotkeys/)
- SC2 idle worker:
  - Default key is F1 (select idle worker).
  - Ctrl+click on the idle-worker icon selects all idle workers.
  - Patch 2.0.4 moved the idle-worker and warp-gate buttons together above the minimap.
  - The same patch added an option to show current vs ideal worker counts over geysers and town halls (saturation display).
  — [Liquipedia SC2: Hotkeys](https://liquipedia.net/starcraft2/Hotkeys); [Liquipedia: Patch 2.0.4](https://liquipedia.net/starcraft2/Patch_2.0.4)
- AoE IV idle villagers:
  - The default for "select all idle villagers" is Ctrl + . (period), with Ctrl + Up Arrow as the secondary key.
  - Community setups also use ` (tilde) for the next idle villager and Shift+` for all idle villagers, or "," for idle villagers.
  — [Xbox Wire: AoE IV hotkeys revealed](https://news.xbox.com/en-us/2021/10/22/age-of-empires-iv-hotkeys-revealed/); [ProGameGuides AoE IV hotkeys](https://progameguides.com/age-of-empires/all-controls-and-hotkeys-in-age-of-empires-iv-for-pc-and-console/); [AoE forums: QoL and hotkey suggestions](https://forums.ageofempires.com/t/qol-and-hotkey-suggestions/198160.md)
- AoE II DE UI shows the number of villagers on each resource and the total of idle villagers. — [The Loot Gaming review](https://thelootgamingblog.wordpress.com/2021/02/17/age-of-empires-ii-definitive-edition-review/)

**Grid hotkeys and remapping**
- AoE IV keeps two separate key profiles:
  - **Grid Keys** (the default, positional) and **Fully Remappable Keys**.
  - When you switch to Fully Remappable for the first time, it starts from the Grid layout.
  - Changes in one profile do not carry over to the other.
  — [AoE support: Fully Remappable Keys](https://support.ageofempires.com/hc/en-us/articles/7473968190356-Fully-Remappable-Keys)
- SC2 "Grid" is a fixed 5x3 command-card layout that maps to the QWERT/ASDFG/ZXCVB keys. Blizzard ships "Grid Left Sided" and "Grid Right Sided" presets (the right-sided one is for left-handed players). The community built layouts on top of it (TheCore, NewGrid, Darkgrid). A known weakness: Grid users find it harder to reach many control groups quickly. — [TL.net: modified grid layout NewGrid](https://tl.net/forum/starcraft-2/365172-modified-grid-layout-newgrid); [TL.net: TheCore](https://tl.net/forum/sc2-strategy/341878-thecore-advanced-keyboard-layout?page=7); [TL.net: Fleet keys](https://www.teamliquid.net/forum/sc2-strategy/404476-fleet-keys-refined-hotkey-systems?page=3)
- SC2 "rapid fire / smart cast": pressing the ability hotkey picks the ability, and pressing it a second time places it at the cursor. This is also how Protoss warp-ins work (default W = Warp-in). — [starcraft2coop.com General Tips](https://starcraft2coop.com/guides/generaltips); [Liquipedia SC2: Hotkeys](https://liquipedia.net/starcraft2/Hotkeys)
- Good UI lets players do almost any hotkey command through visual controls, and shows hotkeys in the UI. — [Game Developer: UI strategy game design dos and don'ts](https://www.gamedeveloper.com/design/ui-strategy-game-design-dos-and-don-ts) (search snippet)
- Player complaint about an indie RTS: it "needs hotkeys like A to attack, S for stop, and M for move." — [itch.io comment](https://itch.io/post/402912)

**Formations (AoE II)**
- AoE II has four formations:
  - **Line:** shoulder to shoulder, wider than deep.
  - **Box:** weak units in the center.
  - **Staggered:** gaps between units to reduce siege splash damage.
  - **Flank:** splits into two subgroups that try to surround the enemy.
  — [DiamondLobby AoE2 hotkey guide](https://diamondlobby.com/age-of-empires-2/hotkey-guide-aoe2/)
- A common tactic is to switch to Flank to dodge siege projectiles, then switch back to Line. — [DiamondLobby](https://diamondlobby.com/age-of-empires-2/hotkey-guide-aoe2/)
- Formation hotkeys differ between sources: Alt+A/S/D/F, Z/X/C/V in grid-like layouts, or custom setups. — [MagicGameWorld AoE2 DE hotkeys](https://www.magicgameworld.com/age-of-empires-ii-definitive-edition-pc-game-hotkeys/); [note.com AOE2DE hotkey intro](https://note.com/fleuret/n/n0f43be8d14b3?hl=en)

**Macro control layer**
- Game Developer's "three layers of control" article says the macro layer is where UI design matters most: balancing multiple groups, base building, research and production. — [Game Developer: three layers of control](https://www.gamedeveloper.com/design/the-three-layers-of-control-in-strategy-games-) (snippet)

### Inferences
These are synthesis plus general genre knowledge. Items marked "(unverified)" have no citation.

**Recommended baseline for the Bevy RTS**

Selection:
- **Click:** selects one unit.
- **Drag:** box select. Start dragging after about 4–6 px of mouse movement so a sloppy click isn't read as a box (unverified common practice).
- **Shift+click / Shift+drag:** toggles units in or out of the selection.
- **Ctrl+click or double-click (about 300–400 ms):** selects all units of that type that are visible on screen. Scope it to "on screen", not a radius, as SC2 and AoE do. Ctrl+Shift+double-click adds that type to the current selection (unverified).
- **Box selection priority:**
  - If the box contains any combat or worker units, drop the buildings.
  - If it contains military units, consider dropping workers too (common in SC2-likes; unverified).
  - Select buildings only when nothing else is in the box.

Commands:
- Right-click is the smart command: move, attack, gather, build or repair, garrison, or set a rally point depending on the target.
- A + left-click is attack-move. With no target it moves while engaging enemies on the way.
- S is Stop and H is Hold Position. **Conflict:** the game already uses H for the town center. SC2 uses H for Hold, while AoE IV and AoE II use H for the town center. In a grid layout, put Hold/Stop/Patrol on fixed command-card slots, keep H for the town center, and allow remapping.
- P (or a fixed slot) is Patrol.
- Shift+any command appends to the unit's queue. While Shift is held, draw a waypoint line from the unit through each queued point. When you release Shift, the queue stays but its lines fade.

Rally points:
- Right-click with a production building selected sets its rally point.
- Shift+right-click chains rally waypoints.
- Rallying onto a resource sends new villagers straight to gather.
- Show the rally flag and line only while the building is selected.

Control groups:
- Expose 10 groups (1..0), not 9.
- Ctrl+N sets a group, Shift+N adds to it, and N selects it.
- Pressing N twice quickly (within the double-tap window, about 300–500 ms) centers the camera on the group. Alt+N could steal units into a group: AoE IV/SC2 "steal" semantics, unverified exact key.

Macro keys:
- "." selects the next idle villager and centers the camera on it. Ctrl+. selects all idle villagers (matches AoE IV).
- Keep H for the town center: one press selects it, two presses center the camera, and repeated presses cycle through town centers.
- Add camera location hotkeys: F5–F8 in SC2, unverified. Ctrl+F5 saves a position and F5 jumps to it. Add a "jump to last alert" key: Space in SC2/WC3, unverified.

Smart-cast option:
- Pressing a build hotkey in the grid enters placement immediately.
- Holding Shift keeps placement mode active for several buildings (AoE IV/SC2 pattern).

### Gaps
- No citable source gave an exact double-click time window, double-click "radius", or drag threshold. SC2 and AoE use "visible on screen", not a radius. The exact SC2 behavior on very large screens is not documented in the sources I found.
- I could not verify the SC2 defaults for camera save/jump keys (F5–F8), Backspace (town-hall cycle), or Space (last alert) through a fetched source. They come from general knowledge.
- The SC2 unit-type selection priority rules (for example, workers dropped when a box includes army) were not confirmed by a source.

---

## 2. How do the major RTS lay out their HUD, and what is criticized or praised?

### Takeaway
The near-universal layout is:
- top: resources, supply and population;
- bottom-left: minimap with alert pings;
- bottom-center: the selection panel or unit portrait and stats, plus the production queue;
- bottom-right: the command card grid.

Idle-worker and army buttons sit next to the minimap. The trend in AoE IV and Stormgate is toward slimmer, cleaner and customizable HUDs. Two features were praised: a global build queue (AoE IV) and saturation counts (SC2, AoE II DE). The most common complaints:
- chunky decorative HUD art that eats screen space (Stormgate early, CoH3);
- a missing UI-scale option;
- an inability to hide or minimize elements such as objectives.

### Cited Findings
**AoE IV**
- The Season One update added a **Global Build Queue**. It gives "an overview of all your upgrades and units in queue at all times in the HUD." — [AoE IV Season One release notes](https://www.ageofempires.com/news/age-of-empires-iv-season-one-update-release-notes/)
- The Season Four update added:
  - a Minimap Zoom Level setting and a zoom button on the minimap HUD;
  - movement speed on the top level of the unit stats panel.
  — [AoE IV Season Four update notes](https://ageofempires.com/news/ageiv_seasonfour_update_60878)
- Patch 5.1.148:
  - fixed unassigned hotkeys still showing in the HUD;
  - reworked a visual "after players said it was visually distracting in some scenarios";
  - made the minimap clearer above 1080p.
  — [AoE IV Patch 5.1.148](https://www.ageofempires.com/news/age-of-empires-iv-patch-51148/)
- The Winter 2021 update:
  - made the wonder icon match the HUD objectives icon;
  - made the Primary Town Center icon noticeably larger than Landmarks on the minimap.
  — [AoE IV Winter 2021 update](https://www.ageofempires.com/news/age-of-empires-iv-winter2021-update/)
- Player feedback on AoE IV:
  - Players ask for more UI customization, such as shrinking or minimizing the victory-condition widgets, and some ask for a "Classic UI" toggle.
  - Opinion on the 2021 icon redesign was split; one thread compared the icons to "traffic signs".
  - Threads criticize the selection-panel design.
  — [AoE forums: What should AoE IV improve?](https://forums.ageofempires.com/t/what-should-age-of-empires-iv-improve/233172.md?page=2); [AoE forums: UI icons = Traffic signs?](https://forums.ageofempires.com/t/ui-icons-traffic-signs/134362.md?page=3); [AoE forums: UI selection panel and other mindless UI decisions](https://forums.ageofempires.com/t/ui-selection-panel-and-other-mindless-ui-decisions/176394?page=4); [AoE forums: Does the game need a UI overhaul?](https://forums.ageofempires.com/t/do-you-think-the-game-is-in-need-of-a-ui-overhaul/250524/11)

**SC2**
- Patch 2.0.4 grouped the idle-worker and warp-gate buttons above the minimap. It also added an optional current/ideal worker count over town halls and geysers. — [Liquipedia: Patch 2.0.4](https://liquipedia.net/starcraft2/Patch_2.0.4)
- I found no official documentation of SC2's minimap alert system in this session, beyond observer mode, where attacked units flash white. — [Liquipedia: Patch 2.0.4](https://liquipedia.net/starcraft2/Patch_2.0.4)
- Players request a combined command card for units from different production buildings (as SC2 co-op commander Tychus has). The obstacle they name is the limited number of command-card slots. — [Steam Stormgate discussion](https://steamcommunity.com/app/2012510/discussions/8/4513255594042391666/?l=japanese)

**Stormgate (Frost Giant)**
- Frost Giant's main approachability lever was simplifying the UI, with key functions one button press away on the keyboard or in menus. — [Digital Trends Stormgate preview](https://digitaltrends.com/gaming/stormgate-preview-frost-giant-studios-summer-game-fest)
- Players criticized the early UI as "chunky", with "unnecessary art taking real estate of the screen", and asked for SC2-style hotkey flexibility. — [Steam Stormgate discussion](https://steamcommunity.com/app/2012510/discussions/8/4513255594042391666/?l=japanese)
- Patch 0.5.0 removed the top bar UI from Versus "to give a cleaner, faster, and more immersive gameplay experience." — [Stormgate Patch 0.5.0](https://store.steampowered.com/news/app/2012510/view/534353549843235654)
- The Community Update reshuffled command-card slot positions per faction, for example moving units into specific bottom-left and bottom-right slots. This shows that slot position is treated as a design decision. — [Stormgate Community Update patch notes](https://playstormgate.com/ru/news/the-stormgate-community-update)
- Patch 0.1.0 improved the Observer and Replay UI: match timer, map name and tournament scores. — [Stormgate 0.1.0](https://playstormgate.com/news/content-update-0-1-0)
- Ryan Schutter was lead UX designer and did most of the UX/UI work. — [ModDB Q&A](https://www.moddb.com/features/frost-giant-stormgate-qa-w-ryan-schutter-howard-xing)

**CoH3**
- Players say the HUD "effectively take[s] up half of the screen" and ask for a scalable UI. — [Steam CoH3 discussion](https://steamcommunity.com/app/1677280/discussions/0/3782498683131601031)

**AoE II DE**
- AoE II DE options:
  - **In Game HUD Scale** slider, up to 125%;
  - **Tooltip Scale** slider;
  - colorblind dropdown with Deuteranopia, Protanopia and Tritanopia;
  - Unique Player Colors option.
  — [Age II DE Accessibility Features](https://www.ageofempires.com/age-ii-de-accessibility/)

**General UX**
- Dave Pottinger (AoE/Ensemble) said that even well-regarded RTS interfaces show "too much info, too geared towards the hardcore." The UI must feel responsive, which is harder with lockstep simulation. — [Wayward Strategy interview with Dave Pottinger](https://waywardstrategy.com/2015/05/04/lets-talk-rts-user-interface-part-1-interview-with-dave-pottinger/) (snippet); [Wildfire Games forum mirror](https://wildfiregames.com/forum/topic/20194-interview-let’s-talk-rts-user-interface-part-1)

### Inferences
HUD checklist for the Bevy RTS:

**Top bar**
- Show each resource with its gatherer count, e.g. "Wood 340 (8)", as AoE II DE does.
- Show population as current/cap, turning red when capped.
- Add an age/tech indicator and a game clock.
- Hovering a resource shows its income rate (unverified; common in AoE IV).

**Next to the minimap**
- Idle villager button with a count badge. It pulses when the count is above 0. Clicking it cycles idle villagers, Ctrl+click selects all.
- Find-army and town-center buttons.
- Minimap toggles: allies/terrain/resources, and friend/foe color mode.

**Minimap**
- Clicking or dragging moves the camera.
- Right-click on the minimap issues a move or smart command.
- Show the camera frustum as a trapezoid (not a rectangle) when the camera is pitched or rotated.
- Show alerts as expanding rings at the event location.

**Selection panel**
- Single selection: portrait, HP/armor/attack/range/speed (AoE IV added speed after feedback), and the current task.
- Multi-selection: a grid of small icons with HP tint. Clicking an icon selects that unit, Shift+click removes it, and Ctrl+click selects that type.
- Use tabs or subgroups for mixed selections. Tab cycles which subgroup's commands the card shows (SC2 behavior, unverified key).

**Production queue**
- Show the queue on the selected building: about 5 slots with a progress bar on the first. Clicking a slot cancels it and refunds.
- Optionally add a global queue strip (AoE IV Season One pattern), which is very cheap to add.

**Tooltips**
- Show the name, cost icons with numbers (red when unaffordable), build time, population cost, the hotkey, a one-line role, and "strong vs / weak vs".
- Grey out a button when its requirement is missing, and say why in the tooltip.

**Alerts**
- Use distinct audio ("You are under attack", "Villager under attack", "Building complete", "Research complete", "Pop capped").
- Add a minimap ping and a short on-screen text line.
- Throttle alerts: one per area per roughly 10–20 s (unverified typical value). Example: AoE has a cooldown so a raid doesn't spam alerts.
- A "jump to last alert" key is essential.

**HUD footprint**
- Keep the bottom HUD to about 20–25% of screen height or less (unverified rule of thumb).
- Offer a UI-scale slider of about 75–150%.
- Avoid ornate frames that hide the battlefield. Stormgate and CoH3 got this criticism.

### Gaps
- No primary source (GDC talk or dev blog) on the AoE IV or SC2 HUD layout rationale was retrievable. Game Developer, Xbox Wire and Wayward Strategy were blocked for fetch.
- No source for exact alert cooldown timers in any title.
- Warcraft III HUD specifics (hero icons on the left, item inventory 2x3, the day/night clock, the upkeep indicator) are from general knowledge, not from a fetched source.

---

## 3. What camera settings do these games use?

### Takeaway
Competitive RTS use:
- a fixed-yaw camera, looking "north", that is pitched (roughly 50–60° from horizontal by common modding knowledge; not confirmed by a source here);
- a narrow FOV;
- a tight zoom range.

Wheel zoom is cosmetic or limited, and edge-pan plus middle-drag pan are both offered. Rotation, where it exists (CoH2/CoH3 Alt-drag or Q/E, WC3 limited), is rarely used competitively. The reasons:
- the minimap and screen orientation stay matched;
- spatial memory stays stable;
- teammates share the same mental map;
- level designers know what players see;
- the rendering budget stays bounded.

AoE IV players repeatedly complain that max zoom-out is too close. "Panoramic" camera is the workaround.

### Cited Findings
- SC2 restricts camera controls to simple 2D movement plus zoom, with no free pitch or pivot. — [Practical Game Design (O'Reilly)](https://www.oreilly.com/library/view/practical-game-design/9781787121799/2d36d49a-932b-40d0-bd62-aba5ee120cbf.xhtml)
- SC2 lets you zoom in with the mouse wheel, as WC3 does. — [PC Games (DE) SC2 special](https://www.pcgames.de/Starcraft-2-Wings-of-Liberty-Spiel-34650/Specials/Starcraft-2-Spezial-Das-ist-neu-das-ist-anders-so-spielt-sich-Starcraft-2-637979/5/)
- SC2 editor camera details:
  - The default camera's zoom starts at about 32 distance units.
  - The max distance is editable in the data editor; one user saw it "locked on 400".
  - Modders recommend raising FOV rather than distance.
  - The pitch is set by "Angle of Attack Min/Max" fields.
  - Pitch wraps to 360 instead of going negative.
  — [sc2mapster: locking camera height](https://sc2mapster.com/forums/development/data/228721-locking-camera-height-help-needed); [sc2mapster: camera zoom distance and sound](https://www.sc2mapster.com/forums/development/miscellaneous-development/174572-camera-zoom-distance-causing-sound-effects); [sc2mapster: camera issues](https://sc2mapster.com/forums/development/miscellaneous-development/173001-camera-issues)
- WC3 camera:
  - Its "angle of attack" is the vertical view angle (1–360 scale).
  - Angle of attack, FOV, roll and rotation are all in degrees.
  - WC3 offers only limited rotation and zoom.
  — [Hive Workshop: camera question](https://www.hiveworkshop.com/threads/camera-question.161101/); [JASS doc: CameraSetupGetField](https://lep.duckdns.org/app/jassbot/doc/CameraSetupGetField); [search summary of Hive/forums](https://www.gamedev.net/forums/topic/653697-2-rts-vs-3d-rts/)
- AoE IV zoom:
  - Max zoom-out is capped; players say it is "unbelievable close to the ground".
  - Options > Camera > **Panoramic** is the workaround. One user says it is about 50% more zoomed out; another saw no difference.
  - A user reports the setting only applies when set from the main menu.
  - Claims that the cap exists for engine or PvP-fairness reasons come from players, not developers.
  — [AoE forums: Camera settings the solution?](https://forums.ageofempires.com/t/camera-settings-the-solution/168612?page=2); [Steam: For the love of God let us zoom out](https://steamcommunity.com/app/1466860/discussions/0/3952532945657202289/); [Steam: Why can't we zoom out more?](https://steamcommunity.com/app/1466860/discussions/0/4762082332675584042/)
- AoE IV Season Four added minimap zoom level and a minimap zoom button. That is a minimap fix, not a main-camera change. — [AoE IV Season Four](https://ageofempires.com/news/ageiv_seasonfour_update_60878)
- CoH3:
  - Players complain it feels "always zoomed in and too close" with no further zoom-out.
  - Players point to the AoE IV camera-height option and to zoom mods.
  - Q/E rotate the camera.
  - WASD camera movement is an optional alternate binding.
  — [Steam CoH3 zoom thread](https://steamcommunity.com/app/1677280/discussions/0/3782498683131601031); [Steam CoH3 controls thread](https://steamcommunity.com/app/1677280/discussions/0/3834297051372548637)
- CoH2 supports rotation with Alt-drag, but players rarely use it because the game is fast. — [Search summary of forum discussions](https://www.gamedev.net/forums/topic/653697-2-rts-vs-3d-rts/) (snippet)

Arguments for a fixed camera (all forum opinions, not dev statements):
- **Readability:** a set angle makes action easier to follow.
- **Performance:** it bounds how many units are visible at once.
- **Competition:** players want "the highest amount of fixed things".
- **Shared view:** in LoL, rotating the map would hurt team communication and minimap alignment.
- **Level design:** designers know what the player sees.

— [GameDev.net: 2D RTS vs 3D RTS](https://www.gamedev.net/forums/topic/653697-2-rts-vs-3d-rts/); [Blizzard SC2 forums: 3D vs 2D SC2](https://us.forums.blizzard.com/en/sc2/t/someone-please-explain-3d-vs-2d-sc2-starcraft-2/22565); [LoL boards: why map should not be rotated](https://boards.na.leagueoflegends.com/en/c/summoners-rift/2UqI7650-the-reason-why-the-map-camera-should-not-be-rotated); [Runic forums: ARPG fixed camera](http://forums.runicgames.com/discussion/33298/arpgs-and-the-fixed-camera-angle-whats-the-story)

### Inferences
Camera recommendations for the Bevy RTS. Values are starting points to tune in playtests and are unverified against shipped games.

**Default framing**
- Pitch about 55° down from horizontal; adjustable range about 45–65°.
- Narrow vertical FOV of about 30–45°. A narrow FOV reduces perspective distortion, so units at the top and bottom of the screen look the same size and box select feels uniform.
- Default view about 25–35 tiles wide on a 16:9 screen.

**Zoom**
- Mouse wheel zoom over about 0.6x–1.4x of the default distance.
- Lock max zoom-out in multiplayer and let it be freer in single player or spectator.
- Offer a "camera distance" option, since AoE IV and CoH3 players asked for it. Zoom-out is a very common request.

**Pan**
- Offer all three: edge-pan, middle-mouse drag ("grab" the ground), and arrow keys (optionally WASD, as CoH3 does).
- Edge scroll should trigger within a few px (about 2–10) of the screen edge.
- Use a speed slider; a default of about 1–1.5 screen widths per second is a guess and unverified.
- Scale pan speed by zoom distance.
- Turn edge-pan off when the window is unfocused or when the cursor is over UI. Confine the cursor in fullscreen or windowed-fullscreen.
- Clamp camera bounds so the map edge can't leave large empty areas.

**Rotation**
The game's current [ ] / Alt+MMB rotation works against the fixed-orientation conventions:
- **Option A, preferred for an AoE-like:** keep rotation, but make it opt-in in Settings, off by default. Add a "reset to north" key (for example Backspace or double-tap [ ]) that also eases back to north smoothly. Snap to 90° steps if rotation is on.
- **Option B:** keep free rotation, but always rotate the minimap camera frustum with it. Show a compass or north indicator, and keep the minimap itself north-up.
- Either way, the default for new players should be north-up, so screen-up, the minimap and team callouts all agree.

**Camera jumps**
- Ease camera jumps (alerts, idle villager, group double-tap) over about 0.15–0.25 s, or cut instantly. Many competitive players prefer instant cuts, so make this an option (unverified).

### Gaps
- I found no citable shipped values for SC2, AoE II DE, AoE IV, WC3, CoH3 or Stormgate camera pitch, FOV or distance. Values commonly quoted in modding circles were searched for and not confirmed: SC2 default distance about 34, pitch about 56°, FOV about 27; WC3 angle of attack 304 (= -56°), FOV 70, distance 1650.
- No source for edge-scroll speed values or edge-trigger pixel thresholds in any title.
- No developer statement explaining why AoE IV or SC2 avoid rotation; only community reasoning was found.

---

## 4. Click feedback: what does good feedback look like?

### Takeaway
Every input should produce immediate, local feedback, even if the lockstep simulation acts later:
- move markers (green arrows or circles), attack-target flashes (red), gather and build markers;
- selection circles or rings in team color;
- health bars on selection, on damage, or while holding a key (Alt in WC3);
- hover outlines;
- context cursors (attack sword, gather tool, build hammer, invalid cross).

Pottinger stresses responsiveness under lockstep, which is the main reason this local feedback matters.

### Cited Findings
- WC3: holding Alt shows health bars for all units. "[" shows bars for friendly units only, "]" for enemy units only. Reforged has an option to always show health bars. — [Classic Battle.net: WC3 special commands](https://classic.battle.net/war3/basics/specialcommands.shtml); [Blizzard WC3 Reforged forum: display unit health bar](https://us.forums.blizzard.com/en/warcraft3/t/display-unit-health-bar/1074)
- Players resorted to taping down Alt or AutoHotkey scripts to keep bars on. This shows demand for an "always show health bars" option. — [AutoHotkey community](https://www.autohotkey.com/board/topic/7190-warcraft-iii-healthbars-always-on-and-use-tgbyhn-for-inv/); [GameFAQs WC3 TFT](https://gamefaqs.gamespot.com/boards/589475-warcraft-iii-the-frozen-throne/42437080)
- UI must feel responsive even though RTS run lockstep simulations. — [Wayward Strategy / Pottinger](https://waywardstrategy.com/2015/05/04/lets-talk-rts-user-interface-part-1-interview-with-dave-pottinger/) (snippet)

### Inferences
Concrete feedback set to implement:

**Command markers**
- Right-click on ground: a green ring that shrinks over about 0.4–0.6 s at the click point. Play a unit voice or click sound once per command batch, not once per unit.
- Right-click on an enemy: the target briefly flashes red, or a red ring pulses under it twice.
- Gather, build and repair: a marker in a different color (yellow or blue) on the target.
- A-move: a red ground marker.
- Rally: a flag mesh plus a dashed line from the building.

**Selection and hover**
- Selection ring under each unit, in team color or green for own units. Use a dashed or thinner ring for allied or neutral units.
- Hover outline (rim or outline shader, or a brightened ring) on units, resources and buildings before clicking. This also signals what is clickable among dense trees.

**Health bars**
- Show them for selected units, damaged units (for a few seconds after a hit), and all units while Alt is held.
- Add an option to always show them.
- Color by team or by HP fraction (green, yellow, red), and keep the fill direction consistent.

**Queued orders**
- While Shift is held or the unit is selected, draw thin lines connecting the waypoints, with small dots at each point.

**Context cursors**
Choose the cursor from what the current selection can do with what's under the mouse:
- default arrow;
- sword: attack an enemy;
- axe/pick/basket: gather a resource type;
- hammer: build or repair;
- crosshair: attack-move or ability targeting;
- move arrows: edge-pan direction;
- red X: invalid placement or target.

**Building placement**
- Show a ghost footprint that is green when valid and red when blocked, with per-tile overlap tinting.
- Hold Shift to place several buildings.
- Show the build radius or aura while placing (for example a storehouse drop-off range).

**Feedback timing**
- Feedback must appear on the input frame, not when the simulation acknowledges the command.

### Gaps
- No citable source gave exact marker durations, sizes or colors from SC2 or AoE IV.
- I did not find documentation of AoE IV's health-bar visibility options during this session.

---

## 5. What accessibility and quality-of-life features are expected?

### Takeaway
The expected baseline:
- fully remappable keys, ideally with a grid preset;
- a UI and HUD scale slider (AoE II DE goes up to 125%), plus a tooltip scale;
- a colorblind mode (Deuteranopia/Protanopia/Tritanopia) and Unique Player Colors or friend/foe colors;
- game speed control and pause in single player;
- tooltips with costs, hotkeys and counters;
- camera distance and edge-scroll settings;
- options to hide or minimize HUD widgets.

### Cited Findings
- AoE II DE accessibility (Interface tab):
  - colorblind dropdown: Off, Deuteranopia, Protanopia, Tritanopia;
  - Unique Player Colors;
  - In Game HUD Scale up to 125%;
  - Tooltip Scale slider.
  The same page also lists UI narration.
  — [Age II DE Accessibility Features](https://www.ageofempires.com/age-ii-de-accessibility/); [Steam: turn off UI narration AoE2 DE](https://steamcommunity.com/app/813780/discussions/0/3370405530908107675/)
- AoE II DE colorblind modes adjust only player and minimap colors. Colorblind players asked for friend/foe colors. — [AoE forums: DE and colorblindness features](https://forums.ageofempires.com/t/de-and-colorblindness-features/63567); [AoE forums: Friend/Foe colors request](https://forums.ageofempires.com/t/friend-foe-colors-request-colorblind-user/74446)
- The console listing of AoE II DE includes a Game Speed option that reduces overall game speed. — [PlayStation Store: AoE II DE The Last Chieftains](https://store.playstation.com/en-us/product/UP6312-PPSA18654_00-0171980014238466)
- AoE IV offers Grid and Fully Remappable key profiles. — [AoE support](https://support.ageofempires.com/hc/en-us/articles/7473968190356-Fully-Remappable-Keys)
- Players asked AoE IV for UI customization, such as minimizing victory-condition widgets. — [AoE forums](https://forums.ageofempires.com/t/what-should-age-of-empires-iv-improve/233172.md?page=2)
- CoH3 players asked for a UI scale option. — [Steam CoH3](https://steamcommunity.com/app/1677280/discussions/0/3782498683131601031)
- AoE IV clarified the minimap at resolutions above 1080p. High-DPI legibility is a real concern. — [AoE IV Patch 5.1.148](https://www.ageofempires.com/news/age-of-empires-iv-patch-51148/)

### Inferences
QoL checklist for the Bevy RTS, in priority order:
1. Key remapping with a saved profile file, a Grid preset, and an alternative "classic" (mnemonic) preset. Show the hotkey letter on every command-card button.
2. UI scale of about 75–150%. Bevy's `UiScale` resource makes this cheap.
3. Colorblind and team-color options:
   - Friend/foe mode: self blue, allies yellow, enemies red.
   - A colorblind palette picked for distinguishability.
   - Never encode information by color alone: add shapes or icons to minimap dots for buildings vs units.
4. Single player:
   - game speed of about 0.5x–2x;
   - pause (P or Pause) that still allows issuing orders, which is very valuable for learners;
   - autosave.
5. Rich tooltips with an option to show detailed or brief ones.
6. Camera settings: edge-pan on/off and speed, keyboard pan speed, zoom range or distance, and rotation on/off.
7. Health bars: on selection, on damage, or always.
8. Alert settings: volume per category and a toggle for minimap pings.
9. Optional extras: auto-queue villagers or a "repeat production" toggle (AoE IV-like), and auto-gather after building a drop-off.
10. A replay or "last alert" key and an in-game hotkey reference overlay (F1 or ?).

### Gaps
- No source for the exact game-speed values in AoE II/IV. AoE II's classic "Normal = 1.5x" speed is general knowledge and was not cited here.
- I could not retrieve AoE IV's or Stormgate's full accessibility option lists.

---

## 6. What are common control/UI mistakes in indie RTS games?

### Takeaway
The repeat offenders:
- selection without Shift add/remove or type-select;
- box selection that grabs buildings along with units;
- missing hotkeys for core commands (A/S/H/P);
- hotkeys not shown on buttons;
- commands that only work through hotkeys, or only through buttons;
- no queueing or waypoint display;
- oversized decorative HUDs;
- no UI scale or remapping;
- information overload;
- a camera that is too close, or rotation that breaks orientation;
- unresponsive feedback under simulation latency.

### Cited Findings
- Indie strategy games often lack add and remove for a selection, and don't filter buildings out of type selections. — [ModDB: Selection in strategy games](https://www.moddb.com/news/selection-in-strategy-games)
- An indie RTS replaced box selection with "figure-based" click selection, saying it was more intuitive for its design. This is a counterexample: some games deliberately simplify selection. — [itch.io devlog post](https://itch.io/post/12872315)
- A player asked an indie RTS for standard command hotkeys: A to attack, S to stop, M to move. — [itch.io comment](https://itch.io/post/402912)
- Give visual UI equivalents for hotkeys and show the hotkeys. — [Game Developer: UI strategy game design dos and don'ts](https://www.gamedeveloper.com/design/ui-strategy-game-design-dos-and-don-ts) (snippet)
- RTS UIs show "too much info, too geared towards the hardcore" (Pottinger). — [Wayward Strategy](https://waywardstrategy.com/2015/05/04/lets-talk-rts-user-interface-part-1-interview-with-dave-pottinger/)
- Chunky decorative HUD art wastes screen space (Stormgate early-access feedback). — [Steam Stormgate](https://steamcommunity.com/app/2012510/discussions/8/4513255594042391666/?l=japanese)
- The HUD takes half the screen and the camera is too close (CoH3). — [Steam CoH3](https://steamcommunity.com/app/1677280/discussions/0/3782498683131601031)
- An AoE IV bug showed unassigned hotkeys in the HUD. Stale or incorrect hotkey labels are a recurring kind of bug. — [AoE IV Patch 5.1.148](https://www.ageofempires.com/news/age-of-empires-iv-patch-51148/)
- A master's thesis on the distribution of usability problems in games exists and may be relevant, but it could not be read in this session. — [AAU thesis PDF](https://projekter.aau.dk/projekter/files/264592381/Master_thesis_.pdf)
- General references on UI/UX underfocus in indie dev and UX lessons. — [GameDev.net: Game dev mistake 7, UI and UX underfocus](https://gamedev.net/news/4438-game-dev-mistake-7-ui-and-ux-underfocus/); [GameDev.net: 7 UX lessons from the trenches](https://gamedev.net/tutorials/game-design/ux-for-games/7-ux-lessons-from-the-trenches-r4969)

### Inferences
Audit list for the current Bevy build:

**Hotkeys and the command card**
- H for the town center vs H for Hold: decide, document and make it remappable. Under Grid, Hold should be a fixed card slot.
- Only 9 control groups (Ctrl+1..9): add 0. Add Shift+N to add to a group and double-tap N to center the camera.
- The grid card needs stable slot positions per unit type across contexts. Stormgate treats slot reshuffles as notable patch changes. Example: Stop always in the same slot, Attack always in the same slot.
- In Grid mode, hotkeys must follow the physical key position, not the letter. Use scancodes, not logical keys, so AZERTY and QWERTZ layouts still work. In Bevy, use `KeyCode` (physical) rather than `Key` (logical).
- Watch for focus bugs: hotkeys firing while a text field (chat) is focused, and edge-pan while the window is unfocused.

**Selection and feedback**
- Box select must not include enemy units or resources; when it does, it must not issue commands to them.
- When the selection mixes villagers and soldiers, the command card should show the primary subgroup, with Tab to cycle.
- Right-clicking on the UI must not issue commands into the world: clicks on the UI should not pass through. Dragging from the UI must not start a box selection.
- Feedback on every order: marker, sound, and a cursor change on hover.

**Layout and readability**
- The minimap must show the camera frustum correctly under rotation.
- Make sure tooltips show cost, missing requirements and hotkey, and that an unaffordable cost is red with the missing amount.
- Keep decorative HUD frames thin. Budget about 20–25% of screen height for the bottom panel.

### Gaps
- No quantitative study of indie RTS UI failures was found; evidence is anecdotal (forums, devlogs).
- Primary Game Developer articles could not be fetched, so their full lists of do's and don'ts are unconfirmed beyond the search snippets.
