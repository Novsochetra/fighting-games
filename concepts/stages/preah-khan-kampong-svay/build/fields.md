# The spec fields of this road

What the fields of the mission, its zones and its scenes do that are this road's own or that it was the first to use.
One section a subject; each field: what it does, one line of example. The specs are `G/src/data/missions/specs/23-preah-khan*.js`,
the scenes `G/src/data/backdrops/preah-khan*.js` (`G` as in `brief.md`); where an example and a spec differ, the spec is right.
A field that is left out leaves a road as it was before this one came.

## Boats: the elephant, the carts, the raft

Tried on a road of the tests (`test/support/baray-ride.js`); photographed with
`scripts/pk_ride_shots.mjs --zone 1 --out <folder>`. Soles and wheels are on +6, the deck on its cradle, no foot slides.

### Fields of a zone

| Field        | Example                                        | What it does                                                                                                                                                                                                                                                                                                                 |
| ------------ | ---------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `lake`       | `lake: [88, 1448]`                             | from bank to bank, offsets. Each zone's lake is a convoy of its own: boarding one boat moves no other lake's                                                                                                                                                                                                                 |
| `dry`        | `dry: true`                                    | a bed in place of the water: no water strips, reflection, foam, wake or fish; a body over the side bursts in dust at rise **+6** and is out, or is set back on the deck (-10)                                                                                                                                                |
| `deck`       | `deck: 72`                                     | the decks of its boats stand this high over the road. The banks must have the same rise                                                                                                                                                                                                                                      |
| `boats`      | `boats: ['elephant']`, `boats: ['ropeRaft']`   | decks 104 and 96 wide. The boat starts at `lake[0]` and lands with its right end on `lake[1]`                                                                                                                                                                                                                                |
| `raiderBoat` | `raiderBoat: 'oxCart'`                         | what the `boatIn` raiders come in: a stage 76 wide, three men each. `[['oxCart', 'oxCartSacks']]`: carts of two kinds, never two alike one behind the other                                                                                                                                                                  |
| `wallow`     | `wallow: [696, 920, 0.4]`                      | [from, to, pace] in offsets, by the middle of the deck: he goes at that pace, and as he comes in he lifts his trunk and blows a jet, once. Every foot and hoof that comes down between the two splashes, a cart's too, so give it the pool's own edges                                                                       |
| `looksOn`    | `looksOn: true`                                | near the landing the camera eases ahead of the deck toward the bank, so it does not jump as the boat moors. The moat's raft                                                                                                                                                                                                  |
| `dustDevils` | `dustDevils: [{ at: 592, damage: 0 }]`         | one sets out from beyond the right edge as the lead hero comes to `at`; only while the boat is under way. It walks the bed, its crown sweeps the deck: pulls within 72 (never off the deck), throws whoever stands in its way (8), is jumped over, raiders hop it. Also `drift` (-0.9), `pull` (0.5); `damage: 0` only pulls |
| `piers`      | `piers: ['pkFerryPostNear', 'pkFerryPostFar']` | the ferry's two posts on the ends of the moat, and the rope between them over the raft. They stand at rise 0, or `[kind, rise]`: `['pkFerryPostFar', -8]`                                                                                                                                                                    |

```js
{
  label: 'The Dry Baray', scene: 'baray', screens: 4, tiles: 'pk-bed',
  lake: [88, 1448], dry: true, deck: 72, wallow: [696, 920, 0.4],
  boats: ['elephant'], raiderBoat: [['oxCart', 'oxCartSacks']], dustDevils: [{ at: 592, damage: 0 }],
  blocks: [[88, 696, -8, -64], …],
  waves: [{ ...boatIn(['runner', 'knife']), at: 400, from: 'left' }, …, { ...boatIn([]), at: 1336 }],
}
{ label: 'The Lily Moat', scene: 'moat', screens: 1.5, lake: [84, 468],
  boats: ['ropeRaft'], looksOn: true, piers: ['pkFerryPostNear', ['pkFerryPostFar', -8]], waves: [boatIn([])] }
```

### Fields of a backdrop

- A lake's zone says what lives on it: `wash: 'still', egrets: false` has no birds and no fish of the Tonle Sap.
  `roams: false` keeps the birds over the water. Without the field Tonle Sap's egrets fly over **every** zone.
- `pools: [[from, to, row]]` on a layer of the scene that is water in front of the beasts: rings, likeness, wake and wet legs are laid on it as it is drawn (`render/scene/wading/`).
- `lake: true` loads `lake.png` and `lake-front.png` of our folder: they are the moat's alone.
- `cutGrain: true` beside a `cutAt`: the two zones' far layers change over grain by grain. With no `cutBlend` the line is hard: put it behind something tall.
- In a scene's `daybreak`: `airIn: 90` lets the air after the fight rise over so many ticks, and `clears: ['name', …]` names the layers that thin out grain by grain as the day breaks.
- `bossRim: { color: 'sunRim', sun: 276 }` on a scene: a boss has a rim a pixel wide on the side of the sun, whose column `sun` is (`bossRimOf` in `fighters/zone-tint.js`).
- `skyTurn: [from, to]` on a scene: over these offsets the whole sky turns into the next zone's, while the land keeps its own line (`cutAt`). The next zone's `later` plates are drawn once it has turned. `turn: [from, to]` on a plate of `later`: that plate comes over the first one so.
- On a layer: `fadeIn: [from, to]` (it comes in there, for the same trees in a later light), `rolls: [[offset, columns], ...]` (it moves over the sky as
  they walk, whole pixels), `endsAt: 910` (it ends whole on that line, which must lie behind something), `uncut: 'start'` or `'end'` (the grained change leaves that end alone).

### What to mind

- **The soles and the wheels are at rise +6, over the whole lake, the pool too.** Draw the bed's top there: `blocks` with the top at 8 (its lip shows a little
  lower). Dress over it is lifted from the lake's own bottom, row 316: `132 + rise`.
- **The pool's floor may lie lower (-8), but then its water has to hide it**: the bull, a cart, a wreck and a freed ox all go over it at +6, and hang in the air
  until the pool is drawn. So lay the pool's water behind them up to about +10, and a strip of it in front of them (a `fronts` layer at 1.0, or a front dress piece)
  over rows 174 to 185, so their soles are under it.
- **Where carts may come.** From behind (`from: 'left'`): the wave's `at` must be `lake[0] + 161` or more, or it comes from ahead. It is there in about 140 ticks.
  From ahead: a cart **stands** on the bed at offsets `at + 266` to `at + 375` (its ox included; measured) until the deck has come up to it, about 250 to 330 ticks, as oxen
  do not walk backward. With three or four men from ahead a second cart stands past it, end to end, up to `at + 451`. Keep that ground clear of the pool and before
  `lake[1]`: `at` is `lake[1] - 375` or less for one cart, `lake[1] - 451` for two. What has no room comes from behind.
