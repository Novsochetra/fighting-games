# Engine notes: exits, doors, rides and water

Read from the code at 745beed1. Paths are under `apps/web/games/steel-and-dust-2/` (then `steel-and-dust/`) unless they start
with `concepts/` or `tools/`. "Checked" means a throwaway mission was run through the real
simulation (tile road, one 96 px raft; two lifts in a row), not only read.

Units: 1 world px = 1 px of a file in `assets/backdrops/`, `assets/sprites/boats/` and
`assets/sprites/lake/`. Files in `assets/sprites/props/` (doors, walls) are **2 px a world px**.
`VIEW_WIDTH` 384, `VIEW_HEIGHT` 216, `GROUND_Y` 184 (rise 0), 60 ticks a second. In `prompts.md` a
size in `s` is sprite px (2 a world px) and in `w` world px: cut ride, boat and lake art at `w`.

## 1. The short answers

| The plan wants                            | Today                                                                                                                                                            | Do                                                                                                                                                    |
| ----------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------- |
| (a) raft ride, raiders boarding, fight    | **Works.** A lake zone with `boats: ['spRaft']` sails, fights and clears (checked). Only the raft's picture is data; the raiders' boat is fixed to the speedboat | one new `BOAT_KINDS` entry, art, and change E1 (canoe). It is a real zone with its own width, not "1 screen wide"                                     |
| (b) fall through a floor                  | **Works**, no code: `exit: { kind: 'fall' }`                                                                                                                     | four pictures. The three states of `sp-floor-break` are not something the engine shows                                                                |
| (c) hoist up **with a fight on the deck** | **Impossible as one ride.** During an `exit` ride nothing fights and heroes cannot move (`simulateStep` runs only `stepRide`)                                    | split it: lift, a one-screen gallery stop with the fight, second lift (checked; needs small change E3), or a real moving-shaft zone (E6, much larger) |
| "a fighter knocked off wades back"        | No. A hero in deep water is set on the nearest raft (or bank), -10 HP, 60 ticks invincible; a raider is out at once ("Ring out!", +200)                          | keep it. Wading is only low ground with a water strip in front (section 5)                                                                            |
| Brick Hod on a passing pier stump         | No. Raiders in a lake zone come by boat only, and one left behind on a stump would block the zone's clear for ever                                               | leave the stump as scenery (E5 if it must be)                                                                                                         |
| raft bobs 1 px                            | No. `ridesBoat` needs `fighter.y === boat.y`                                                                                                                     | skip; foam and swell already move                                                                                                                     |
| ferry rope as a line in code              | No such drawing                                                                                                                                                  | a `once` scene layer (section 3.4), no code                                                                                                           |

## 2. How a zone ends

`src/data/missions/exits.js` (layout), `src/sim/stage/exits.js`, `ride.js`, `ride-motion.js`,
`zones.js`, drawing in `src/render/ride/`.

- **Walk** (no `exit`): the zone opens, "Go!", and the hero walks the 300 px of `ROAD` between the
  two zones (`ROAD` in `layout.js`). The next zone's `ground` reaches back over it with negative
  offsets (`[-300, rise]`). Scenes and tile kits hand over in the middle of it (150 px past).
- **`exit.kind`** is only `'lift'` or `'fall'`. `down: true` makes a lift descend. There is no
  sideways exit: a sideways ride is a lake zone.
- The last zone (the boss) has no exit; an `exit` with no next zone is ignored.
- A boss zone is always one screen; other zones take `screens`, fractions allowed. **Keep
  `screens * 384` whole** (steps of 1/8: 2.25, 2.5, 2.875).

### 2.1 Fields of `exit`

| Field         | Unit, values                            | Meaning                                                                                                                               |
| ------------- | --------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------- |
| `kind`        | `'lift'`, `'fall'`                      |                                                                                                                                       |
| `at`          | px from the zone's left wall            | left end of the standing area. Must lie wholly on the zone's **last screen**: `at >= width - 384`, `at + width <= width`              |
| `width`       | px (used: 80, 88, 96)                   | standing area; the carrier picture is centred on it                                                                                   |
| `ride`        | ticks (used: fall 150; lift 220 to 600) | whole ride, brace included                                                                                                            |
| `brace`       | ticks, default 24; falls 36             | shake before it moves; a fall's floor cracks through it, sags 3 px from 20/36 of it, and breaks at its end                            |
| `ease`        | `[in, out]` ticks                       | default lift `[40, 40]`, fall `[12, 20]`                                                                                              |
| `arriveAt`    | px from the next zone's left            | where the carrier's **left end** lands. Omitted: same screen x as it left. If different the heroes drift across the screen on the way |
| `midFloor`    | screen row                              | row the feet ride at between the two floors (every fall uses 120)                                                                     |
| `art`         | key of the backdrop's `rides`           |                                                                                                                                       |
| `opening`     | `true` (default), `'ride'`, `false`     | lifts only, not under `openAir`: dark mouth cut in the arriving floor on the ride and after, on the ride only, or never               |
| `standAboard` | boolean                                 | heroes who board running stand idle. **Use it on every new ride**, or they run on the spot                                            |
| `board`       | px or `[left, right]`, default 0        | inset at both ends, or each end's own: heroes must be this far inside before it leaves                                                |
| `jolt`        | share 0 to 1                            | lift jams once there: shake 3 for 14 ticks and a thud. It does not stop the picture                                                   |
| `down`        | boolean                                 | the lift goes down                                                                                                                    |

