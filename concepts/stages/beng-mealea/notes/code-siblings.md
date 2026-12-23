# What the sibling missions are adding to the engine, and what Beng Mealea can take from it

Surveyed 2026-12-22 about 09:00, read only. `G/` = `apps/web/games/steel-and-dust-2/`. "Base" =
commit `745beed1`, the same HEAD all four worktrees stand on. Everything below is **uncommitted** in
the siblings and still changing. Read their files again before you copy one.

| Short | Mission                    | Worktree (read only)                                                                             | Branch                                  | State                                                                                                                       |
| ----- | -------------------------- | ------------------------------------------------------------------------------------------------ | --------------------------------------- | --------------------------------------------------------------------------------------------------------------------------- |
| PD    | 21 Phnom Da                | `~/Documents/workspace/personal/fighting-games/.claude/worktrees/vigilant-bardeen-a18cf5`        | `claude/phnom-da-9a7b6e`                | 194 files changed (+2399/−564), about 530 new non-image files; whole mission plays                                          |
| SPK   | 22 Sambor Prei Kuk         | `~/Documents/workspace/personal/fighting-games/.claude/worktrees/dreamy-khayyam-9f7b41`          | `claude/sambor-prei-kuk-c25080`         | 172 files changed (+1994/−379), about 400 new non-image files; whole mission wired                                          |
| PK    | 23 Preah Khan Kampong Svay | `~/Documents/workspace/personal/fighting-games/.claude/worktrees/preah-khan-kampong-svay-ac5eb2` | `claude/preah-khan-kampong-svay-ac5eb2` | **no game code yet**: only notes under `concepts/stages/preah-khan-kampong-svay/build/`, `chatgpt/prompts.md` and 3 scripts |

Other notes worth reading:

- PD's guides from 00:12 (some are older than the code):
  `~/Library/Application Support/Claude/side-session-notes/local_3676a18b-6083-4a36-bbce-30aa6f02f5e3/phnom-da/engine-parts.md`
  and `.../phnom-da/guides/made-{crossings,flood,raiders,rides,tile-engine,air-engine,wiring,yeak}.md`.
- SPK: `dreamy-khayyam-9f7b41/concepts/stages/sambor-prei-kuk/notes/` (`BUILD-SPEC.md`,
  `engine-{rides,hazards,enemies,scenery,terrain}.md`, `tests-and-tools.md`, `for-phnom-da.md`).
- PK: `preah-khan-kampong-svay-ac5eb2/concepts/stages/preah-khan-kampong-svay/build/understand/{rides,spec-format,enemies-flow,art-runtime}.md`.

---

## 1. Mission number, announcer clips, entry door: how each sibling does it

The game numbers a mission by its **index** in `MISSION_SPECS` (`G/src/data/missions/index.js`).
Banner, health scaling (`bossHpOn(game.missionIndex, …)`) and announcer clips all come from it.
`src/audio/announcer.js` asks for `assets/audio/announcer/mission-NN-start.mp3` and
`-complete.mp3`, with NN = index + 1. A missing clip is silent.
`test/unit/data/announcer-calls.test.js` wants exactly two clips for each mission, each 4 to 60 KB.