- With three or more from behind, the second cart's ox trots beside the first one's wheel.
- An empty cart slows, drops behind and tips over, no nearer than 100 to the last wreck and never where the landing would keep it in sight (one ahead goes over at the elephant's feet and he passes it). Its wreck lies there until it is off the
  screen; its ox runs off free, back the way it came if the bank is nearer than 460 ahead; what loot lay on it is thrown across onto the deck. Nothing strikes a cart or its ox; heroes may walk onto its stage, and it waits while they do.
- The first empty cart leaves 40 ticks after the last man is off it.
- Three men stand on it side by side while it rolls, each in his own place, and are free once it lies at the deck. A wave of three from one side is one cart; of four, a full one and one with
  a single man behind it, the outer drawn first.
- The raft rings on its way too, every 150 ticks and softly (`calls.way`).
- The elephant goes 0.6 a tick with no swell, 0.65 the raft, by whole world px, and the screen goes with them: the deck stands still on the screen and the
  scene slides past, so place what is to be seen by where the deck is: its left end shows about 108 to 118 from the screen's left.
- Both wait until **every** hero is aboard, with their own boards lit (`boards`; a gold ring on older boats), motes, an arrow 40 over the deck and a bell, and wait again if one gets off onto the bank they leave.
  Keep the 60 rows over the deck at the near bank free of tall dress, or the arrow is lost in it.
- **Both stand still while a hero's ultimate runs.** Over such a lake his beasts, thorns, flames and rushes run at the deck's height, over the open bed too, and he
  is set down on the deck.
- **"Go!" and the next zone wait for the landing**, for any lake with one boat, so the next zone's wind never blows on the deck. The last empty wave is
  then only a second guard; `waves: [boatIn([])]` is enough for the moat. An empty wave is not counted under the clock (`WAVE 1/4`), and the moat shows no count.
- A breakable with `aboard: true` in its fifth value stands on the zone's boat and goes with its deck (the raft's basket: `[112, 'basket', onLakeBed(), 0, { aboard: true, look: [40, 41] }]`); its offset is where it
  stands while the boat waits. `drift` and `gyro` stay Tonle Sap's.
- The raft leaves short level dashes on the water, whole pixels that part and break up, behind lilies and steps (`ripples`),
  and the water laps its hull here and there (`render/scene/raft-laps.js`), never in the even dashes of a boat with an engine.
- In the tour, a spot on the lake has the deck under the hero: `shoot.mjs at --x <spot>` and the timeline show the elephant and the raft anywhere on their way.
- Dust low in front of the feet is a layer of the scene (`fronts`), not the boats'. Footfalls, hoofs and wheels raise their own (`puff`, `trails`), on the dry bed alone.
- On a kind in `preah-khan-boats.js`: `shade: { sprite, left, under }` lies on the ground under it; its `gait` raises a `puff` per dry footfall and `trails: { sprite, at, every }` leave theirs behind wheels.
  Neither shows in the pools (`sim/hazards/boat-cues.js`, `render/scene/boat-shade.js`). `lootIn: 12` keeps loot that far from the deck's ends. `apart: { behind, ahead, next }` is the clear space between a cart
  alongside and the deck, and between two carts, `speed` how fast it makes up ground, `moreWrecks` the other ways it may lie. `boards: [...]` with the ready light: the planks between those columns are lit in place of the
  ring (`render/scene/lit-boards.js`). `ripples: true`: its wake is whole pixels on the water behind lilies and steps, no see-through lines.

### Types and kinds

- `staysAboard: { hooks: 2, ticks: 210 }` on a raider's type: he fights from the stage of the cart next behind the deck until he has hooked twice or stood there for 210 ticks, and then comes over like the rest. Knocked onto the deck he fights on there; once it has moored he comes ashore. The `hauler` has it.
- `yanksOverGaps: true` on the mission: a hero his hook lets go over the gap to the deck is struck back at once, before they fall.
- A boat's kind (`src/data/preah-khan-boats.js`, in the shape of `BOAT_KINDS`) may say: `density`, `frameWidth`, `under` (pictures drawn beneath the deck),
  `gait` (frames by the way gone), `walks`, `stands`, `loops`, `raises`, `sprays`, `topples` (a wreck, once), `flees` (its freed ox), `surge`, `steady`, `carriesAir`, `cart`, `leads`,
  `calls: { waiting: 'bell', off: 'trumpet', moored: 'trumpet' }`, `ropeAt`, `ripples` (lines on the water in place of a wake),
  `brink` (how near to its end anybody may walk), and in the `gait` for what wades: `down` (frames a foot stays), `wide` (px across), `falls` with each foot's place; `wets` names the strip of its wet legs. The file's head and `data/boats.js` explain each.
- Sounds asked for: `trumpet`, `bell`, `oxCart`, `dustBurst` (all in `live/dust-sounds.js`), and the older `gust`, `timber`, `land`, `splash`.

## The road's own small things: loads, cranes, the gate, a shadow

- `outlinedWords: true` on the mission: its combo, its GO and its banners are drawn in a dark outline and lower, for skies of cream and orange (`hud/loud-words.js`).
  It also gives the end's card and the players' tags that outline, names a boss's move once under his bar, and lays the arrows at the screen's edge clear of a touch pad.
  A zone's name takes a row clear of the hint's plate, and the hint stands at the foot of the screen, clear of what is struck (`hud/banner-place.js`, `overlays/hint-place.js`). While a boss is fought it hangs on two lines under the
  panels, on the side of the sky free of him, goes to the other as he flies in under it, and waits while the plate of his call or of his name hangs there. A player's tag fades while a raider or a boss stands beside him (`tagShare` in `fighters/player-tags.js`).
- `sheetsLap: true` on the mission: while the screen shakes or punches, each sheet of the road's picture lies half a pixel over the one before it. `shakeOverscan` lays the sheets' edges between two pixels, and
  a hairline stood at x 4740 in the wall's last fight (`tiles/sheet-lap.js`).
- `solidDust: true` on the mission: the engine's own puffs, rings and landing dust are whole pixels in the sand's tones, no see-through ones (`render/fx/solid-dust.js`). A blow's sparks, rings and stars move with a shake and are
  not stretched by a punch of the camera, which left them soft edges (`whole` in `render/camera-transform.js`, `render/draw-in-front.js`).
- `raiderFlash: { lasts: 2, again: 6, lit: true }` on the mission: a raider who is struck is `lit` for two ticks, his own tones made light with his outline and his folds left, in place of a flat white shape, and not again for six
  (`render/fighters/tint.js`). A hero who is struck is raised out of his dark the same way, with a dark line round him (`fighters/hero-struck.js`). A tell keeps outline and darkest tone and has a gold rim.
- `shotLook: 'pk'` on the mission: what raiders throw, its mark, its pieces and the fire it leaves are the strips named `pk…` in `data/fx-sprites-road-shots.js`, laid on whatever they land on: they never hang over an edge, and
  break in the water with a splash. The bomber's pot in the air is one of them (`pkPot`). Left out, all is as on the older roads.