What happens: zone cleared, `openExit` locks the arena to the last screen and plays the cue. It goes
when **every** fighting hero stands on it on foot (`idle`, `walk`, `run`, not in the air) **and** the
camera has settled on the last screen. Then at once: raiders, shots and shockwaves are deleted,
heroes are moved to the next zone (they already stand there in the simulation; the ride is only a
picture), and the arriving boss is placed if `bossWaitsAt` is set. On arrival: dust, shake, `heavy`
sound; the camera holds until the lead hero is 24 px from where he landed; `roadFrom` stops the
camera ever looking back. No crate is laid on the 300 px of road before a zone reached by ride.

- The zone a ride reaches still lies 300 px on, so its `ground` still needs `[-300, ...]`; it is
  never walked. Under a ceiling the usual start is a wall: `[-300, 216], [0, 216], [0, 0]`.
- `LEAD_IN` 110: the next zone starts its first wave when the hero passes offset 110. With
  `arriveAt` + his place on the deck over 110 the wave comes about 20 ticks after landing; give the
  first wave an `at` further on for a quiet arrival.
- Lay the exit and the landing on **level ground at least as wide as `width`**: the carrier's row is
  the floor under its middle (`floorAt`). It may land over an `'air'` gap on a deck.
- **Gotcha, bosses:** a boss with `bossWaitsAt` reached by a lift is **not drawn during the ride**
  (only a ride with `arrivalSky` passes `waiting`, `zone-band.js`), so he pops in as it lands. For the
  two lions either set them as stone dressing until the fight, or make change E4.

### 2.2 Ride art: the backdrop's `rides`

`src/data/backdrops/<road>.js` has `rides: SAMBOR_RIDES`, from `<road>-rides.js`. Every name is a
file `assets/backdrops/<folder>/<name>.png` (a `dress/` prefix works). Fields read by the engine:

- `carrier`: `name`, `lit` (while waiting **and all the way** on a lift), `top` (the picture's row the
  feet stand on), `ropes` (columns from the picture's left; they run up off the screen), `rope` (own
  picture, a strip one turn high, e.g. Ta Prohm's `lift-rope` 6 x 8), `ropeSway` px, `ropeTop` (row
  where the rope ends once arrived), `ropeStills: true` (it hangs straight once that row is in sight), `sway: { amount, period }`, `dust: true`, `glow: [x, y]` (halo),
  `glows: [{ name, at, size, alpha }]` (from `fx`), `daylight: [from, to]` (shares of the ride its lamp
  pales between, out once it arrives in the open day), `frames: [{ at, name }]` (another picture from
  that share of the ride; a `frames` entry wins over `lit`), `slabs` (a fall's flat slabs; **use 0**).
- `cue`: `'light'` (column of light), `'halo'` (needs `glow-halo.png`), `'dust'` (falls). Always with
  the arrow and, for lifts, ring and motes. This is the "ready ring": code, no `pv-fx-lift-ready` file.
- `opening: { shaft, curb }`: pictures 104 x 64 and 112 x 8 for a deck of 96.
- `hole`, `holeShaft`, `holeAlone`, `holeRise`, `holeLight: false`, `cracked`, `wash` (0.25): falls.
- `daylight: [from, to]` (a lift out into open day): the light that grows over the top of the screen pales
  between these shares of the ride and is laid in whole rows; without it, a checker that ends as it lands.
- `counterweight: { x, width, height, during: [from, to] }`: a code-drawn iron block and chain. For a
  brick basket use a shaft layer with `parallax: 2` instead (Banteay Srei's `hoist-weight`).
- `ambient`: any air effect plus `during: [from, to]` (shares) or `layer: '<shaft layer>'` to scroll
  with it. Kinds used: `ash`, `gusts`, `bats`, `birds`, `motes`, `leaves`, `lightSprites`, `rain`.
- `events` (`ride-events.js`), pictures only, hurting no one: `{ kind: 'sparks', during, count }`,
  `{ kind: 'beam', during, x, picture, glow }` (a **dress** piece falls past), `{ kind: 'arrows',
during, volleys, each, glow }` (fire arrows into the wall).
- Open sky rides: `openAir: true` with `skyFade: [from, to]`, `carryLayers`, `carryFronts`
  (`'standing'` leaves the hanging ones of the zone left out, as their cut tops would show),
  `kitCourses: 4`, `underside`, `shadeUnderGround`. Going up out of the ground into the sky is **not**
  `openAir`: copy `bsHoist` (`shaft.seams: 'under'`).
- `shaft`: `height`, `layers`, `plates`, `seams` (`true`, `'under'` = no stone laid over the lower
  zone's top, `false`), `endsAtArrival`, `arrivalSky` (rows; only for a way down out of a cave).
- a shaft layer: `name`, `from` (px past the edge of the zone left: above it on a lift, under it on a
  fall), `x`, `width` (tile sideways), `rows` (cut), `parallax` (default 1; posts 1.15; debris 0.45),
  `repeat` (stack on), `front: true` (over the heroes), `fade: [in, in, out, out]`, `drift`,
  `frames` + `period`, `flies: { at, dx, dy }`, `lights: [[x, y]]` (halo).

**The arithmetic.** Travel = `216 + shaft.height`. Speed is about
`travel / (ride - brace - (easeIn + easeOut) / 2)`: Banteay Srei 2.4 px a tick, Koh Ker 3.8, falls
about 9. The wall behind must cover `from` 0 to `height`. A layer at `from = shaft.height` ends with its foot
on the bottom row of the arriving screen. To put row `r` of a layer of height `h` on the arriving
walk line `y` (its row in that zone's screen), `from = travel - y - (h - r)`. A layer below
`from: 0` (negative) overlaps the last screen, so the same wall must already stand there as a `backs`
texture or it pops in.

**Colours** (rope, dust, cracks, glow, shaft dark): `ride: {...}` in
`src/art/painted-themes/<theme>.js` over the defaults in `src/art/ride-colors.js`.

**After a lift lands its carrier stays drawn there for good**, at `arriveAt`. A fall leaves nothing.

### 2.3 Real sizes (cut ours to these)

| File                                                                     | Size (px)                         | Note                                                            |
| ------------------------------------------------------------------------ | --------------------------------- | --------------------------------------------------------------- |
| lift carriers: `hoist-lift`, `goods-lift`, `hoist-deck`, `scaffold-lift` | 107x95, 106x85, 100x88, 96x64     | `top` 71, 66, 65, 55; exit `width` 96                           |
| shaft wall `shaft-terrace`, `shaft-hotel-long`                           | 384 x 832                         | full width, opaque                                              |
| near posts `hoist-frame`, `lift-rail-near`, `shaft-posts-near`           | 10x106, 10x64, 30x143             | `repeat`, x 18 and 340, 1.15, `front`                           |
| chain, counterweight, head frame                                         | 7x144 (`repeat`), 20x230, 252x151 | `hoist-chain`, `hoist-weight`, `hoist-head`                     |
| `hoist-opening-shaft` (and `-curb`, which the terrace leaves out)        | 124x40, 112x8                     | clear but for the shade under the hoist                         |
| `fall-hole`, `fall-hole-shaft`                                           | 96x52, 96x16                      | for an 80 wide exit; `holeRise` rows of it stand over the floor |
| `fall-shaft`, `fall-debris`                                              | 384x684, 384x300                  | debris tiles down                                               |
| `fall-light`, `fall-embers`                                              | 240x684, 384x400                  | optional                                                        |

## 3. (a) The raft: a lake zone

`src/data/missions/lakes.js`, `landings.js`, `src/data/boats.js`, `src/sim/hazards/boats.js`,
`boat-motion.js`, `raider-boats.js`, `boat-wreck.js`, `src/render/scene/lake.js`, `boats.js`,
`lake-water.js`. The only one so far: `specs/13-tonle-sap.js`, "Boat Chase".

### 3.1 The rules

- `lake: [from, to]` (offsets): open water between, bed at y 316; **both banks must be at rise 0**, as
  every deck is at y 184 (`BOAT_DECK_Y`; a step of 8 is walkable, more is not).
- `boats: [kinds]` lie in a row from the near bank 26 px apart, the first against the bank, the last
  one leading. They cast off when any hero stands on one and never wait again; they stop when the lead
  boat's deck end meets the far bank. One boat works (checked).
- Speed `BOAT.speed` 0.65 px a tick, one number for all boats and roads, with a swell of 18 %.
  **Ride time = (to - from - deck) / 0.65 ticks.** The plan's 1024 w of water is 23.8 s, not 16. For
  16 s: **720 px of water** with a 96 deck (checked: 624 px in 953 ticks, 15.9 s).
- Hero feet stop at a deck's edge (`wadesIn` in `terrain-motion.js`); he only goes in from the air.
  No drop-through on boats. Loot rides along. The screen never locks (`lockScreen` skips `lake`).
- The zone clears when its waves are beaten, even in mid-water; the raft sails on empty and quiet and
  the hero cannot leave before it moors. Good for beat 5.
- A partner left on the bank is dragged in by the screen's edge and hauled onto the raft (-10 HP).
- **One lake a mission**: `nearestConvoyBoat` and the wake clip (`openWaterBetweenPiers`) take every
  boat, and the first lake, of the road. No second raft elsewhere.

### 3.2 Raiders by boat

`boatIn(kinds)` from `../ambushes.js`; add `at` with a spread: `{ ...boatIn(['knife']), at: 200 }`.

- **One raider a boat**, 28 ticks apart, sides in turn: the wave's first from the left, the second
  from the right. `from: 'left' | 'right'` on a wave asks for one side for all of it.
- A boat starts 40 px off the screen, races at 3, slows over the last 40 px, and docks half over the
  raft's deck end, its deck 6 px higher and drawn **behind** the raft. A second boat on the same side
  docks outside the first and its raider crosses its deck. An empty boat leaves after 40 ticks.
- **A side is only open if the boat's start is over the lake.** With the hero at offset `h`:
  from the left needs `h >= from + 289`, from the right `h <= to - 351` (88 px boat; with a 75 px canoe
  276 and 338). Otherwise it comes from the other side, whatever that is. Both sides at once needs
  `to - from > 640` and only in that window. So "from both ends" belongs mid-ride, boats early come
  from ahead, and **boats late only from behind**: the plan's third canoe "from ahead" cannot be last.
- Three blows on a hull sink it (`BOAT_WRECK`: "Sunk!", +300), throwing its raiders overboard.
- Never `dropIn`, `hideIn` or plain walk-in waves on the water: a drop mark stays put while the raft
  sails 43 px from under it, and a walking raider walks along the lake bed.
- Optional: `drift: true` (logs from ahead, first at 300 ticks, then every 520, jump them) and
  `gyro: true`. Leave both off: Phnom Da uses drift.

### 3.3 Copy-ready zone (checked: boats dock from both sides, zone clears at 16 to 19 s)

```js
import { boatIn } from '../ambushes.js';

export const RAFT_RIDE = {
  label: 'The Old Moat',
  scene: 'raft',
  screens: 2.5, // 960 px
  tiles: 'sp-forest', // the near bank; a kit is needed on every zone of a tile road
  ground: [
    [-300, 0],
    [960, 0],
  ],
  lake: [96, 816],
  piers: ['spStageNear', 'spStageFar'],
  boats: ['spRaft'],
  raiderBoat: 'spCanoe', // needs E1; without it the Tonle Sap speedboat comes
  waves: [
    { ...boatIn(['knife', 'sling']), at: 200 }, // both from ahead
    { ...boatIn(['knife', 'scrapper', 'assassin', 'knife']), at: 386 }, // two from each side
    { ...boatIn(['shield', 'knife']), at: 600 }, // from behind
  ],
};
```

Waves wait for the hero's x, which is about the raft's: a wave at offset 600 comes 13 s after a cast
off at 96. In the checked run three of the four mid-ride boats came from the left (the fourth was
already past the window for the right); use two waves with `from` if the split must be exact. The
scene `raft` needs a `plate` (`tile-road-scenes.test.js`). The far bank can wear the moat's kit with
`materials: [[816, 960, 'sp-moat']]`, but only if the kits are `autotile` ones.

New data, `src/data/boats.js`: `spRaft: { file: 'sp-raft.png', width: 96, deckLeft: <col>, topY: <row> }`.
`deckLeft` is the first walkable column of the file, `topY` the row of the walk line. New data,
`src/data/lake-sprites.js`: `spStageNear`, `spStageFar`: `{ file, frameWidth, frameHeight, anchorX,
anchorY, lights: [[x, y]], flames: [[x, y]] }`. `anchorX` is the column on the lake's edge, `anchorY`
the walk row; `lights` glow from the backdrop's halo, `flames` play `torch.png`.

### 3.4 Drawing order and art

Back to front: scene plate and layers; `lake.png` from row 186; tile ground; piers; platforms; wakes;
canoes; raft; crates; **fighters**; `lake-front.png` from row 196 (over hulls and feet); zone fronts.
So a back rail may stand behind the fighters in the raft's own picture, and nothing of the raft can
stand in front of them. The hull's waterline is **12 rows under the deck row**; draw at least 16 rows
of hull. A reflection (28 %) and a foam line are added by code.

| File                                                | Size                                           | Source painting                                                                                                                                                       |
| --------------------------------------------------- | ---------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `assets/sprites/boats/sp-raft.png`                  | about 116 x 44, deck 96, deck row about 26     | `sp-raft-r2b` or `-r2` (round 2: flat side view, flush deck). `sp-raft` and `-b` show the deck from above: do not use. `-r2` has a black line under the hull to clear |
| `assets/sprites/boats/sp-canoe.png`                 | about 80 x 22, deck 64 to 75, prow **right**   | `sp-canoe` left piece (its high prow is on the right already); turned round by code from the right                                                                    |
| `assets/sprites/boats/sp-canoe-wreck.png`           | same size and `topY`                           | `sp-canoe` right piece                                                                                                                                                |
| `assets/sprites/lake/sp-stage-near.png`, `-far.png` | about 110 x 110, posts to the foot of the view | `sp-raft-landings-r2` or `-r2b` (deck level with the causeway). In the first round's picture the causeway's stone is a step over the deck: do not use                 |
| `assets/backdrops/<folder>/lake.png`                | tile width (Tonle Sap 504) x 48                | from row 186; the top rows of `sp-moat-surface` water, no lotus on a tile seam                                                                                        |
| `assets/backdrops/<folder>/lake-front.png`          | tile width (429) x 20, see-through             | from row 196; the surface band of `sp-moat-water`                                                                                                                     |
| scene layers                                        |                                                | `sp-moat-far`, `-mid`, `-surface`, `sp-moat-front` as any zone's                                                                                                      |

- The backdrop needs `lake: true`, or no water is drawn, and must **not** have `moat: 'gully'`, which
  would paint the lake as a dark ravine. The theme needs `ambient.glints`: `drawMoats` draws glints on
  every lake.
- **Rope, no code:** one picture as long as the water, `scenes.raft.layers`:
  `{ name: 'sp-ferry-rope', parallax: 1, once: true, anchor: 'zone', shiftX: 96, offsetY: 140 }`, 720 x
  about 12, a slight sag. Drawn behind raft and fighters; put the raft's post tops on its row.
- **Passing things** (`sp-ride-passing`): same way, `once: true, anchor: 'zone'`, parallax 0.8 to 1,
  feet under row 186 so `lake.png` stands over them. Or as dressing: on a lake's bed a raise of **120**
  is the water line (on a pool or moat it is 148).
- **Things that come with any lake road, whether wanted or not:** egrets fly over **every zone of the
  whole mission**, the underground ones too, and fish leap by the raft (`lake-life.js`,
  `fish-leaps.js`); both are painted for Tonle Sap's night, as are wake and spray. See E2.
- `raft` as a zone field is taken: it sets one landing sprite in the middle of a boss screen.

### 3.5 Tests that must change with it

`test/unit/data/lakes.test.js` ("Tonle Sap alone"), `landings.test.js` (same, and each landing's deck
rows), `missions.test.js` (ambush list; every wave of a lake zone must be `boat`),
`tile-road-rules.test.js` ("starts every lock wave on a level run" fails on water: add `!zone.lake`,
as `terrain-rules.test.js` already does), `lake-sprites.test.js` (sizes). Sim tests to copy:
`test/integration/sim/tonle-sap-boats.test.js`, helpers in `test/support/lake-game.js`.

## 4. (b) The fall and (c) the hoist

### 4.1 The fall, copy-ready

```js
// last screen of the Fig Ruin: level under 960 to 1040 (blocks 60 to 64), zone 1152 wide
exit: {
  kind: 'fall', at: 960, width: 80, ride: 160, brace: 48, midFloor: 120,
  arriveAt: 8, art: 'figFall', standAboard: true,
},
```

```js
figFall: {
  carrier: { slabs: 0 },
  breaks: FIG_FLOOR, // the floor in painted pieces that sink one by one, with dust (`broken-floor.js`); `cracked: true` draws code cracks instead
  hole: 'fall-hole', holeShaft: 'fall-hole-shaft', holeAlone: true, holeRise: 8,
  cue: 'arrow', wash: 0.2, // `'dust'` puffs squares under the arrow, `'arrow'` is the arrow alone
  ambient: [{ kind: 'motes', plane: 'front', count: 14, drift: 0.4, top: 20, bottom: 200 }],
  shaft: {
    height: 684,
    layers: [
      { name: 'fall-shaft' }, // fig brick, then roots, then the dig's earth, 384 x 684
      { name: 'fall-light', x: 72 }, // the hole's daylight, behind the heroes
      { name: 'fall-roots', parallax: 1.25, front: true },
      { name: 'fall-debris', parallax: 0.45, repeat: true, front: true },
    ],
  },
},
```

- The crack comes from code (`cracked-floor.js`, `fall.js`), the hole from `fall-hole`. Of
  `sp-floor-break` only the third state (the two ragged ends) helps, as the source of
  `fall-hole.png`'s top corners. "A root moves under it" is not in the engine; use a root strike
  (`rootStrikes`) in the last wave to say it.
- `holeRise: 8` lifts the hole's picture 8 rows over the floor (Bokor), so it must be painted with 8
  rows of broken lip.
- The floor only opens under the exit, so it need not be a hole in `ground`. The hero must walk onto
  it: put it at a dead end, as the plan does.
- **The landing zone must be open above the landing**, or the heroes fall through a ceiling: no
  `blocks` over `arriveAt - 16` to `arriveAt + 96` (Bokor's Cellars leave 0 to 80 open, Ta Prohm's
  Tunnels 96 to 144), and a `backs` texture up to rise 216 there or the ride shows sky.
- The heap he lands on: level for the 80 px of the landing, then 8 px steps down (Bokor:
  `[0, 24], [80, 24], [80, 8], [96, 8], [96, 0]`).

### 4.2 The hoist as two rides with a stop (recommended)

The Dig, lift 1 (short), **"The Gallery"** (one screen, the fight, all in reach of the deck), lift 2
(long, to noon), Lion Terrace. Checked: lands, wave comes, clears, lifts again, lands.

```js
// The Dig (screens: 2, 768 px): blocks 42 to 47
exit: { kind: 'lift', at: 668, width: 96, ride: 220, brace: 24, ease: [40, 40], arriveAt: 144,
  art: 'brickHoistLow', opening: 'ride', standAboard: true, carriesOn: true /* E3 */ },

export const GALLERY = {
  label: 'The Gallery', scene: 'gallery', screens: 1, tiles: 'sp-dig',
  ground: [[-300, 216], [0, 216], [0, 0], [384, 0]],
  backs: [[0, 384, 216, 0, 'sp-shaft-dig-low']],
  platforms: [{ at: 288, width: 64, top: 48, kind: 'spGalleryShelf' }],
  // both at once on one screen: a wave waits for the last to be down
  waves: [['knife', 'scrapper'], ['sling', 'shield', 'knife']],
  exit: { kind: 'lift', at: 144, width: 96, ride: 400, ease: [40, 60], jolt: 0.45, arriveAt: 8,
    art: 'brickHoist', opening: true, standAboard: true },
};
```

- A one-screen zone's raiders walk in from both edges over level ground, so the stop needs a floor on
  both sides of the deck: plank galleries of the raiders' store. The lock-wave rule wants a level run
  of 112 px or more, so no gap beside the deck.
- `brickHoistLow` is the same carrier over a shaft 216 high: travel 432, one screen of the Dig's wall.
- The hoist leaves the Dig at screen x 284 and lands at 144, so it slides 140 px left on the way (every
  lift so far does this, Bokor's by 264). For a dead straight lift put it at 284 in the Gallery too.
- Second ride: `height` 716, travel 932, `ride: 400` is 2.9 px a tick, 6.7 s. The plan's 1188 px of
  travel would be `height` 972 and 256 more rows of wall. The longest ride today is 600 ticks; 14 s of
  standing still is too long, so let the stop take the time.

```js
brickHoist: {
  carrier: { name: 'sp-hoist', lit: 'sp-hoist-lit', top: 71, ropes: [53], ropeSway: 1, dust: true,
    sway: { amount: 1, period: 140 } },
  cue: 'light',
  opening: { shaft: 'hoist-opening-shaft', curb: 'hoist-opening-curb' },
  ambient: [
    { kind: 'motes', plane: 'front', count: 14, drift: 0.4, top: 20, bottom: 200 },
    { kind: 'birds', plane: 'back', period: 240, y: 40, during: [0.8, 1.01] },
  ],
  shaft: {
    height: 716,
    seams: 'under', // the terrace stands under open sky
    layers: [
      { name: 'sp-shaft-dig-low', from: -184 }, // the Gallery's own wall goes on up
      { name: 'sp-shaft-dig', from: 32 }, // laterite, brick and niche, flagstones
      { name: 'sp-basket', x: 290, from: 300, parallax: 2 }, // the brick basket going down
      { name: 'sp-hoist-post', x: 18, parallax: 1.15, repeat: true, front: true },
      { name: 'sp-hoist-post', x: 346, parallax: 1.15, repeat: true, front: true },
    ],
  },
},
```

The two wall pictures cover `from` -184 to 716 with no gap; a gap shows the ride's flat dark. The rope
is the carrier's own (`ropes`), as a rope laid in the shaft would not slide with the hoist. Air effects
take their colours from the theme's `ambient`. Raiders seen in a passing opening can only be a painted shaft layer with `frames`.

| File                       | Size                                           | Source                                                                                                                                                                             |
| -------------------------- | ---------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `sp-hoist`, `sp-hoist-lit` | about 108 x 95, deck 96 to 100, `top` about 71 | `sp-hoist-r2b` or `-r2`. The first round's two show the deck from above and carry bricks in the fight's way                                                                        |
| `sp-shaft-dig`             | 384 x 684                                      | `sp-shaft-dig-r2b` or `-r2` (half size). Their bright **grass row and sky at the top must be cut off**: the terrace band arrives there. The niche sits mid-screen, behind the deck |
| `sp-shaft-dig-low`         | 384 x 216                                      | the lowest band of the same picture, or the Dig kit's fill. Also in the backdrop's `backTextures`                                                                                  |
| `sp-hoist-post`            | about 12 x 128, tiles down                     | `sp-tile-hoist-frame`: keep the timber, drop its brick edges                                                                                                                       |
| `sp-basket`                | about 24 x 230 with its rope                   | `sp-hoist-gear` basket, rope painted on up                                                                                                                                         |
| `sp-hoist-head` (optional) | about 252 x 150                                | none fits: `sp-hoist-gear` has wheels and capstans, no head frame. Build it from the hoist's own beam, or leave it out (`ropeTop`)                                                 |

No ride turns wheels: a `frames` layer in the shaft can, a dressing piece with `frames` can on the
ground.

## 5. Water on foot: moats, pools, shallows, strips

| What                   | Declared in the zone                                     | Looks                                                       | Does                                                                                                                            |
| ---------------------- | -------------------------------------------------------- | ----------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------- |
| moat                   | `moats: [[from, to]]`                                    | water out of sight; needs the backdrop's own scenery behind | ring out / climb out. **At most 48 wide**, one height both sides, clear of the last screen and of crates (`moat-rules.test.js`) |
| gully                  | `gullies: [[from, to]]`                                  | dark cut (`moat: 'gully'` for the picture)                  | hero can walk off the edge; hauled out on the side he faces                                                                     |
| pool                   | `[from, to, 'pool']`                                     | seen water at y 196, flat colours of the theme's `pool`     | as a moat, any width if decks cross it                                                                                          |
| open air               | `[from, to, 'air', art?]`                                | the far scenery, or a dress picture `art`                   | swallows without a splash; the hero comes back 40 px in                                                                         |
| shallows               | `shallows: [[from, to]]`                                 | the pool's water drawn over the ground's foot               | nothing: looks only, drawn **behind** fighters                                                                                  |
| wading (low ground)    | `ground` at rise -16 + a strip, see below                | water over the feet, rings round whoever stands             | nothing: no slowing (Bokor's cistern, 240 to 368 at rise -16)                                                                   |
| boat or raft as a deck | `platforms: [{ at, width, top: -4, kind, solid: true }]` | a `decks` picture on a pool                                 | does not move                                                                                                                   |

- `pool: { body, line, glint }` in the painted theme, or no pool or shallow is drawn; `poolRipples: true`
  on the backdrop adds moving dashes. Copy `specs/17-koh-ker-moat.js` (causeway, `shallows`) and
  `specs/20-banteay-srei-moat.js` (pools, a moored boat, lotus at raise 146 to 148).
- **`waterStrip`** (`ambient`): code-drawn, theme colour `ambient.cisternWater` (4 colours), wader
  rings: `{ kind: 'waterStrip', plane: 'front', from, to, surface: 188, depth: 12, shimmer, drops }`.
- **`seaStrip`** (`ambient`): a painted strip tiled in front of the fighters, from the backdrop's `fx`
  list (`assets/backdrops/<folder>/fx/`): `{ kind: 'seaStrip', plane: 'front', sprite: 'sp-moat-front-water',
from, to, surface: 196, drift: 0.1, alpha, swash?, shore? }`. Koh Rong's is 456 x 93.
- **Same water in both zones:** pools, shallows and the lake all lie at y 196. Take the theme's `pool`
  colours from `lake-front.png`, and lay a `seaStrip` cut from the same painting over the causeway, so
  the moat does not change look as he steps off the raft. The causeway starts at rise 0 at the landing.
- The causeway is a cut through the world: there is no water "beside" it to be knocked into, only
  gaps in it. The 112 w inner arm must be a `'pool'` or `'air'` span with a deck, never a plain moat.

## 6. Doors: way in and way out

- `endWall: 'samborPreiKukDoor'` and `entry: '<last road's endWall>Out'` on the mission spec. One
  entry in `DOORS` (`src/data/doors.js`) makes both kinds (`door-sprites.js`): `file`, `width`, `feetY`,
  `opening: [left, top, right, bottom]`, `steps: [foot, head]`, optional `shownPast` (default 40), all in
  sprite px, **2 a world px**.
- Art: `assets/sprites/props/doors/sambor-prei-kuk.png` and `sambor-prei-kuk-out.png` (mirrored; its
  numbers are worked out). Sizes used: 198 to 390 wide, up to 360 tall, doorway 80 px tall and pure
  black. Building seen three-quarters from the **left**, steps rising to a doorway in its left wall.
  `tools/side_doors.py --own <name>` cuts both and prints the numbers; add the painting to its
  `OWN_PAINTINGS`.
- The door stands at the end of the boss screen, cut by the screen's edge 40 px (20 w) past its
  doorway. Its picture reaches back 80 to 120 px onto the arena: keep the last 120 px level and
  clear. `bossBounds` keeps a boss off it.
- **`entry` must be the door of the mission before it in `MISSION_SPECS`** (`props-layout.test.js`,
  `missions.test.js`). On this branch that is Banteay Srei (`banteaySreiDoorOut`); `phnomDaDoorOut` does
  not exist until Phnom Da merges, and naming it throws at load. Swap it at the merge.
- "Tinted gold in code" does not exist. A road's own light is a second picture and a flag:
  `entryAtNight`/`InMist`/`AtDusk`/`AtDawn` pick `NightOut`, `MistOut`, `DuskOut`, `DawnOut`. For gold,
  `entryAtDawn: true` and a new `phnomDaDoorDawnOut` line in `door-sprites.js` with its tinted file
  needs no other code.
- The hero does not go into the door of the **last** mission in the list; he stays in triumph.
- A gate that must be smashed is another path (`<kind>Broken`, `WALL_DEBRIS`): not for us.

## 7. Engine changes, smallest first

| No  | Change                                                                                                                                                                                                                                                                                                           | Files                                                                                                                                        |
| --- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------- |
| E1  | **The raiders' boat per zone.** `raiderBoat` on the zone; `planRaiderBoat` reads it (default `speedboat`) instead of the fixed kind; `BOAT_KINDS` entries may give `wreck` and `raceSpeed` (a canoe at 1.8 to 2). Optional: two raiders a boat, by letting a raider join a boat of his side still off the screen | `layout.js` (`layoutZone`), `sim/hazards/raider-boats.js`, `data/boats.js`, `render/scene/boats.js` (`kindDrawn`), `boat-wreck.js` untouched |
| E2  | **No night birds.** Draw the egret flock and fish only where the backdrop asks (or only with the lake on the screen), or give the mission its own frames                                                                                                                                                         | `render/scene/lake-life.js`, its call in `render/draw-world.js`                                                                              |
| E3  | **A carrier that carries on.** Today the arrived hoist of lift 1 stays drawn in the Gallery as lift 2 leaves, and lift 2's own hoist already hangs there as lift 1 comes up. `carriesOn` on the first exit: do not draw it once arrived, and do not draw the next zone's carrier until its zone is reached       | `data/missions/exits.js` (`rideOptions`), `render/ride/exits.js` (`placeOf`, `drawExits`)                                                    |
| E4  | **A waiting boss seen from a lift.** Pass `waiting: true` for the arriving band                                                                                                                                                                                                                                  | `render/ride/draw-ride.js` (`drawBands`)                                                                                                     |
| E5  | A raider standing on a stump as the raft passes, who drops out of the count when he is off the screen                                                                                                                                                                                                            | `layout.js`, `sim/stage/zones.js`, `spawn-enemy.js`: not worth it                                                                            |
| E6  | **A fight on a deck that really moves:** a one-screen zone whose shaft layers scroll down by the tick, raiders who step on over open air, falls that come back onto the deck, and rides either side that keep their speed                                                                                        | `render/scene/zone-scenes.js`, `layout.js`, `spawn-enemy.js`, `moat.js` (`bankBeside`), `ride-motion.js`, new tests: a feature of its own    |

Without E3 the two-ride hoist shows a second hoist for a few seconds: do not ship it without. E1 is
the only one the raft needs. Each wants a unit test beside its file. Phnom Da needs E1 too
(`pd-raider-boats`), and both sessions add to `BOAT_KINDS`, `lake-sprites.js`, `lakes.test.js` and
`landings.test.js`: agree who lands E1 and E2 first.

## 8. Making it clearly not Phnom Da

Phnom Da: one 112 w ferry on the village's rope, dusk rain front, one boat then two, logs drifting
down; a plank cover that water breaks, flood and bats; one hoist ride with the flood climbing under it.

| Crossing | Ours, with what the engine has                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| -------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| raft     | **A raft train: two rafts on one rope**, `boats: ['spBrickRaft', 'spRaft']`, 26 px apart, the gap breathing between 12 and 44 px: a jump inside the fight, no code beyond E1. The second is the same painting with a brick stack at its far end. Water `[96, 944]`, `screens: 2.875`, 16.4 s (checked). Bright, still, no `drift`, no `gyro`, no rain; lotus, egret (E2), the tower growing ahead; canoes on both ends at once, silent, with paddles not engines |
| fall     | Told long before: `cracked: true` shows the seam from the first step into the zone, roots strike it in the last wave, `brace: 48`, a dry fall in gold dust and daylight (`fall-light`), roots in front. No water, no bats                                                                                                                                                                                                                                        |
| hoist    | **It stops.** Short lift, the Gallery fight, then a long quiet lift through the temple's four layers with a jolt as the basket passes. Theirs never stops and is chased from below. If only one hoist may stay, drop ours for a walked scaffold (`sp-scaffold`), as the plan offers: the zone then ends by walking, with no exit                                                                                                                                 |

If the raft must go too, delete the zone: the Dry Forest then ends on foot, and the causeway's first
gap is a `'pool'` with the pier stumps as `platforms`.

## 9. Checks before calling a crossing done

- `test/support/ride-game.js` (`clearedZoneGame`, `stand`) drives an exit; copy
  `test/integration/sim/banteay-srei-route.test.js` for a walked route with its rides.
- A data test that every picture named in `rides` exists, as the end of `bokor-rides.test.js`: a
  missing ride picture fails silently, the ride just draws without it.
- The map tour (`dev/tour`) scrubs along a ride (`ride-preview.js`), so joins can be looked at one
  frame at a time. It does not sail a raft: look at that in play.
- First and last frames: what stands behind the last screen must be the shaft's first rows, and the
  ride's last frame must equal the zone it lands in (layers with `ride: false` need `carryLayers`).