| What                     | PD                                                                                                                                                                                             | SPK                                                                                                                                                                                  | PK (plans only)                                                            |
| ------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | -------------------------------------------------------------------------- |
| Spec file prefix         | `21-phnom-da*.js`                                                                                                                                                                              | `22-sambor-prei-kuk*.js` (the plan's number)                                                                                                                                         | will be `23-…`                                                             |
| Theme / const            | `phnomDa` / `PHNOM_DA`                                                                                                                                                                         | `samborPreiKuk` / `SAMBOR_PREI_KUK`                                                                                                                                                  | `preahKhan` (notes)                                                        |
| Place in `MISSION_SPECS` | appended after `BANTEAY_SREI`: **index 20**                                                                                                                                                    | appended after `BANTEAY_SREI`: **index 20** too                                                                                                                                      | will append: index 20 on its own branch                                    |
| Announcer                | adds `mission-21-start.mp3` and `mission-21-complete.mp3` (macOS `say` stand-ins), and re-voices `mission-20-complete.mp3` without "All clear!"                                                | **the same three files, byte for byte** (copied stand-ins). Its notes: after the merge, voice SPK again as 22 `last` and PD's 21 `more`                                              | plans `mission-23-*`                                                       |
| How tests find it        | `MISSIONS.at(-1).boss === 'yeak'` and the whole `at(-9)…at(-1)` boss list shifted; the ambush list uses `'Phnom Da'`; the tour autopilot test walks "mission 20 by index"                      | `MISSIONS.slice(BAYON + 1).map((m) => m.boss)` ends `…'pheh', 'singha'`; finds by name ("Sambor Prei Kuk longest"); its notes say use `MISSIONS.findIndex((one) => one.theme === …)` | same advice: find by theme, never write the number                         |
| `entry` (start door)     | `entry: 'banteaySreiDoorOut', entryInMist: true`, which becomes `banteaySreiDoorMistOut` (new PNG `assets/sprites/props/doors/banteay-srei-out-mist.png`, alias in `src/data/door-sprites.js`) | `entry: 'banteaySreiDoorOut'` with no light key. Notes: change it to `phnomDaDoorOut` after the merge                                                                                | `banteaySreiDoorOut` now, then `samborPreiKukDoorOut`                      |
| `endWall` (own door)     | `phnomDaDoor` (width 242, feetY 296, opening `[70, 176, 89, 247]`, steps `[1, 50]`, shownPast 143)                                                                                             | `samborPreiKukDoor` (width 276, feetY 230, opening `[97, 87, 118, 167]`, steps `[0, 63]`, shownPast 30)                                                                              | `pk-door-end`, a stone rest house; its key in `doors.js` is not chosen yet |
| `game.json` / counts     | `"missions": 21`, "twenty-one", "twenty-nine kinds of raiders"                                                                                                                                 | the same numbers, with a different sentence                                                                                                                                          | —                                                                          |

**What Beng Mealea should do.** In the merged game order is BS 20, PD 21, SPK 22, PK 23, BM 24, so BM
is **index 23, clips `mission-24-*`**. (`plan.md` says "Mission 23": it is one low, as PK's plan
was.)

- On this branch alone BM is appended at index 20, like the others.
- Name the files `24-beng-mealea*.js`. Never write 20, 21 or 24 in code or tests: use
  `MISSIONS.findIndex(({ theme }) => theme === 'bengMealea')`, or the name.
- Entry: `missions.test.js:129-138` wants `entry === <previous mission's endWall>Out`. So it must be
  `banteaySreiDoorOut` on this branch, and the PK door + `Out` after the merges. The light key
  (`entryAtDawn`, `entryInMist`, …, in `src/data/missions/props-layout.js:10-15`) swaps the name to
  `<door><Light>Out`. That needs a tinted PNG and an alias in `door-sprites.js`: nothing tints a door
  in code. A "morning green-gold" light is a new `ENTRY_LIGHTS` key.

---

## 2. Phnom Da's new engine parts

### 2.1 The rope ferry (**the base for BM's raft crossing**)

A ferry is still the base lake zone (`lake: [from, to]`, a convoy of `boats`, `piers`). PD adds
optional fields to boat kinds and landings, and draws the rope in code.

`G/src/data/boats.js` (PD), new **optional** fields on `BOAT_KINDS`:

```js
pdFerry: {
  file: 'pd-ferry-roofed.png', width: 112, deckLeft: 6, topY: 58,
  speed: 1,            // px a tick, in place of BOAT.speed 0.65 (read by paceOf in boat-motion.js)
  calm: true,          // no bow spray (throwsSpray in render/scene/boats-under-way.js)
  ropeAt: [62, 12],    // the rope wheel, in sprite px
  lights: [[54, 21]],  // halo lamps on the sprite (drawBoatLights in boat-lanes.js)
  roofs: [[66, 46, 40]], // [from the deck's left, width, rise]: a second deck that sails with it
  carriesAir: true,    // a body jumping over it moves with it (boat-motion.js inItsAir)
  rope: { hang: 720, most: 90 }, // heavy rope: sag = min(span²/hang, most); left out, sag = 0.5·√span
},
pdPunt: { file: 'pd-punt.png', width: 88, deckLeft: 10, topY: 3, poled: true },
pdLongboat: { file: 'pd-longboat.png', width: 96, deckLeft: 17, topY: 30, crew: 2, poled: true },
pdPuntWreck: { … }, pdLongboatWreck: { … },
export const wreckOf = (kind) => `${kind}Wreck`;   // a sinking raider boat is drawn as `<kind>Wreck`
```

- `G/src/render/scene/ferry-rope.js`: `drawFerryRope(painter, { boats, landings, cameraX, tick })`.
  - It finds the convoy boat (`isConvoy` = no `raiders`) whose kind has `ropeAt`.
  - It collects the landings whose `LAKE_SPRITES[kind].ropeAt` is set, plus the boat's wheel.
  - It sorts these posts by x and draws one sagging stretch between each pair: **near post → raft
    wheel → far post**. That is BM's "one line through three pulleys".
  - While the boat is hauled the rope trembles: `sin(tick / 11) * 0.8`.
  - Colours: `LAKE_COLORS.ropeLight/rope/ropeEdge` (PD added them in `src/art/lake-colors.js`).
    They are global, so a BM rope of its own colour needs a per-kind colour field (an extension).
  - Called from `render/scene/boat-lanes.js`. `drawBoatLanes` now also takes `landings` and `halo`.
- `G/src/data/crossing-sprites.js`, `CROSSING_SPRITES`, spread into `LAKE_SPRITES` by
  `lake-sprites.js`. The fields a landing can have:

```js
pdStageNear: { file, frameWidth: 109, frameHeight: 100, anchorX: 108, anchorY: 68,
               lights: [[78, 33]], ropeAt: [99, 19] },        // anchorX = column on the lake's edge
pdStageFar:  { …, frames: 4, period: 7, anchorX: 0, anchorY: 68, lights: [[90, 47]], ropeAt: [6, 19] },
pdDrift:     { file: 'pd-drift.png', frameWidth: 72, frameHeight: 34, frames: 4, anchorX: 36,
               anchorY: 27, draught: 18 },                   // what floats down; `draught` sets how low it rides
```

`render/scene/landings.js` now plays a landing's `frames` every `period` ticks (`frameNow`).

- `G/src/data/lake-washes.js`: a zone `wash: 'clear' | 'silt'` picks the names of the wake, spray,
  fish, egret, splash and foam sprites. `silt` is `opaque`: hulls are cut at the waterline.
  API: `washNamed(wash)`, `washOf(terrain.water)`.
- `sim/hazards/raider-boats.js` (PD): a zone `raiderBoat: 'kind'` or `['fromBehind', 'fromAhead']`
  (`raiderKind`).
  - `crew` (default 1): the next raider due in from that side boards a boat that is still coming in
    (`boatWithRoom`).
  - `poled`: the boat keeps inside the lake's ends instead of running up onto a landing (`berthX`).
    It closes up into empty berths (`closeUp`) and waits while anybody stands on it (`keptBy`).
  - **There is no poling animation**: the sprite is still, and the raider is a normal fighter
    standing on it.
- `sim/hazards/boat-motion.js` (PD): `carries(boat, fighter)` covers the deck, a `roofs` deck, or the
  air over a `carriesAir` boat. `paceOf` reads the kind's `speed`.
- `sim/hazards/drift-logs.js` and `lake-raid.js` (PD): a zone may say
  `drift: { sheet: 'pdDrift', frames: [0, 1, 3], first: 230, every: 200 }`
  (ticks; base `DRIFT_LOG` has `first` 300 and `every` 520). Each drift takes the next frame. None
  starts where the far landing stands. `drift: true` is still the plain log.
- `data/missions/lakes.js` (PD): the lake span carries `wash` and `egrets`. `render/scene/lake-life.js`
  thins the egret flock out within `egrets` w of the lake, so they no longer fly over every zone of
  the road.
- `data/missions/layout.js` (PD): `KEPT = ['dust', 'ambience', 'raiderBoat']` are copied onto the
  laid-out zone as written.

How a spec uses it (`G/src/data/missions/specs/21-phnom-da-canal.js`):

```js
const { at, floors } = gridOf(8); // specs/21-phnom-da-grid.js: at(block) = block*16 + pad
const LAKE = [at(6), at(68)];
export const OLD_CANAL = {
  label: 'The Old Canal',
  scene: 'canal',
  screens: 3,
  tiles: 'pd-fields',
  ground: floors({ from: 32, to: 1152 }, [
    [-17, 48],
    [-11, 32],
    [-7, 16],
    [-3, 0],
  ]),
  lake: LAKE,
  wash: 'silt',
  egrets: 240,
  flood: { levels: [-12, -12, -12, -12], look: 'canal' }, // PD draws its canal water with the flood; BM need not
  hollows: [
    [at(0), LAKE[0], 0],
    [LAKE[1], at(75), 0],
  ], // no ground drawn under the two stage pictures
  piers: ['pdStageNear', 'pdStageFar'],
  boats: ['pdFerry'],
  raiderBoat: ['pdPunt', 'pdLongboat'],
  drift: { sheet: 'pdDrift', frames: [0, 1, 3], first: 230, every: 200 },
  dress: CANAL_DRESS,
  waves: [
    { ...boatIn(['poler', 'poler']), at: 150 },
    { ...boatIn(['diver', 'sling']), at: 430 },
    { ...boatIn(['assassin', 'oarsman', 'knife']), at: 500 },
  ],
};
```

- Tests to copy: `test/unit/render/scene/ferry-rope.test.js`, `test/unit/sim/raider-boats.test.js`,
  `test/unit/sim/boat-roofs.test.js`, `test/unit/data/lake-washes.test.js`,
  `test/integration/sim/phnom-da-crossings.test.js`.
- PD's own list of weak points: the ferry does not bob (the feet are fixed to the deck row), the
  stage and gong are silent, and two players on the ferry were never tried.

### 2.2 Planks that fall one after another: a bridge (`fallingPlanks` raised form)

- `G/src/data/missions/planks-layout.js`, `layoutFallingPlanks(zoneSpecs, zones, terrain)`. It is
  called from `hazards-layout.js`, which no longer lays the planks itself. The two forms:
  - a **number** is the base form: the middle of a gap, with the deck flush with the bank on its
    left (`groundAt(x - 33)`);
  - **`[middle, rise]`** is new: at `GROUND_Y - rise`, an **absolute rise**. Raised planks that lie
    end to end (64 w apart, same y) are one bridge, and each gets a `place` 0, 1, 2…
- `G/src/sim/hazards/bridge-planks.js`, `pulledDown(planks, plank)`. A place gives way when **any later
  place is no longer whole** (the place he jumped over goes with the one he lands on), or when **the
  place before it is falling or gone**. So once one place goes, the rest of the bridge follows it, one
  after another.
  - `splashDown` drops the boards into the flood or the gap's water.
  - `waterRowUnder(terrain, x)` gives the row of that water.
- `sim/hazards/falling-planks.js` (PD): `createFallingPlanks` keeps `place`, and `updateFallingPlanks`
  starts a plank shaking when `standsOn || pulledDown`. In base only a **hero** sets a plank off
  (`standsOn` checks `side === 'player'`), and that is unchanged.
- `G/src/render/scene/bridge-places.js`, `drawBridgePlace`: used when the planks' sprite has `places`
  (`LAKE_SPRITES.pdBridge.places = 4`, 32 frames = 8 per place: whole, slack, 3 falling, 3 hanging
  rope ends). A sprite without `places` draws as base, 3 frames (whole, shaking, falling), by
  `lake-props.js`.
- `moats.js` (PD): `gullies: [[from, to, 'pool', 'onward']]`. Whoever falls in always comes out on the
  far bank.
- Use in a spec (`21-phnom-da-bridge.js`):
  `fallingPlanks: [[-224, 48], [-160, 48], [-96, 48], [-32, 48]]`.

### 2.3 Hollow ground: overhangs, tunnels, arches (`hollows`, `hollow-shapes.js`)

**This file is identical in PD and SPK**, and so are `tile-layout.js` and the whole strip drawer
(SPK copied them byte for byte).

- `G/src/data/missions/tile-layout.js`: the zone field `hollows: [[from, to, undersideRise, floorRise?]]`.
  - The ground is drawn only down to the underside, with air below. Fighters still find the ground
    solid all the way down.
  - With no 4th number the ground closes again at rise −56, under the screen.
  - Laid out as `{ from, to, bottom: GROUND_Y - rise, floor: GROUND_Y - floorRise }` in
    `zone.tiles.hollows`.
- `G/src/data/missions/hollow-shapes.js`, `archOf(from, to, { spring, crown, floor })`: one hollow a
  block wide for each block, with undersides that rise in 8 w steps from `spring` to `crown` like a
  vault. Use: `hollows: [...archOf(at(29), at(36), { spring: 16, crown: 40 })]`.
- Rules (`made-tile-engine.md`):
  - A walked lower way is always **ground**; the upper way is a deck on `blocks` over it:
    `platforms: [{ at, width, top: 64, kind: 'tile', bare: true, roof: true }]`,
    `blocks: [[a, b, 64, 48]]`.
  - The other way round, hollow upper ground with a walked floor inside it, is impossible.
  - Leave one 16 w column between two hollows and it is drawn as a post.
  - A dress piece `'hang'` hangs from the lowest underside there, a hollow's included.
  - An underside at the walk line takes away the ground's picture entirely (used for landing stages).
- Check: `test/unit/data/hollow-rules.test.js` (identical in both) runs on **every mission that has
  hollows**. It reports: `off the grid`, `a hollow takes the walk line away`, `a wall looks open`,
  `stone at body height`, `a head goes through a roof`, `a ceiling lies under a deck jumped up to`.
  - SPK had 38 cases on 2026-12-22 08:30 (`notes/failing.md`).
  - BM's specs will be held to it the moment they use `hollows`.
- Tour editor (`dev/tour/src/editor/object-kinds.js`, PD): a "Hollow" pick.

### 2.4 The strip tile kit (identical in both)

These files are the same in PD and SPK:

- `G/src/render/tiles/`: `strip-stretch.js`, `strip-ground.js`, `strip-rims.js`, `strip-cells.js`,
  `strip-fringe.js`, `strip-depth.js`, `strip-joins.js`, `strip-looks.js`, `strip-neighbours.js`,
  `strip-backs.js`, `strip-back-shade.js`, `strip-older.js`, `stretch-canvas.js`, `stretch-shading.js`;
- the changed `auto-*.js`, `stretch-*.js`, `tile-*.js` and `wall-holes.js` (only an import moved);
- `G/src/render/ride/strip-seam.js`: a strip kit's ground goes on past a ride's cut, laid once.

A kit entry (PD `data/backdrops/phnom-da-kits.js`):

```js
{ name: 'pd-cut', autotile: true, strip: true, fringe: true, depthShade: 1, depthMax: 0.34,
  shade: 'pdCut', backTone: 'pdCutBack', backShade: 0.42 }
// theme ground.kitShades needs both 'pdCut' and 'pdCutBack'
```

The pictures are in the backdrop folder:

| File                | Size                                 | Notes                                                                                                       |
| ------------------- | ------------------------------------ | ----------------------------------------------------------------------------------------------------------- |
| `kit-<name>.png`    | 128 × 176                            | the `AUTO_CELLS` atlas (`render/tiles/auto-cells.js`); walk line = row 0 of atlas row 1 (`t`); row 3 opaque |
| `fill-<name>.png`   | any multiple of 16 each way, opaque  | laid in world pixels                                                                                        |
| `fringe-<name>.png` | a multiple of 16 wide, up to 48 tall | top row hangs 5 over the underside                                                                          |

Held by `test/unit/data/strip-kits.test.js` (PD; it imports `phnom-da-kits.js`).

**SPK extra, not in PD: `mat: true`** (`src/render/tiles/strip-mats.js`, `runCellOf`).
`mat-<name>.png` is 96 rows tall and a multiple of 16 wide (256 or more):

| Row | Holds                         |
| --- | ----------------------------- |
| 0   | lips                          |
| 1   | tops `t`                      |
| 2   | undersides `b`                |
| 3   | `capM`                        |
| 4   | `halfM` (upper 8 rows)        |
| 5   | 8 cells of `l`, then 8 of `r` |

These long runs stop a stone repeating every 64 px. The flag changes `strip-looks.js`,
`strip-rims.js` and `tile-kits.js`, and those **differ between PD and SPK** (diff in
`for-phnom-da.md` §1).

SPK also fixed `auto-pieces.js`: a half-block tread beside a wall now takes the side cell. That
touches every autotile kit.

**For BM.** The plan's sheet maps onto these parts:

| Plan's part             | Strip-kit part                           |
| ----------------------- | ---------------------------------------- |
| A to D (the blocks)     | `kit-` atlas cells                       |
| centre of A             | `fill-`                                  |
| E, the top lip          | the atlas `lip` cells, or a `mat-` row 0 |
| F, the underside fringe | `fringe-`                                |

The plan says "cut into `tile-cells.js`, no engine change". That is the older 128 × 128 atlas. The
strip drawer is what gives F and the soft depth shading.

### 2.5 The rising flood, and wading (`flood`)

- Data: `G/src/data/flood.js` (`FLOOD`, `FLOAT`), `G/src/data/missions/floods.js`. Sim:
  `G/src/sim/hazards/flood{,-rise,-target,-shore,-decks,-drift,-waves}.js`, `drown.js`,
  `G/src/sim/stage/flood-level.js`. Drawing: `G/src/render/scene/flood/*.js` (10 files).
- A zone spec:

```js
flood: { levels: [-8, 8, 28, 40],   // rises: at the start, then after each wave (waves + 1); it never goes down
         floors, past, turned, floats, rushes, glints: 'glints', shade: 0.36, reeds, look }
platforms: [{ at, width: 48, top: 0, floats: 8, sinks: 45, kind: 'pdRaft' }]   // a deck that rides the water
```

The backdrop also needs `flood: true` (and `floodLooks` for `look`).

- **Wading** is in `sim/hazards/flood.js` `wade()`: `fighter.x -= vx * (1 - pace)`.
  - Depth up to 4 (`ankle`) walks at 0.85; up to 12 (`wade`) at 0.67. Dash, ult and KO go free.
  - Deeper than 12: a raider is out ("Swept off!"), and a hero is carried to the nearest shore.
  - Feet stop at drowned ground (`terrain-motion.js` `sinksAt`).
  - Other code reads `floodLevelAt(game, x)`, `surfaceAt`, `depthAt`, `isDeep`.
- **Caveat for BM: a flood covers its whole zone.** `floodOf` spans from the middle of the road
  before the zone to the middle of the road after it (`spanOf`). `drawBefore`
  (`flood-sheets.js`) draws an opaque silt sheet **in front of the road** from the level row down to
  the bottom of the screen, across the whole span.
  - BM wants water 1 block deep in one 7-block stretch of the Passages (floor −16, level about −6).
    With PD's flood, every screen of the Passages would show 20+ rows of water in front of the
    ground's face.
  - The flood also needs about 60 PNGs in `<folder>/fx/`: `flood`, `flood-back`, `flood-surge`,
    `flood-lap`, `flood-near`, `glints`, `reeds`, `ring`, `rush`, `splash-l/-s`, `wade`, `wake` (4
    or 5 frames each), plus `flood-wet` and `flood-mirror`.
  - It costs 4 to 9 ms a frame on a slowed CPU.
- `flood-rules.test.js` checks every zone's levels: dry at each wave's start, no drowned stretch
  wider than a 64 px jump, rides dry.

### 2.6 The boss who wades, rises and yields (Yeak)

These are not hero wading:

- `G/src/render/fighters/wading.js` (`drawWaders`, `waterlineOf`, `standOf`): a boss whose type has
  `wades` is drawn cut off at the water line, behind the road.
- `G/src/sim/bosses/wading.js` (`turnTo`, a slow turn; `wadingFrame`).
- `sim/fighters/physics.js`: `def.wades` skips gravity and floors.
- `sim/bosses/rising.js`: `surfaces`, he comes up out of the water.
- `sim/bosses/yield.js` + `yield-frames.js`: **a boss end with no knock-out**. When `fighter.yielding`
  is set, `sim/fighters/state-update.js` runs `updateYielding` inside the KO state instead of
  removing him. He bows, wades to a `pedestal` (zone field `pedestal: { at, … }`) and turns to stone.
  That hook is the pattern for the Ap's end, where her light shrinks and drifts to the gate.
- `G/src/data/enemies/wading-sheet.js`, `render/fighters/water-off-him.js` (run-off, foam collar).
- `sim/combat/shelter.js`: a move with `sheltered: true` is stopped by a **terrain** stone higher than
  12 between the swinger and the target (`isSheltered`, `stoneInWay`). It reads the ground and decks,
  not props.

### 2.7 River raiders, among them the **Pole Raider** (`poler`)

`G/src/data/enemies/types/river-raiders.js`, moves in `G/src/data/enemies/moves/river-moves.js`,
atlases `G/src/data/enemies/atlas/{diver,poler,oarsman}.js`:

```js
poler: { name: 'Pole Raider', sprite: 'poler', hp: 42, speed: 0.8, range: 40, palette: 'slinger',
         weapon: 'hammer', attackMove: 'poleJab', lunge: true, lungeMove: 'poleVault',
         lungeChance: 0.03, airStrip: 'hop', guardPose: { … } },
poleJab:   defineMove({ frames: [22, 4, 26], damage: 8, hitbox: [6, -23, 33, 9], knockback: [3.2, 0], forward: 1.6 }),
poleVault: defineMove({ strip: 'vault', frames: [44, 6, 24], damage: 9, hitbox: [-10, -24, 28, 24],
                        knockback: [2.6, -2], knockdown: true, leapAt: 12, frameAt: [0, 5, 12, …, 66] }),
```

- The vault goes up the pole and over, and lands on the spot the hero stood on (marked red).
  `airStrip: 'hop'` takes him over every gap and step on his pole. 39 w is the longest raider reach.
- New optional type fields: `airStrip`, `lungeChance` (`brains/enemy/melee.js`), `dives`.
- `oarsman` has `shield: true`: light blows from the front stop on his blade. That is a model for the
  Thorn Bearer's hurdle.
- This is **BM's Pole Vaulter almost exactly**.
  - Use `'poler'` itself, which costs no sheet memory, or
    `vaulter: { ...RIVER_RAIDERS.poler, name: 'Pole Vaulter', sprite: 'vaulter' }` once its frames
    exist.
  - Enemy sheets have about 5 MB left of the 64 MB that
    `test/regression/bugs/enemy-sheet-memory.test.js` allows, shared with PD and SPK.
- `surfaceIn(kinds, spots)` in `data/missions/ambushes.js`, with `sim/hazards/lurkers.js` and
  `water-spots.js`: raiders who come up out of the water. Not needed by BM.

### 2.8 Rides that fight, and new ride-art fields

- `exit.fights: [{ at: 0.22, kinds: ['diver', 'diver'], from: 'water' | 'ledge', first: 'left' | 'right' }]`
  (`G/src/sim/stage/ride-fights.js`, `render/ride/ride-fight.js`).
  - At that share of the ride the lift stops with a jolt.
  - Raiders come over the deck's ends in turn: up out of the water, or level off a ledge 44 w out.
  - The ride goes on when none is left standing. Heroes fight all the way, held to the deck
    (`deckArena`).
  - The road's hazards ahead sleep (`step.js` `rideOn`).
  - `mission-enemies.js` counts `exit.fights` kinds as the mission's enemies.
- `exit.driftOver: [from, to]`: the shares of the ride between which he crosses the screen.
- New ride-art fields (render/ride):

| Field                       | Does                                                          |
| --------------------------- | ------------------------------------------------------------- |
| shaft layer `drifts: 1`     | keeps with the deck                                           |
| `join: true`                | over the zones and behind the heroes; hides a zone's cut line |
| `carrier.braced`            | the picture while the ride braces, e.g. a cover sagging       |
| `panned`                    | the zones turn with him                                       |
| `carryFronts: 'clear'`      |                                                               |
| `lotus: false`              | no lotus glow on a rope lift                                  |
| `daylight: '<ride colour>'` |                                                               |

`fade`, `during` and the counterweight (`render/ride/counterweight.js`) are **base**.

- Examples: `G/src/data/backdrops/phnom-da-hoist.js`, which has the hoist weight and its line passing
  at `parallax: 2`, the guide posts `repeat`, bats and stones `front`, and near lips at parallax
  1.3. Also `phnom-da-fall.js`:
  `carrier: { name: 'ride/cover', lit: 'ride/cover-wet', braced: 'ride/cover-sag', frames: [{ at: 1e-6, name: 'ride/cover-gone' }] }`,
  `hole`, `holeAlone`.
- Exits in a spec: `specs/21-phnom-da-exits.js` (`CUT_EXIT` fall, `CAVE_EXIT` lift with `fights`,
  `TERRACES_EXIT` lift).

### 2.9 Air and sound

- Ambient `loops` (`render/scene/ambient/loops.js`):
  `{ kind: 'loops', plane, loops: [{ frames, x, y | foot, width, height, period, phase, alpha, blend, flip, parallax, fall }] }`.
  These are animated fx pictures anywhere, **additive with `blend: 'lighter'`**, every name listed in
  the backdrop's `fx`.
- `swimmers` (an animal on water); `rain`/`rainSpan` `lean`/`feather`; `cloudFlash` `soft`/`sprite`;
  the `road` air plane (`render/scene/road-air.js`).
- Dress birds that take off: `{ ...animated(frames, 7), bolts: { near: 90 } }`
  (`render/tiles/tile-taking-off.js`, the same in both). They fly away from the hero once a run.
  Use it for BM's egrets ahead of the raft and the doves on the naga rail.
- Weather sound: zone `ambience: { rain, water, cave, thunder }`. Each is 0 to 1, or
  `[[offset, level], …]` for one that grows as he walks.
  - Code: `G/src/audio/live/weather.js` + `weather/{levels,voices,cues,bake,beds,paints}.js`, hooked
    in `src/audio/index.js`.
  - BM: moat `{ water: 0.35 }`, Passages `{ cave: 1, water: 0.2 }`.

---

## 3. Sambor Prei Kuk's new engine parts

### 3.1 The raft: two rafts on one rope, canoes

- `G/src/data/boats.js` (SPK). **The same idea as PD's, with different field names**:

```js
spRaft:      { file: 'sp-raft.png', width: 104, deckLeft: 15, topY: 19, quiet: true, wake: 'spWake' },
spBrickRaft: { …, topY: 25, quiet: true, wake: 'spWake' },
spCanoe:     { file: 'sp-canoe.png', width: 72, deckLeft: 10, topY: 17, wreck: 'spCanoeWreck',
               raceSpeed: 1.9, quiet: true, wake: 'spWake' },
```

- `quiet` means no spray (PD calls it `calm`).
- `wake` names the kind's own wake sprite (PD picks it by the zone's `wash`).
- `wreck` names the kind's wreck (PD uses `${kind}Wreck`).
- `raceSpeed` is a per-kind approach speed (PD has no such field).
- In `brains/enemy/leap.js` (SPK) a raider leaping onto a `quiet` deck aims ahead of it, where the
  deck will be (`slowDeck`, `catchUp`). Test: `test/unit/sim/raft-leaps.test.js`. Use it for BM's
  raiders who leap from the lone causeway length onto the moving raft.