- `poolSplash: { load: 'pkSplash', stone: 'pkPlop' }` on the mission: the strips where a crane's load falls into its water, and where a raider's stone breaks in it. `fallingBlocks.propStoneWet` on the theme: the picture of the load once it lies in it.
- `padGivesWay: true` on the mission: the touch pad fades wherever a hero, his raider or the end's words stand under it (`ui/screen/pad-gives-way.js`).
- `puddles: [[1351, 1449]]` on a road whose boats walk: where the bed is wet, so that hoofs and devils raise water there, not dust (`isWet` in `boat-motion.js`).
- `footDust: SAND_FEET` on the mission, `STONE_FEET` on a zone of another stone (`data/foot-dust.js`, the galleries): the strips of dust where somebody lands, falls, and runs (`sim/fx/landing-dust.js`, `lying-dust.js`). Where the ground ends or
  steps down beside them the strip ends too, and a few grains run over the edge (`dust-runs.js`, `pkSpill`). A raider's leap off a road with `footDust` raises the zone's own dust, and a splash (`poolSplash.stone`) where he lands in water
  (`sim/fx/soil.js`); on an older road still the theme's `ground.sand`.
- `litter: [[-160, 60]]` on a zone: the spans, from its left wall, where fallen leaves lie; whoever lands or runs there throws some up.
- `goodsPieces: true` on the mission: what breaks flies off in drawn shards of its own ware (`data/goods-pieces.js`, `sim/fx/goods-pieces.js`), in place of square chips. A shard that comes down on water, shallows or a cut pool, goes under in a
  leaping drop (`sim/fx/rubble.js`).
- `mounds: { heap: 'pkMound', burst: 'pkMoundBurst' }` on the mission: the earth a burrowing raider pushes along, and how it is thrown open. When the heroes run on and the whole heap is
  off the screen he walks in after them; with only its rim in the picture he comes up out of it and walks in from there (`sim/hazards/mounds.js`, `preah-khan-mound.test.js`).
- `gathersBlows: true` on the mission: the numbers of one man's blows are one that grows, by his side and off his chest; after 24 ticks without a blow, or 90 in all, a new one begins (`sim/combat/blow-row.js`).
- `hurtWash: { half: 10, full: 15 }` on the mission: how far the red of a hurt hero reaches goes by the blow: its edge alone, from 10 on half the way in, from 15 the whole picture; low health is the middle one (`sim/combat/hurt-wash.js`).
- `drawnBlows: true` on the mission: no sheet of light over a raider's swing, as his own frames have the stroke drawn (`render/fighters/trail.js`).
- `shadowsCut: true` on the mission: the shadow at a fighter's feet ends where his floor does (`render/fighters/fighter-shadow.js`).
- `namesBolts: true` on the mission: the hint for the first shot names what flew, a bolt or a knife (`sim/hazards/shot-hint.js`).
- `chestLook: 'pkChest'` on the mission: the boss's chest is the road's own, seen from the front (painted by PixelLab, `pk_pixellab_chest.py`).
- `outlinedWords: true` also gives numbers, words, bars and tags one rule for their place (`hud/word-spots.js`): each takes the nearest free spot, whole inside the screen, clear of the plates and of the big number before it, on
  whole pixels. They are written after the world and its dust, on the screen (`hud/laid-words.js`, `hud/play-words.js`), so no punch of the camera softens them. GO is said once, and the clock, the wave, the lives and the purse
  clear while a fighter is behind them (`hud/plate-share.js`). At the end the title lies on the paving and the loot in one row under the purse, over the open sky (`hud/clear-layout.js`, `hud/summary-places.js`).
- `crate: [whole, broken]` in a set of `LAKE_PROP_SETS`: the frames of `breakables` that the road's own item crates take. Left out: the plain drawn one, which is gone once broken (`render/scene/crate.js`).
- `cracks: [1, 3, 4]` in a set of `LAKE_PROP_SETS`: the frames that a plank which is about to go plays, its warning on the wood itself. Left out: the red bar.
- `afterName: true` on a tell: he gathers himself only once the zone's name is off the screen. `density: 2` on the tell's piece: it is drawn as fine as a fighter.
  With `peeks` he crouches under his sign (`tuft`), not in the cover's middle, and straw flies there in place of the older roads' hat.
- `wades: true` on the mission: its `shallows` come over the feet of whoever stands in them (`standsInWater` in `data/missions/moats.js`), and a run kicks up drops, not dust.
- `stones: ['slab', 'slabB']` in a set of `LAKE_PROP_SETS`: those looks of `fallingPlanks` crack and break up instead of blinking and dropping.
- `torn: 'pkTorn'` there: the sheet of what hangs from the two ends of a bridge whose planks are gone, its middle over the gap's: frames 0 to 2 as it whips down, 3 to 6 as it sways (`src/render/scene/breaking/torn-ends.js`).
- `crate: [16, 17]` there is the crate the road's food comes in, whole and broken. The `wholes` of a `crate` should be another thing, as only food lies in that one.
- `wholes: { jar: [0, 8, [14, 15]] }` there: the frames a kind takes in turn along the road, a pair `[whole, broken]` where it breaks in its own way.

### Loads, cranes, gates and the shadow over the raft

| Field           | Example                                                                             | What it does                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| --------------- | ----------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `fallingBlocks` | `fallingBlocks: [{ at: 588, trigger: 332, stays: true, foot: 92, size: [24, 24] }]` | `foot`: how high the load's underside hangs over the road's line; left out, it hangs under the block over it. `size`: [wide, tall] of the step it leaves; left out, 32 x 32. The hanging picture (`hanger`) is 58 tall, its lowest row the underside, and plays its `frames` if it has any; the `open` one takes its place once the load has gone                                                                                                                             |
| `timberProps`   | `timberProps: [{ at: 256, drop: 37, rise: 22 }]`                                    | a crane: struck at its post, the block falls `drop` to the right of it (left below nothing) onto the floor **there**, from its underside's `rise` over the post's foot. It strikes 27 to either side of where it lands, never back to the post. In `shallows` it splashes and the water lies over its foot. Left out: the old prop, its block comes down where it stood, from 40 up                                                                                           |
| `fences`        | `fences: [[1116, 0, 'gate']]`                                                       | the third value is a look out of `looks` in `LAKE_PROP_SETS.preahKhan`: `'gate'` is the picket gate (93 wide: 56 to the left of its line, 37 to the right; shut, struck, down), its chips pale timber. Left out: the spiked barricade                                                                                                                                                                                                                                         |
| `wingShadow`    | `wingShadow: { at: 276, to: 420 }`                                                  | once, 20 ticks after the lead hero passes `at`, a flying Garuda's shadow (`fx/krut-overhead`, 167 x 89, rows 105 to 193) goes over the screen from right to left in 95 ticks, over wall, hero and water; its numbers are `WING_SHADOW` (`src/data/wing-shadow.js`). From `at` until 70 ticks after it the raft's bell hangs still and does not ring. `to` may be left out: whoever first stands past it sees none. Set the egrets' `near` so that they go up at the same `at` |
| `drinks`        | `drinks: true`                                                                      | there is water where the zone's boat lands: once the bull has called, he lowers his trunk to it, curls it to his mouth, and so on for as long as he is seen. The water's surface must be painted at **+6**, as in the pool; his trunk ends flat there                                                                                                                                                                                                                         |

- **Dressing over a lake** counts from the lake's own bottom. Do not write the number: `import { onLakeBed } from '../lakes.js'`, then `[724, 'egret', onLakeBed(6)]`
  stands on the bed's +6, and `onLakeBed()` on the road's line. `LAKE_BED` is the row itself, 316.
- **The crane's numbers and its pictures are tied** by `test/unit/data/preah-khan-hung.test.js`: cut the crane anew and it says whether `at`, `drop`, `rise` or `size` have to change.
- **A fence that comes down frame by frame**: `falls: { gate: { held: 3, down: 3 } }` in its set of `LAKE_PROP_SETS`, by the fence's `look`: how many ticks each frame stays, and the frame the fall begins on. Its sheet then holds whole, a frame for each blow before `down`, and from there on the fall, the last of them how it lies. Left out: one frame for broken, as ever. A look that brings its own boards (`BOARDED` in `sim/hazards/fences.js`) throws no chips with the last blow.
- The gate's sheet comes from the painted gate (`rework/road-screen.md`), the shadow of his wings is `fx/krut-overhead` (`rework/moat-screen.md`), the drinking frames are made by
  `scripts/pk_boats_bull_drink.py`, after `pk_boats_bull.py`.

- **`tread: true`** on a bare `roof` or `deck` lets a walker step up onto it from the one beside it, up to 8: `roof(col, [40, 44], 72, { bare: true, tread: true })` after
  one at 64. A deck catches only what is over it, so without it he walks in under the higher one and falls. Say it on every one that follows another.
- **A `glow` among a zone's `lights`** takes `blend` (`'multiply'` for a painted shade, `'lighter'` for painted sun; left out, it is laid on as it is):
  `{ kind: 'glow', piece: 'wall-light', at: 340, rise: 40, blend: 'lighter' }`.