- `sim/hazards/raider-boats.js` (SPK): a **different implementation** of `raiderBoat` (`boatOf(game)`,
  `raceSpeedOf`). It has no `crew`, no `poled` and no `[behind, ahead]` pair.
- Spec (`specs/22-sambor-prei-kuk-raft.js`): `lake: [88, 952]`,
  `piers: ['spStageNear', 'spStageFar']`, `boats: ['spBrickRaft', 'spRaft']`, `raiderBoat: 'spCanoe'`,
  waves all `boatIn`. Its sprites are in `G/src/data/sambor-lake-sprites.js` (`SAMBOR_LAKE_SPRITES`,
  spread into `LAKE_SPRITES`).
- **The rope is a painted scene layer** (engine-rides.md §3.4): `{ name: 'sp-ferry-rope', parallax: 1,
once: true, anchor: 'zone', shiftX: 96, offsetY: 140 }`. It is not code.
- Egrets: the backdrop field `lakeLife: { egret, fish, roams }` (`render/scene/lake-life.js`).
  `roams: false` keeps them to the lake. PD does the same job with the zone field `egrets: 240`.

### 3.2 `fallingPlanks: [at, raise, width]` (SPK)

- `hazards-layout.js` `planksAt`: `[offset, raise = 0, width]`. `raise` is **over the bank beside**
  the plank, not an absolute rise. `width` defaults to 64. When raised, the deck is `roof: true` so
  raiders leap up onto it.
- `falling-planks.js` reads `plank.platform.width`.
- `render/scene/lake-props.js` `drawBoards` tiles the 64 w frame across any width, clipped.
- There is no chain and no `place`: each plank falls on its own.

### 3.3 Topples (`topples`): a tower, tree or pier held up by timber shores

- Data and layout: `G/src/data/topples.js` (`TOPPLE`, `SHORE`, `TRUNK`, `TOPPLE_HIT`, `stuffOf`,
  `toppleProgress`, `toppleSpan`) and `G/src/data/missions/topples-layout.js`.
- Sim: `G/src/sim/hazards/topples.js`, `topple-crush.js`, `sim/fx/topple-fx.js`,
  `sim/brains/enemy/loiter.js` (a raider waits under what timbers hold up).
- Drawing and sound: `render/scene/topples.js`, `topple-art.js`, `topple-shores.js`, `last-fall.js`;
  `audio/live/topple-sounds.js`. Tour: `dev/tour/src/timeline/settle-topples.js`,
  `autopilot/shores.js`.
- Spec:
  `topples: [{ at, top, length, look: 'tree' | 'tower' | 'shell' | 'pier', deck, shores: [{ at }], direction }]`.
  The first shore knocked out makes it lean; the last brings it down along `length`. With a `deck`
  it becomes a floor (a bridge).