- Air on the `along` plane (`gustBank`, `sandGust`) lies on the ground of the zone that is drawn, on a ride too: `src/render/scene/road-air.js` (the `road` plane there is Phnom Da's: over the tiles, under the fighters).

### A floor that gives way with pictures of its own: `breaks` with `frames` in a ride's art

`pkFall` in `preah-khan-wall-rides.js` is the example. Without `breaks` a fall is drawn as before, with `cracked` and `hole`.

| Field           | Example                                     | What it does                                                                                                                                                                                                                                                         |
| --------------- | ------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `frames`        | `['wall/fall-roof-0', ... 3]`               | the first lies there until he stands on it; the others come in turn while it braces. Their middle is the hole's middle                                                                                                                                               |
| `sags`          | `[0, 1, 2, 4]`                              | how far he sinks with each of them                                                                                                                                                                                                                                   |
| `rise`, `under` | `20`, `34`                                  | rows of the picture over the walk line; how far under that line its stone ends, where the dust runs out                                                                                                                                                              |
| `joints`        | `[31, 51, 15, 72]`                          | columns from the hole's left edge the dust runs from: the first two before he comes, all as it cracks                                                                                                                                                                |
| `ends`          | `'wall/fall-ends'`                          | what is left of it once it has gone, the size of a frame                                                                                                                                                                                                             |
| `lip`           | `{ name: 'wall/fall-lip', drop: 86 }`       | the broken floor under it, `drop` below the walk line; it goes on over the shaft, where the zone's picture ends                                                                                                                                                      |
| `birds`         | `{ frames, at: [[-50, -84]] }`              | they sit there (feet from the hole's left edge and the walk line) and are off at the first crack                                                                                                                                                                     |
| `burst`         | `{ name, width: 176, rise: 26, period: 3 }` | a strip of a cloud, `width` a picture, `period` ticks each, from the tick it goes                                                                                                                                                                                    |
| `stones`        | `{ name, cell: 48, turns: 16, each }`       | a sheet, a row a stone and its turns across. Each: `row`, `at` where it lay, `half` its height, `spin` turns a tick, `over` px off him half way down, `ahead` how far before him it lands, `follow` and `spread` across the screen, `late` ticks, `front` before him |

`carryFronts` beside `breaks`: `true` lets the front strips of both zones go with the ride. `{ speed: 1.3, arriving: false }` lets the strip he leaves go up at 1.3 times his fall, in whole pixels, and the next zone's stay away till he
is there. A strip that goes up shows its foot: it must have one.

`grains: true` beside `breaks`: what goes up past him as he falls is sand in threads of whole grains (`src/render/ride/fall-grains.js`), not the upright strokes every other fall has.

`shadowless: true` beside `breaks`: the heroes throw no shadow from the tick the floor is gone until they land.

`leavesStones: true` on the `exit`: the `stones` of its `breaks` lie in the zone he falls into for as long as he is near where he came down (`src/render/ride/stone-strikes.js`). Each of them has a `leaves`, a name in `STREWN`
(`data/stone-breaks.js`): the chunks it breaks into and the dust it strikes out of the floor. Without it they are gone as he lands.

`dropPose: true` on the `exit` itself, beside `standAboard`: the hero falls already on the tick the floor goes. Without it, as on the older roads, he stands at ease over the hole for that one picture.

One more way to draw a layer of the `shaft`: `bursts: { at: 88, step: 15 }` with `frames` is what they break through: nothing until the ride has brought the
layer's top to row `at`, then a frame for every `step` pixels it scrolls on, then nothing.

## Boat art and birds

You set none of this: naming `elephant`, `oxCart` or `ropeRaft` in a zone brings the pictures. Keep room for them. Sizes and anchors:
`boats-art.md`; to look at them: `sheets/boats-*.gif` and `.png`.

- **The elephant** covers 104 w of deck; his tail reaches 3 w behind the deck's left end, his tusks 9 w past its right end, the lifted trunk
  about 18. He is 66 w from the walk line to his soles. The bell's post stands 18 w over the deck, 11 w from its left end. His jet comes down in the
  60 w ahead of the deck.
- **An ox-cart** has a stage 76 w wide, 72 w over its wheels, and an ox that reaches 33 w past the stage; its rear bar 6 w behind it. While it waits the
  ox stands on four feet.
- **A cart that goes over** falls to pieces in 35 ticks and lies from 5 w behind its stage's left end to 27 w past its right end, 57 w high, till it is off the screen. Its ox
  runs off at once behind the elephant. Dressing on that ground shows through and behind it, so keep it low there.
- **The raft**: deck 96, the bundles 9 more on each side, 15 deep under the deck. Its posts are the zone's `piers`, never dressing.
- **A bird that sits and flies off**, as a piece that a dress list lays (`preah-khan-road-pieces-life.js`, `preah-khan-gallery-life.js`):

```js
// sits, looks down now and then, and flies off up and ahead as a hero comes within `near`
sparrow: {
  frames: ['gallery/sparrow-0', 'gallery/sparrow-looks', 'gallery/sparrow-0', 'gallery/sparrow-1', 'gallery/sparrow-2'],
  period: 6,
  bolts: { near: 58, rests: 3, restPeriod: 22, wings: 2 },
},
// drifts about its spot, `reach` px each way, once round in `period` ticks
butterfly: {
  frames: ['baray/butterfly-0', 'baray/butterfly-1', 'baray/butterfly-2', 'baray/butterfly-1'],
  period: 4,
  hover: { reach: [14, 6], period: 380 },
},
```

- `bolts` also takes `perch: 'fence'` (it sits on a gate: off at the first blow on a fence within 48 of it, before the gate comes down; `gate-pigeon` in `preah-khan-road-pieces-life.js`), `after` (ticks before it goes, so that a flock is no row of twins), `way` (-1 or 1: always to that side, and not away from him), `ticks` and `fade` (how long it is
  seen, and its last ticks, going out). The three sparrows on the trestle are in `preah-khan-road-pieces-life.js`; the squirrel there only stirs, and stays on its bough.
- Place them as `[offset, name, 132 + rise]`: 138 stands at a dry bed's +6. Several with one `near` go up one after another as he
  comes; for one flight set them within 20 w of each other. `flies` is for birds that burst out as a raider leaves cover, not for these.
- `sits` on a bird of a ride's floor (`preah-khan-wall-rides.js`): the frame it starts from; two side by side start from two (`render/ride/floor-birds.js`).
- **In the last pool his soles and the wheels are at +6 too.** Where the bed is sunk under them (`blocks` at -8) the water's surface has to be painted at +6
  or a little over it, or they walk on air.

## How this road fights: fields for its waves and its men

Of the mission (`23-preah-khan.js`):

- **`reinforcedFrom: 'left'`**: the boss's helpers come from that side alone. Left out: from either.
- **`stakesStopShots: true`**: a barricade nobody has broken stops a raider's shot that comes at it lower than its stakes. It knocks, throws chips and stands in the
  wood for 50 ticks, or till the stakes break (`stopAtStakes`, `standInStakes` in `sim/hazards/fences.js`). A shot fired away from it by one who stands at it flies.
- **`raidersApart: 20`**: half of the 40 px two raiders keep between them. Those who overlap are pushed apart slowly, and with it come: a place of his own
  for each who closes in, the nearest to the hero first, or as far from the others as he can where none is free (`sim/brains/enemy/places.js`), one after the other over a gap or up a step (`one-by-one.js`), a line at a deck's edge
  (`sim/fighters/edge-line.js`), two who wait trade distances rather than cross, and breath out of step (`sim/breath.js`). `raiders-apart.test.js` holds it, `preah-khan-waves.test.js` that nobody is kept away for ever.
  He also slows close behind one who walks (`paceBehind`), and a walk is 6 or 7 ticks a frame by the man, begun on a frame of his own (`inHisStride`); one who comes in waits beyond the screen's edge while
  another is close before him (`waitsOutside`), steps off an edge onto nobody (`comesDownOn`) and leaps onto a deck where nobody stands (`isLandingTaken`); the turn to strike goes to one who stands before him and is as ready
  (`whoseTurn`); and one whose way another bars stands and waits behind him, on a cart even with his turn (`isBarred` in `in-his-way.js`). `raiders-in-a-row.test.js` has them all. Whoever changes the 20 plays whole missions again: what goes wrong first is a fight that waits for a man who cannot come.
- **`raidersFindAWay: true`**: one who holds the turn to strike and is kept off the hero lets another have it (`turns.js`), one who springs in vain at a face takes the next from a step back
  (`hop.js`), one under a roof leaps up it where it leads on to the hero (`roof-leap.js`), and with two heroes he goes by the one near him (`hero-to-fight.js`).
- **`alertPosts: true`**: a man at his post is shoved off it by nobody, wakes to a hero who comes right up to him, and holds back no wave before his own (`sim/stage/posts.js`).
- **`leavesBehind: true`**: a thrower who stood at a post (`ranged` on his type) is not dragged along by the edge of a screen that runs on past him, and follows the hero no further than 130 px from there unless the
  screen is shut. Left behind he is out of the fight and holds no wave back; he takes it up again when the hero comes back or strikes him, and is gone with his zone (`sim/stage/left-behind.js`).
- **`fairEnds: 40`**: with a hero so near to a shut end of the fight only one shot at a time comes at him: nobody throws while another does or his shot still flies (`sim/brains/enemy/shut-end.js`).
- **`makesRoom: true`**: one who stands where another is about to come down off a roof walks out from under him first (`sim/brains/enemy/make-room.js`). In the middle of a blow, posted or struck he cannot.
- **`lullEnds: 150`**: nobody struck for so many ticks, with raiders on the screen: the next in turn goes up to the hero, whatever he waited for, and a thrower high over him comes down (`sim/stage/lull.js`).
- **`lootFalls: true`**: loot that lies on something falls once that is gone from under it: a cart tipped over, a plank fallen (`sim/items/loot-motion.js`). On the roads that do not ask it hangs where it lay.
- **`stakesHoldOff: 48`**: a raider beyond unbroken stakes stops this far from their middle, clear of the wood, and comes through once they are down. The next stands
  behind him, beyond the screen's edge if need be (`sim/hazards/behind-stakes.js`).
- **`bodyOverhang: 3`**: a body rolls, a few px a tick, to the nearest place where the floor holds all of it but so many px at either end, 56 px off at most, and by choice where nobody lies yet
  (`sim/fighters/lying.js`, `lying-room.js`). On a cart it rolls to the middle. Where there is no such place he goes up once more and is gone at the top of it. How far each sheet's man reaches as he lies is in
  `data/enemies/raider-reach.js`, by the sheet's own pixels (`raider-reach.test.js` holds it to them): a new sheet needs its line there.
- **`keepsWithin: 1`**: a raider who stands or walks has all of him over floor but for so many px. He stops there (`sim/brains/enemy/brink.js`), steps back in when he was left over the edge, and
  goes on over it only where he means to: down to the hero, over a gap, off a cart. `preah-khan-footing.test.js` tries every drop of the wall and the galleries.
- **`strides: { usual: 11, bulwark: 18, ... }`**: how far before his middle the raider of each sheet sets his foot in a strike. He is drawn back from a drop until there is floor under it (`sim/fighters/stride.js`).
- **Who stands in one another walks out of it** (with `raidersApart`): `sim/fighters/step-round.js` sends two who are nearer than two thirds of their room apart at a walk, also on a cart's deck, up a step, and off one who lies there, and nobody comes in
  on a spot that is taken (`landing-spot.js`). Nobody is sent into a wall. One set back on his way stands for 14 ticks (`givesWay`), or he would tread on the spot. One who waits beyond the screen's edge has the ground at that edge under him
  (`footX` in `arena-bounds.js`), or half of him dropped into the picture where a wall or a hole lies behind it.
- **`warn: 60`** on one of a zone's `fallingBlocks`: ticks of warning of its own. Grit runs from the joints round it, a shadow 30 wide gathers on the floor below and
  stays until it strikes, and the stone cracks aloud (`stoneCrack`).

Of a wave:

- **`lockAt: 690`**: where the locked screen starts, an offset, when it is not the hero's own place. The camera slides there, and never past him. Left out: round the hero.
- **`fromNormal: { standing: [['sentry', 886]] }`**, or `{ kinds: ['runner'] }` for one who comes in after the wave's own: men who come on Normal and Hard alone.
- **`gaps: [20, 100, 100, 100]`**: the ticks each of the wave's men comes in after the one before him, in the order of its kinds. Left out: as on any road.
- **`atLatest: { at: 1290, left: 6 }`**: it comes there though up to `left` men of the waves before still stand; left out, one at most may (`sim/stage/next-wave.js`). The dry baray has it from the last pool on, so that
  the fight goes on while the bull walks and not after he has stopped.
- **`earth: [[from, to], ...]`**: the only ground a burrower of this wave digs out of; it takes the nearest of it to the hero.

Of a zone:

- **`bedFall: { lies: 24, dry: 'pkBedBurst', wet: 'pkSplash' }`** (the zone with the ride): a hero who falls off it lands on the bed in a burst of dust, or of water in a pool, lies there so many ticks, gets up and leaps back
  onto the deck, 26 px inside the end he fell from. It costs him his combo and no health, and nothing strikes him till he is up (`sim/hazards/bed-fall.js`). He is drawn again over the plates before the
  bed while he lies (`render/fighters/fallen.js`). Left out: he goes under and comes back, as on any lake.
- **`nameX: 92`**: the middle of the zone's name on the screen, where the picture leaves it free (the moat: clear of the egrets on their lintel). Left out: the screen's own.
- **`crate: -117`**: where the zone's crate of food stands, an offset. Left out: -120.
- **`heroMargin: 16`**: a hero stops this far inside the screen's edges, where he is seen whole. Left out: 6. Loot that would come to lie past his reach rolls in to it (`loot-motion.js`). Only the court has it; the run into the last door goes through it.
- **A breakable's fifth value**: `[374, 'jar', onLakeBed(31), 0, { look: [10, 29] }]`: `look`, which of the sheet's vessels, whole and broken, instead of the one its number in the list gives (29: broken off its foot, which stays where it stood, for a stone in the water no wider than that); `aboard: true`, it stands on the deck of
  the zone's boat and rides with it (`preah-khan-goods-over-water.test.js`).

Of a boss's kit (`boss-kits/krut.js`):

- **`helpers: { single: ['shield'], strikeFrom: 70, waits: 240 }`**: those he calls: never two of a kind in `single` at once; nobody strikes until he is `strikeFrom` px inside the screen (on a phone the stick lies there), or has tried to for `waits` ticks (`sim/bosses/helpers.js`).
- **`holds: [...]`**: his health stops at a share of it (40%, 15%) until a move has been shown once (the dust storm, the Storm of Feathers), so two strong heroes see both (`sim/bosses/held.js`). In play it held him five seconds at the longest.
- **`hpForTwo: 1.6`**: his health with a second hero in the game.
- On a move: **`callsNobody: true`**: no helper is called while it runs; **`helpersWait: true`**: those already there take no turn and step back; **`devilsTogether: true`** (his gale): once one of its devils has thrown a hero the others blow out;
  **`devilsInSight: true`**: they set out where they can be seen.

- **`opensWith: [...]`**: no move twice running, a skill after every close blow and every knee, and each of these once before the second half starts.
- **`keepsClear: true`**: he strikes from no place under the storm's dust, and flies out of it first. A hero who stands in it is blown gently inward (`storm-front.js`).
- **`marks: 'wind'`** on a move: its warning is a dithered gold-red band of dust along the floor, tapered at both ends (`render/fighters/wind-mark.js`). Left out: the red box.
- **`yields.holdsLoot: true`** on the type: loot and numbers of the last blow wait until he is stone, and the chest comes up by the hero, at least `chestOff` px from his niche (`sim/items/held-loot.js`).
- **`flash: { lasts: 2, again: 18, lit: true }`** on the type: a blow makes him flare with his own lines and feathers kept (`lit`), two ticks, and not again for 18. Left out: the flat white of every raider.
- **`glances: true`** on the type: what bounces off him rings with gold sparks and no word (`sim/combat/block-hit.js`). Left out: "Stone".
- **`yields.apart: 26`** on the type: two heroes stand this far from one another at the wall once he is calm, or both stopped on one spot (`arena-bounds.js`).
- **`fxStyle: 'sand'`** on the type: the crest of his landing is sand (`render/fx/sand-crest.js`).

A phone's buttons cover the right 110 px of the screen: `clearOfThumbs(game, x)` in `sim/fighters/arena-bounds.js` keeps his stoop and his chest left of them.

## Krut, the boss of the court

**`bossFrom: 'right'`** (any boss's zone): the side he comes in from; left out, the left, behind the health bar. The court has it.

`boss: 'krut'` on the court and on the mission; `reinforcements: ['runner', 'shield']` (never empty). He comes in a tongue of
the storm from the right by himself: **do not give `bossWaitsAt`** (it would set him on the floor). He plays on any road; the fields below are
the court's own places. Offsets are from the zone's left wall, `rise` is over the road (row 184).

```js
perches: [{ at: 120, rise: 46, high: true }, { at: 240, rise: 41, high: true }, { at: 184, rise: 36 }],
niche: { at: 184, rise: 36 },
shelters: [[70, 130], [219, 261]],
```

- **`perches`**: where his talons stand, the middle of the stone. `high: true`: no blow, ultimate, aim or firefly reaches him there,
  only his own feather struck back; he goes to the one farther from the hero, and to one as he is met. One without `high` is the low one
  a jumping blow reaches: 28 to 40 up. Give at least one of each.
  - **Height is not what keeps him safe, so keep the high ones low enough to be seen.** He stands 82 tall, and the HUD covers rows 0 to 45 left of
    column 54, 0 to 25 between 60 and 160, 0 to 26 between 168 and 216, 0 to 45 right of 305. In a game for two the second player's bar covers rows
    32 to 46 between 60 and 160 too: at 120, +80 his whole head is behind it. **His crown keeps under row 55 wherever he sits or hangs, so +47 is
    the most a perch may have**, and 44 the most a move's `rise` (`krut-crown.test.js`).
  - Folded he covers 45 to his back and 27 ahead; the stone's top should be 28 to 38 wide. Draw the stone as dress behind the fighters.
- **On his type** (`wall-bosses.js`): `flies.highest: 140`, the row his talons go no higher than under blow after blow, and `flies.unseen: true`, he may come in from out of sight.
- **On his moves**: `hidesInTongue` (he is in the storm's tongue and not drawn), `lightsAt` (the tick his eyes light there), `tears` (it tears open), `lands` (dust in a ring), `onStone` (his soles are on it: shade and grit), and for a
  leg of his flight `near` with `above`: over the perch he is nearest to. `bolts.gusts` on a bird that startles: a gust sends it up too.
- **`niche`**: where he is stone at the end, `rise` the sill his feet stand on. In stone he is 82 tall and 94 wide, his palms on the cornice at
  about +75 over the sill. He is drawn in front of the wall for good, so the empty bay must stay the empty bay (no second Garuda drawn over it),
  and nothing of the front plane may cover him. He walks there from the screen's middle, so keep the floor between without steps over 8,
  and goes up onto the sill with one beat of his wings, 160 wide: a sill of 20 to 40 reads well.
- **`shelters`**: the stones of the pediment and the drums, from edge to edge. A hero within 38 px of one, on the side away from where he
  comes from, is out of his swoop (he lifts over the stone) **and** out of his gale, whichever way it blows. So `wind.cover` needs no spans
  for them. **Not out of a devil or a feather**, so the first storm's words promise only the stone or a jump from him, when his eyes light (`shelter` in `data/hints.js`), and as he passes over one who shelters, his gust
  breaks on the stone's far face: sand up over it and back from its foot, and chips (`sim/fx/split-sand.js`). For the gale's own picture and the storm see the wind's section.
- **The storm's ends** are the wind builder's `storm: { left, right }`: under half health he goes in and comes out through them. His eyes show
  30 px inside the edge at +57: that spot must be under the dust (64 or more wide) and clear of the HUD, and it is. A zone that gives no
  `storm` shows no eyes: his shadow runs the floor ahead of him there instead.
- **The floor**: his swoop, his shadow and his feathers follow the ground's own height, decks are left out. Level from about 24 to 264 is what
  the fight was tuned on; he lifts over a step of up to 16 as he comes to it, and a taller one jerks him. The corners are no refuge: his
  pass, his fan and his ranks reach a hero at both edges, so leave nothing there one could stand on out of it. His shadow lies 4 rows down the floor, so the kit's lip should be at least 14 rows deep there.
- **What he leaves**: one feather on the paving 44 px from his niche toward the middle, drawn by the game. Do not dress one.
- Nothing solid of the zone may stand where the hero must run in the Storm of Feathers: its marks come every 48 px, each rank about half a
  step from the last, over the whole width of the screen.

To try the fight without this road's court: `test/support/krut-court.js` lays a court out in memory (`openCourt()` gives its mission index).

## Wind, storm, dust, light and sound

Rows are screen rows (the road's walk line is 184), offsets are from the zone's left wall. **Each zone's
`-air.js` holds an air that was looked at: start from it, and move numbers, not kinds.** Haze and low dust are not laid on this road: dust comes with
feet, hoofs, wheels, wings, gusts and the storm.

### In a zone's spec

- **`wind`**: `wind: { strength: -0.35, period: 540, gust: 110, warn: 70, above: 40, sound: 'sandGust', cover: [[874, 922]] }`
  - a `strength` below nothing blows left, that many px a tick for `gust` ticks: -0.35 over 110 ticks is 38 px;
  - `above`: only those whose feet are 40 or more over the road are pushed, so a tunnel under a windy walk is calm;
  - `sound`: heard once as the warning starts;
  - `cover`: out of the wind, `[from, to]`. The dust of the gust thins out there too, so a cover shows itself. Under 60 px it does not go away altogether;
  - with `sparesFooting: true` nobody is lifted up a wall or blown off a deck over a lake, and a posted raider stands fast (a boss's gale does so by itself); **any gap, notch or cliff on the walk takes him**.
- **`wind` of the boss's zone**: `wind: { strength: 0, cover: [[24, 58]] }`: no gusts of its own, but its covers shelter from Krut's gale. Not needed for his
  `shelters`: those shelter by themselves.
- **`storm`**: `storm: { left: 64, right: 84 }`: the boss's zone: how many px of each end the dust front covers, from half his health on. At the floor its tongues reach
  some 60 further in: 64 and 84 leave the middle of the paving clear, 90 and 120 do not. Needs `STORM_FRONT` in the scene's air.
- **`ambience`**: `ambience: { dryWind: 0.6 }` or `{ dryWind: [[0, 0.3], [900, 1]] }`: a dry wind under everything, 0 to 1; it rises by itself with every gust and gale, and is silent in a
  pause. Also Phnom Da's `rain`, `water`, `cave` (hum and drips), and `thunder` (the `period` of a `cloudFlash`). Here: road 0.25, baray 0.4, wall 0.7,
  galleries `{ cave: 0.35, dryWind: 0.2 }`, moat 0.4 with `water: 0.3`, court 1. (`wind` in an `ambience` is another road's, wet and high.)
- **`fallingPlanks`**: `fallingPlanks: [[488, 80, 48, 'slab']]`: the second value is the rise over the road, the fourth a look: `'slab'` is the galleries' roof stone, 31 deep, in ribs of 16, so make it 32, 48 or 64
  wide, and `'slabB'` the same stone cracked another way: use it for the second one in sight of the first. Left out: the rope bridge.

### In a scene's `ambient` (from `src/data/backdrops/preah-khan-weather.js`)

The backdrop has the pictures already (`PREAH_KHAN_FX`, and the court `STORM_FX`).

| Helper                                              | Example                                             | Says                                                                                                                                                                                                                                                                                                                       |
| --------------------------------------------------- | --------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `DUST_TELL`                                         | `DUST_TELL`                                         | bits of straw off a cover as its raider gathers himself, and our own burst of dust as he leaps; `part: 'straw'` keeps the air from drawing a man in a hat over it. Every zone with a hiding raider                                                                                                                         |
| `windStreaks({ count, speed, color, top, bottom })` | `windStreaks({ speed: 3.4, top: 46, bottom: 118 })` | wind seen all the time behind the fighters, thin; more of them come and go by themselves. In the court `color: 'stormStreaks'`                                                                                                                                                                                             |
| `hoppingSand(floor, { count, speed })`              | `hoppingSand(112, { count: 30, speed: 1.6 })`       | whole-pixel grains that hop along the ground of their own column (`ambient/hopping-sand.js`): none at a step, on water, or where the ground lies over 20 px from the row. Left out, 26 of them                                                                                                                             |
| `gust(rows)`                                        | `gust([40, 116])`                                   | the picture of a gust or a gale, all of it told by the sim: painted dust rolls in along **the footing the wind blows over** (with `above`, the lowest deck, roof or ground up there), down into notches and out over a wall's end, and sand flies between the rows. **The court needs it too, or Krut's gale is not seen** |
| `blownLeaves({ count, speed, color })`              | `blownLeaves({ color: 'redLeaves' })`               | `dark: [[from, to]]`: the spans where the walls lie in the dark, and the leaves before them                                                                                                                                                                                                                                |
| `STORM_FRONT`                                       | `STORM_FRONT`                                       | the court only: the two banks, his shade and his eyes in them, and a burst of dust where anybody goes through                                                                                                                                                                                                              |

- **`bends: 4`** on a `windWisps` air (`windStreaks` has it): each wisp is a thread that bends up to so many times as it goes, never a level bar.
- **`burst`, `burstFrames`, `burstTicks`, `burstFoot`** on a `hideTell` air (`DUST_TELL` has them): the pictures `<burst>-0` on, how many, how long they play, and how many of their rows lie below the cover's top (8 if left out).
- **`onWater: true`** on a `glints` air: a flash is a level stroke that draws apart in two, no cross. For still water.
- **`grains: true`** on `pkFall`: sand runs down beside those who fall in eight threads of whole grains, in the theme's `ride.dust` and `ride.dustShade` (`render/ride/fall-grains.js`). Left out, the older rides' dust.
- **`strokeAt: 29`** on a move of Krut's: the tick a single wing comes down on; its bow of wind and the dust it drives along the floor start there (`render/fighters/wing-gusts.js`, `wing-light.js`).
- **Where two zones meet** their airs end on a straight line unless the scene has `airBlend: 160`. All but the wall's (a ride follows it) have it: keep it.
- For the court from half his health on, `phaseTwo: [windStreaks({ count: 40, speed: 6, color: 'stormStreaks', bottom: 170 })]` in the scene (a list of its own beside `ambient`),
  and `afterBoss: [...]` once he is calm.

### Lights (from `src/data/backdrops/preah-khan-glow.js`)

`glow([...lights], { plane: 'front', dim: 1 })` makes one effect of a list. Light is added on: over pale sand under the open sky
use `dim: 0.4`, under a roof 1. Behind the tiles: `plane: 'back'`. `floor` is the row of the walk line under the light. A light keeps its strength
over a soft zone edge.

| Helper                                 | Example                                                         | Says                                                                                                                                 |
| -------------------------------------- | --------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------ |
| `sunGlow(x, row, { alpha, parallax })` | `glow([sunGlow(186, 112, { alpha: 0.08 })], { plane: 'back' })` | round the sun of the plate; it moves and fades with the plate. Its place is in the zone's `-air.js`: a plate laid elsewhere moves it |
| `candle(x, floor, high)`               | `candle(420, 184, 6)`                                           | the light only: the thing itself is a dress piece. `high`: the flame over the floor                                                  |
| `pool(x, floor, { name })`             | `pool(222, 184)`                                                | light that lies on a floor: `pool-amber`, `pool-ember`                                                                               |
| `furnace(x, floor, high)`              | `glow([furnace(706, 184)])`                                     | the mouth's breath and the coals on the ground                                                                                       |
| `flames([...lights])`                  | `...flames([candle(420, 184)])`                                 | an effect of its own: most of the light on the wall and the floor, a little of it on whoever passes                                  |
| `risingSparks([[x, row]])`             | `risingSparks([[706, 164]])`                                    | an effect of its own, not for `glow`                                                                                                 |

Two more effects for an `ambient` list, written out whole (`preah-khan-gallery-air.js`, `-drift.js`):

- `{ kind: 'beamMotes', plane, slope, beams: [{ x, width, top, bottom, count }], ride: false }`: gold dust, a pixel each, only inside a leaning beam that is itself a picture. `x` is the beam's
  left side at row 0 and `slope` how far it goes a row. The theme needs `beamMote: [bright, dim]`.
- `fromSlabs: true` of a `trickle`: what is over each of its spots is a falling plank; once that shakes loose and goes the grit runs out, and only its heap stays. The galleries' grit has it, no older road.
- `{ kind: 'trickle', sifts: 'sand', plane, color: 'sandDrift', emitters, … }`: sand that runs off a ledge in spells, single grains that spread and speed up as they fall (`ambient/grain-fall.js`). Without `sifts` it is the
  older thin stream; with `drops: true`, water.

### Colours

`src/art/painted-themes/preah-khan.js`. Kits: `shade: 'pkRoad', backTone: 'pkRoadBack'` and the same for `Bed`, `Wall`, `Gallery`, `Court`.
A scene's `grade` washes the finished picture: `{ multiply: ['barayWash', 0.14], sun: ['baraySun', 0.08], sunAt: 93 }`, the baray's. The road, the wall, the
galleries and the moat have none, as their light is painted; the court has one from half his health on (`phaseTwo`) and one after him. **`sunAt`**: the row the
sun's own light is round about. Without it the light is laid in bands, whose edges show as straight lines on our flat skies.

`clearsAtBow: true` in a grade's `phaseTwo` lets it go as the boss bows to be calmed; left out, it stays for as long as he is on the road.

A zone's `lights` take their colours from `lights` of the theme. No zone tints its raiders, so the theme has no `tints`. **A `wash` of `shade` over open sky shows its straight edges**: keep it to spots with a wall behind them.
**What lies in shallow water** is a light of `kind: 'glow'`, not dress: the pools are drawn over the dress, and a `glow` piece over the pools and behind the fighters
(`ON_WATER` in `23-preah-khan-gallery-lights.js`). Its picture brings its own waterline; a piece with `frames` and `period` plays them, each such light on a beat of its own.
**`{ bare: true }`** last in a block (`[from, to, top, underside, { solid: true, bare: true }]`) or in a hollow (`[from, to, underside, floor, { bare: true }]`) is for stone the zone draws in a picture
of its own: a bare block stops heads and holds what hangs, and is not drawn; under a bare hollow the strip kit hangs no stones.
**`{ paintedUnder: true }`** last in a block: the kit draws it, coping and all, but hangs nothing under it, for a mass whose underside lies in a picture (`WALL_BLOCKS` in `23-preah-khan-wall-ground.js`).

### For code

- `raiseGale(game, boss, { gale: { strength: 0.4, ticks: 180, warn: 46 } })`, `calmGale(game)` (`src/sim/stage/gale.js`): blows the way he faces; ends with him.
- `callStorm(game, boss, { storm: { ticks: 430, sides: ['left', 'right'] } })`, `stormOver(game, x)` (`'left'`, `'right'` or `null`), `showEyes(game, { x, y, ticks })`
  (`src/sim/bosses/storm-front.js`). `game.storm` is how far each end is in, in px. Where a zone has no `storm` each end is 96.
- `windState(game)`: `{ phase, strength, share, age, since, side }`; the gale is in it. `isCalmAt(game, { x, y }, side)`: out of a wind that goes that way.
- An air effect lies over every layer. A dust devil that must pass behind palms or a temple goes on its layer instead: `devils: [{ size, y, camera: [from, to], screen: [from, to] }]`
  (`far-devils.js`): it rises, turns and sinks there while the camera crosses those offsets. Crowns in the wind are a layer's `flow: { name, x, y, frames, period }`.
- The air's kinds of this road: `windWisps`, `gustBank`, `sandGust`, and `fogTide` with `storm: true`. An effect with `lit: true` is added straight onto the picture (all `glow`s are).
  `windCurl` stays Preah Vihear's.

### Sounds: `game.io.sfx('<name>')`

| Name        | Lasts | For                                                                      |
| ----------- | ----- | ------------------------------------------------------------------------ |
| `trumpet`   | 1.1 s | the elephant as it sets out, and at the mooring                          |
| `bell`      | 0.9 s | its bell, the ferry's; two strokes                                       |
| `oxCart`    | 1.1 s | a cart coming on: wheels, a dry axle. Once as it comes, not in a loop    |
| `dustBurst` | 0.4 s | a body off the deck onto the dry bed, a roof landing, a raider's leap    |
| `wingBeat`  | 0.4 s | one beat of Krut's wings                                                 |
| `sandGust`  | 3.1 s | a gust: swells over the warning, leans, lets go. The `sound` of a `wind` |