- For BM: nothing topples in the plan. The **shore** idea, "a post holds it up and a blow or a saw
  takes the post out", is the nearest thing to the Sawyer's post.

### 3.4 The Rope Hauler pulls a hazard down: the pattern for the Sawyer

- Type: `G/src/data/enemies/types/temple-raiders.js`
  `hauler: { …, tugMove: 'ropeTug', hook: { fist: {…}, bite: 9, line: 'rope', end: 'grapple' } }`.
- Brain: `G/src/sim/brains/enemy/tug.js`, `tryTug(game, raider, { playerDown })`. It is called first in
  `melee.js` `actsAtOnce` (SPK). When `looseBlockOver(game, raider)` finds a hanging `fallingBlocks`
  block over a hero, he starts his `tugMove` instead of fighting.
- Hazard: `G/src/sim/hazards/block-hook.js` (`hookBlock`, `flyUp`, `tugLoose`: it sets
  `block.state = 'warning'`).
- `fallingBlocks: [{ at, trigger, stays }]` may leave out `trigger` (it becomes `Infinity`); then
  only a Hauler brings the block down (`root-hazards-layout.js`, SPK).
- Other `melee.js` additions (SPK): `def.lungeRange`, `def.spacing`, `def.loiters`. PD added
  `def.lungeChance` to the **same line**.

### 3.5 Raiders at their posts from the start (`standing`)

`G/src/sim/stage/posts.js` (`manPosts`, `relievePosts`, `keepsPost`):

```js
waves: [{ kinds: ['knife', 'grunt'], at: col(25), standing: [['grunt', col(32.5)]] }]; // [kind, offset] or [kind, offset, raise]
```

- A posted raider stands on the top surface there, or the first one no higher than `raise`. He is
  placed before the zone comes into view and only turns to watch.
- He fights when his wave comes or when he is hit.
- `zones.js` leaves posted raiders out of "wave cleared". `mission-enemies.js` counts `standing`
  kinds.
- `brains/enemy/slinger.js` (SPK): `def.throwsDown`, how far below him a thrower still aims, so he
  can throw from wall tops.
- For BM: the Sawyer kneeling at his post, the slinger on the lone causeway length, and the slinger
  on the high deck.

### 3.6 `carriesOn` lifts (SPK)

`exit: { kind: 'lift', …, carriesOn: true }` (`data/missions/exits.js`, `render/ride/exits.js`
`isElsewhere`): the hoist that stops at the Gallery and goes on is the next zone's own, so it is not
drawn twice. BM does not need it.

### 3.7 Small things worth knowing

- `G/src/render/fighters/draw-order.js`, `drawOrder(fighters)`: depth order fallen raider < fallen
  hero < statue < raider < hero. It was moved out of `draw-fighters.js`.
- `G/src/data/missions/pair-layout.js`, `layoutPair({ plinths, rise, faces, perch }, left)`, with
  `sim/bosses/pair*.js` and `render/hud/pair-heads.js`: the two-lion boss. Not for BM.
- `G/src/sim/fx/rubble.js` + `G/src/render/fx/rubble-particles.js`:
  `throwLump(game, { x, y, vx, vy, debris })` throws a turning lump that bounces once and rests.
  `debris` names a 3-tone `FX_COLORS` entry, light first. Hooked into `MOVE_PARTICLE`
  (`sim/fx/update-effects.js`) and the particle draws (`render/fx/particles.js`).
  Use it for spans, roof and fences breaking.
- `G/src/render/scene/layer-laying.js`: scene layers may say `alpha`, `blend` (e.g. `'lighter'`) and
  `stirs`. That gives BM its additive mist, shafts and ghost-light plates.
- `render/scene/ambient/light-sprites.js` (SPK) adds `depth` (how deep the breathing goes),
  `sway: { reach, period }` and `stirs`. PD adds `flash` to the same file: a conflict.
  A light that gutters near the lure needs a game-driven alpha. `stirOf(stirs, game)` in
  `last-fall.js` is the pattern for that.
- `render/scene/ambient/sea-trails.js` (SPK): trails take `frames`, `period`, `blend`, `parallax` and
  `solid`; `near: [a, b]` is base. A sprite that crosses on a loop fits **the pale light seen from the
  roofs, drifting away inside a bay**.
- `timberProps: [{ at, stays, size }]`: the block stays as a step. `rootStrikes` take
  `wave`, `turned` and `sprite`.

---

## 4. Preah Khan (PK): no code, but its plans touch the same files

- `build/understand/rides.md`: its war elephant is a **lake convoy on dry land**
  (`lake: [96, 1440]`, `dry: true`, `raidedBy: 'oxcart'`, `boats: ['elephant']`, a raised deck),
  with crews on the carts.
  - Its ferry is another `lake` zone (`raft: { file: 'pk-raft.png', width: 96, … }`, with a per-kind
    `speed`).
  - It also plans `fallingPlanks` with a height.
- So PK will be the **third** branch to edit `boats.js`, `raider-boats.js`, `boat-motion.js`,
  `lakes.js` and `falling-planks.js`.
- Its end door (`pk-door-end`, a stone rest house) is BM's start door. Its key is not chosen yet,
  probably `preahKhanDoor`, which would make BM's entry `preahKhanDoorOut`.

---

## 5. What Beng Mealea needs, against what the siblings give

Verdicts: **reuse** = take the sibling's code as it is and write data; **extend** = take it and add
a small opt-in field or hook; **not covered** = new code (a base pattern is named where one exists).

| BM need                                                                                                                        | Verdict                               | Take                                                                                                                                                                                                                           | How, and the risks                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| ------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Rope ferry: **one** raft, 144 w deck, on a rope from the near stage's pulley through the raft's pulley to the far stage's drum | **reuse PD**                          | PD `ferry-rope.js`, `BOAT_KINDS` fields, landing `ropeAt`, `hollows` under the stages, `crossing-sprites.js` pattern                                                                                                           | `bmRaft: { file, width: 144, deckLeft, topY, speed: ~0.8, calm: true, ropeAt: [wheelX, wheelY], lights }`. Landings `bmStageNear` (anchorX = right edge on the water) and `bmStageFar` (anchorX 0), each with `ropeAt`, and `frames`/`period` if it plays. Zone: `lake`, `piers`, `boats: ['bmRaft']`, `hollows: [[0, lake[0], 0], [lake[1], end, 0]]`. **Not covered:** bobbing (the feet are fixed to the deck row); rope colours of BM's own (they are global `LAKE_COLORS`). SPK's other way: a painted rope layer |
| Raiders' **dugouts, poled, coming alongside** from the right, then both sides                                                  | **reuse PD, extend for poling art**   | PD `raiderBoat`, `poled`, `crew`, `wreckOf`                                                                                                                                                                                    | `bmDugout: { …, poled: true, crew: 1 or 2 }` and `bmDugoutWreck`; zone `raiderBoat: 'bmDugout'`; waves `boatIn([...])`. **Not covered:** a pole that moves (boat sprites have no frames). Add `frames`/`period` to the boat draw in `render/scene/boats.js`, which both siblings changed. A slower approach than 1.9: SPK has `raceSpeed`, PD does not                                                                                                                                                                 |
| A lone length of causeway in the water: a slinger on top, **two raiders leap down onto the raft**                              | **extend / partly not covered**       | SPK `standing` posts, SPK leap onto `quiet` decks (`slowDeck`/`catchUp`), base platforms                                                                                                                                       | **Risks:** `missions.test.js:121` wants **every wave of a lake zone to be `boat`**, so a leap-down wave fails it. Nobody has tried a fixed deck standing in a lake while the convoy passes. A hero who jumps onto it is left behind. Simpler: make it a picture layer and send the two raiders as a `boatIn` wave                                                                                                                                                                                                      |
| Drifting balk of old timber sweeps the deck                                                                                    | **reuse PD**                          | PD `drift: { sheet, frames, first, every }` + a `LAKE_SPRITES` entry with `draught`                                                                                                                                            | `drift: { sheet: 'bmBalk', frames: [0], first, every }` (ticks)                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
| Egrets take off ahead of the raft; egrets only near the moat                                                                   | **reuse** (pick one)                  | PD `bolts` dress birds; PD zone `egrets` or SPK backdrop `lakeLife`                                                                                                                                                            | the two siblings disagree on the egret field: decide after their merge                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| Old span drops a moment after he stands on it (4 places)                                                                       | **base**                              | base `fallingPlanks` (number form, flush with the bank)                                                                                                                                                                        | `LAKE_PROP_SETS.bengMealea = { breakables, fence: 'bmThornFence', planks: 'bmDeckBreak' }`. Base plank: 3 frames (whole, shaking, falling), 64 w, only a **hero** sets it off. The plan's span is 64 w: it fits                                                                                                                                                                                                                                                                                                        |
| **A run of spans that go one after another** (end of the Rubble Field)                                                         | **reuse PD**, maybe extend            | PD raised form `[[mid, rise], …]` + `pulledDown` chain + `splashDown`                                                                                                                                                          | `fallingPlanks: [[m, 32], [m + 64, 32], …]`: once one goes, the next and the rest follow. "Six blocks" = 96 w, which is not a multiple of 64. Narrower spans need SPK's `width`, a **different array shape** (`[at, raise-over-bank, width]`). The two `fallingPlanks` forms **conflict** and nobody has settled them. Over dry rubble, `splashDown` is skipped (no water row)                                                                                                                                         |
| **Sawyer** saws a span's post; when done the span drops with whoever is on it                                                  | **not covered**; extend SPK's pattern | SPK `tug.js` + `block-hook.js` (a raider who acts on a hazard), SPK `posts.js`                                                                                                                                                 | Add `def.sawMove` and a `trySaw(game, raider)` in `melee.js` `actsAtOnce` (SPK's hook), or a brain of his own. Target `game.fallingPlanks` that are `whole`. He needs `startShaking`, which `falling-planks.js` does not export: change that file (both siblings changed it). A progress bar over him is new. A posted start comes from `standing`                                                                                                                                                                     |
| **Block swinging on a derrick rope** across the terrace, on a beat, knocks down raider or hero                                 | **not covered**                       | base `hammers.js` + `hammer-beat.js` (the plan's stand-in); `hazardAttacker`                                                                                                                                                   | a new hazard (`derricks`): pendulum x(t), a rope line drawn like `ferry-rope.js` `drawRun`, a hit box with `applyHit`                                                                                                                                                                                                                                                                                                                                                                                                  |
| **Pale lure light** that goes a screen ahead, waits over loot, waits in the squeeze                                            | **not covered**; reuse the drawing    | PD `loops` (`blend: 'lighter'`) or SPK `seaTrails` (frames, blend, parallax) for the picture; base `ghostLights` (Bokor) for a wandering glow                                                                                  | needs new sim: a lure that keeps a screen ahead of the lead hero and holds at spec points. The light seen from the roofs into a bay can be a plain SPK `seaTrails` trail                                                                                                                                                                                                                                                                                                                                               |
| **Lamps that gutter** near the lure; the court's lamps go out one by one                                                       | **not covered** (patterns exist)      | base lightSprites `flicker`; SPK `depth`, `stirs` (`stirOf`); PD `flash`                                                                                                                                                       | a game-driven alpha on `lightSprites` (distance to the lure, or a boss phase). Both siblings edit `light-sprites.js`: a hot spot                                                                                                                                                                                                                                                                                                                                                                                       |
| **Raiders who run from the light**                                                                                             | **not covered**                       | base `brains/enemy/thief.js` `flee` (walk away at 1.25 and leave at the edge)                                                                                                                                                  | a raider flag plus a check against the lure in `think-enemy.js`, which both siblings edit                                                                                                                                                                                                                                                                                                                                                                                                                              |
| **Slow wading** in water one block deep in one stretch                                                                         | **extend PD**                         | PD `flood` + `wade()`                                                                                                                                                                                                          | Either give PD's flood an opt-in span (`flood: { …, span: [from, to] }` in `floodOf`/`spanOf` of `data/missions/floods.js`), or it draws a sheet in front of the whole Passages. Level about −6 over a −16 floor is 10 deep: wade pace 0.67. It also needs the ~60 flood PNGs in `beng-mealea/fx/`. Smaller other way: base `shallows` (drawn at `POOL_LEVEL`, rise −12) plus a pace check like base `quicksand-patch.js` `wade()`                                                                                     |
| **Thorn fences that break in three blows**                                                                                     | **base**                              | base `fences` (`FENCE.hits: 3`) + `LAKE_PROP_SETS.<theme>.fence` (3 frames)                                                                                                                                                    | Not covered: the Thorn Bearer **leaves a fence where he falls**. That needs a push into `game.fences` in `combat/knock-out.js` (both siblings edit it), shaped like `createFences` (`{ x, y, hits: 0, cooldown: 0, shake: 0, sides: new Map() }`). His hurdle: PD's `oarsman` `shield: true` is the model                                                                                                                                                                                                              |
| **Falling roof exit**                                                                                                          | **base + PD art fields**              | base `exit: { kind: 'fall' }` (Ta Prohm's yard); PD `carrier.braced`, `standAboard`, `driftOver`, `holeAlone`                                                                                                                  | `bm-roof-break` 3 states maps to `carrier: { name: whole, braced: cracked, frames: [{ at: 1e-6, name: gone }] }`, as `phnom-da-fall.js` does                                                                                                                                                                                                                                                                                                                                                                           |
| **Block hoist lift** (9 s, 3 screens up)                                                                                       | **base + PD**                         | base `lift`, `jolt: 0.5`, `counterweight` / layer `parallax: 2`, `fade`, `during`; PD `exit.fights`                                                                                                                            | A raider cutting in from a side tunnel or a Thorn Bearer stepping on: `fights: [{ at, kinds: ['knife'], from: 'ledge', first: 'right' }, { at, kinds: ['thornman'], from: 'ledge' }]`. **Not covered:** the last raider **jumps off** into a side tunnel (an extension of `ride-fights.js`). Masts `repeat`, near one `front` at parallax 1.15. Fireflies through `ambient` `during`                                                                                                                                   |
| Weak roof stones (a dive or a thrown raider breaks them)                                                                       | **base**                              | base `slabs` (`slabs.js`, `slab-fall.js`)                                                                                                                                                                                      | its art is fixed (`fx/crackedFloor.png`): `bm-roof-weak` needs a per-mission sprite name (SPK notes §2.5)                                                                                                                                                                                                                                                                                                                                                                                                              |
| Timber prop, falling stones that stay as a step                                                                                | **base** (+ SPK)                      | base `timberProps`, `fallingBlocks: [{ at, trigger, stays }]`; SPK `timberProps` `stays`/`size`                                                                                                                                | —                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
| **Wall holes**, and daylight through gaps in the vault                                                                         | **base**                              | `render/tiles/wall-holes.js` (only an import moved in the siblings): holes that fallen bricks leave; ceiling gaps = `blocks` with spaces and `backs` behind (`15-ta-prohm-tunnels.js`, which also has the squeeze, 48 w clear) | —                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
| **Hollow ground** (overhangs, tunnels, a deck over a court)                                                                    | **reuse PD** (the same in SPK)        | `hollows`, `archOf`, the two-level road recipe, `hollow-rules.test.js`                                                                                                                                                         | the court under the high deck = ground + a `roof: true` tile deck + `blocks`. Every BM zone with hollows must pass hollow-rules                                                                                                                                                                                                                                                                                                                                                                                        |
| Tile kits with a top lip and an underside fringe                                                                               | **reuse PD**, optionally SPK `mat`    | the strip drawer                                                                                                                                                                                                               | see §2.4                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| Additive mist, shafts, ghost light                                                                                             | **reuse**                             | SPK layer `blend`/`alpha`; PD `loops` `blend`                                                                                                                                                                                  | —                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
| Debris from spans, roof, fences                                                                                                | **reuse SPK**                         | `throwLump`                                                                                                                                                                                                                    | add a 3-tone `bmDebris` to `FX_COLORS` (both edit `fx-colors.js`)                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
| Pole Vaulter                                                                                                                   | **reuse PD**                          | `poler` type, moves and atlas                                                                                                                                                                                                  | see §2.7                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| Doves as the cover tell                                                                                                        | **base**                              | `hideIn(kinds, { cover, tell })`                                                                                                                                                                                               | PD `HERON_TELL` in `specs/21-phnom-da-tells.js` is a template (`sprite`, `flush`, `flees: true`)                                                                                                                                                                                                                                                                                                                                                                                                                       |
| The Ap's hair lash stopped by the leaning pillars                                                                              | **extend PD**                         | `sim/combat/shelter.js` `sheltered: true`                                                                                                                                                                                      | it reads terrain only: the pillars must be terrain or blocks, or extend it to props                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| The Ap's end (not struck down; her light goes to the gate)                                                                     | **extend PD's pattern**               | `fighter.yielding` + `updateYielding` in `state-update.js`                                                                                                                                                                     | write a BM yield of her own                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |
| Wind, rain, cave sound                                                                                                         | **reuse PD**                          | zone `ambience`                                                                                                                                                                                                                | —                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |

---

## 6. Merge hot spots

### 6.1 Changed by both PD and SPK

★ = Beng Mealea will change it too. **Bold** = the two siblings disagree on the API, so the conflict
is about meaning, not only about lines.

**Lists and counts** (a conflict at every list end; "keep both" works):

- ★`src/data/missions/index.js`
- ★`src/art/painted-themes/index.js`
- ★`src/data/backdrops/index.js`
- ★`src/data/doors.js`
- ★`src/data/lake-sprites.js` (both spread their own sprite file and add a `LAKE_PROP_SETS` line)
- ★`src/data/enemies/{enemy-types,enemy-sprites,enemy-moves,atlas/index,boss-kits/index}.js`
- ★`src/art/{boss-colors,fx-colors}.js`
- ★`src/data/fx-sprites.js`
- ★`game.json`, ★`index.html`, ★`README.md`, ★`docs/architecture.md`, and both sprite READMEs.
  `README.md`, `game.json` and `index.html` hold their counts in single long lines: write BM's text
  last and paste it in after the merges.
- ★`assets/audio/announcer/mission-20-complete.mp3` and the identical new `mission-21-*.mp3`

**Lake and boats:**

- ★**`src/data/boats.js`**: PD uses `speed, calm, ropeAt, lights, roofs, carriesAir, rope, poled,
crew` and `wreckOf(kind)`; SPK uses `quiet, wake, wreck, raceSpeed`.
- ★**`src/sim/hazards/raider-boats.js`**: two different `raiderBoat` implementations.
- ★**`src/render/scene/boats.js`**: wreck naming (`wreckOf` against `BOAT_KINDS[kind].wreck`).
- **`render/scene/bow-sprays.js`**: `calm` against `quiet`.
- **`render/scene/lake-water.js`**: drift art and wash wake against the kind's `wake`.
- **`render/scene/lake-life.js`**: `egrets` + `wash` against `lakeLife`.
- ★**`render/scene/lake-props.js`**: PD's `drawBridgePlace` against SPK's `drawBoards`/width.

**Planks and hazards:**

- ★**`src/sim/hazards/falling-planks.js`** and ★**`src/data/missions/hazards-layout.js`**: PD's
  `[middle, absoluteRise]` + `place` chain against SPK's `[at, raiseOverBank, width]` + `roof`.
  `test/unit/data/tile-road-rules.test.js` holds both.
- ★`src/data/missions/layout.js`: PD has `KEPT`, `spots`, `flood`, `pedestal`; SPK has `standing`,
  `raiderBoat`, `pair`, `bossWakes`. **Both set `raiderBoat`.**
- ★`src/data/missions/exits.js`: `fights`/`driftOver` against `carriesOn`, in the same
  `rideOptions` line.
- ★`src/data/missions/mission-enemies.js`: `exit.fights` against `standing` and twins, in the same
  line.
- `src/data/missions/tile-layout.js` (identical in both).

**Sim:**

- ★`src/sim/step.js`, ★`src/sim/reset-run.js` (`terrainFor`: floods and boat roofs against topple
  decks), ★`src/sim/stage/{ride,spawn-enemy,zones}.js`, `loot-time.js`, `revive.js`
- ★`src/sim/brains/enemy/{think-enemy,melee,leap,boss-kit}.js`. **`melee.js`**: `lungeChance`
  against `lungeRange`, on the same line.
- ★`src/sim/combat/knock-out.js`, `src/sim/enemy-animation.js`
- `src/sim/fighters/{arena-bounds,separate,state-update,terrain-motion}.js`
- ★`src/sim/hazards/{road-hazards,road-props,shot-rules,flights}.js`, `sim/bosses/move-cues.js`

**Render:**

- ★`src/render/draw-world.js` (flood planes and road air against draw order, `lakeLife`, props'
  backdrop), `render/draw-fighters.js`, `render/fighters/draw-fighter.js`
- ★`src/render/fx/{hazards,boss-hazards}.js`
- ★`src/render/ride/{draw-ride,exits}.js`; `ride-joins.js` and `zone-kit.js` are identical
- ★`src/render/scene/ambient/light-sprites.js` (`flash` against `sway`/`depth`/`stirs`)
- `render/scene/{backdrop,painted-backdrop}.js`
- **`src/render/tiles/{strip-looks,strip-rims,tile-kits}.js`**: SPK's `mat`. The other strip, auto
  and stretch files are identical.

**Tour:**

- `dev/tour/index.html`
- ★`dev/tour/src/editor/{object-kinds,scene-objects,moves,live-mission}.js`
- `dev/tour/src/autopilot/steer.js`, `dev/tour/src/timeline/seek.js`

**Tests:**

- ★`test/unit/data/{missions,lakes,landings,lake-obstacles,tile-road-rules,exits,moves}.test.js`
- `test/unit/sim/{enemy-animation,pheh-kit}.test.js`, `test/support/snapshot.js`
- `test/regression/bugs/{boss-art-pixel-art,boss-frames-cut-off}.test.js`
- the dev-tour tests

### 6.2 Changed by only one sibling, and needed by BM

- PD only:
  - ★`src/data/missions/lakes.js` (`wash`, `egrets`)
  - `src/data/missions/{moats,terrain,ambushes}.js`
  - ★`src/data/door-sprites.js`, if BM's entry is tinted
  - `src/sim/hazards/{boat-motion,boats,drift-logs,lake-raid,moat}.js`
  - ★`src/render/scene/{boat-lanes,landings,boats-under-way}.js`
  - `src/render/ride/{carrier,fall,ride-layout,ride-life,shaft,zone-band}.js`
  - `src/art/lake-colors.js`
  - `src/render/scene/ambient/index.js`
- SPK only:
  - `src/data/lake-hazards.js`
  - ★`src/data/missions/root-hazards-layout.js` and `src/sim/hazards/{falling-blocks,timber-props}.js`
    (BM's falling stones and prop)
  - `src/render/fx/particles.js`, `src/sim/fx/update-effects.js` (rubble)
  - `src/render/scene/{falling-blocks,road-props,zone-grade,zone-scenes,layer-warp}.js`
  - `src/render/scene/ambient/sea-trails.js`

### 6.3 What BM's own branch should do

- Put BM's engine changes in **files of its own**, with a one-line hook in each shared file, as SPK
  did (`posts.js`, `tug.js`, `rubble.js`).
- Add BM's entries 3 or more lines away from the list ends, so that git merges them by itself. Order
  matters only in `MISSION_SPECS`, `ENEMY_MOVES` (`moves.test.js`) and the tests' lists.
- Do not build on either sibling's `raiderBoat` or `fallingPlanks` shapes until PD and SPK are
  merged: the two cannot both stay. PD's are the ones BM needs (crew, poled, ropeAt, the place
  chain).
- Stand-ins that need no sibling code:
  - Tonle Sap's `ferry` and speedboat
  - one plain falling plank for each span
  - `scrapper` for the Sawyer
  - `hammers` for the derrick
  - a plain floor with water drawn over it
