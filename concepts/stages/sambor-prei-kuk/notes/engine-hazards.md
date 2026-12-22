# Engine notes: things that fall, break and bite

Read from the code at `745beed1`. Paths are under `apps/web/games/steel-and-dust-2/` (then `steel-and-dust/`). "w" is a world
pixel. `VIEW 384 × 216`, `GROUND_Y 184`, 60 ticks a second, screen pixels are 2 to a w. Items marked
**[ran]** were checked by running the real sim from a scratch script; the rest was read.

## 0. The short list of what the plan has wrong

1. **112 w is not too wide to jump.** A running jump clears 72 w; a jump and an air dash clear 120 w
   between level banks **[ran]**, and a hit in the air gives the dash back. The Fig Ruin's 64 w split
   is a plain jump; the moat arm (112) is a jump and a dash. A gap that must be bridged needs
   144 w or more, or a far bank higher than the near one. Else call the bridges what they are: the
   easy way.
2. **A knocked prop's block does not stay as a step.** It lies there as `rested` art with no platform
   (`test/unit/sim/root-hazards.test.js` asserts it). See 2.2 for the change.
3. **Raiders leap to their death at a wide moat.** `planLeap` never checks the width: every raider on
   the wrong side of a 112–128 w moat leaps, falls short and is a "Ring out!" (+200) **[ran]**. A wave
   near an unbridged arm must come `from` the hero's side.
4. **Raiders in the ravine's bed cannot reach a hero 64 w above** (hop reach is 48) and stand under him
   for ever, so the zone never clears **[ran]**; those on the rim walk off it into the bed when he is
   across. The deck needs `roof: true`, which lets them leap up
   through it, and the bed needs steps out.
5. **A tree falls the way it is struck**, not "the way it leans"; it must stand on 128 level w either
   side and never becomes floor. The gully's tree is a topple with one "shore", not `trees`.
6. **Root strikes run in a zone's last wave only**, never in wave 1 or 2, and all through a boss fight,
   not from phase two.
7. **There is no loose loot in a spec**, only `breakables`, raiders and the boss's chest. Use a jar.
8. **No raider can be spawned on a roof or shelf** at a wave's start. Ranged ones climb there.
9. **Nothing in the game is drawn rotated.** There is no `context.rotate` in `src/`; slants are frames.
10. Some paintings do not fit the play (section 4.8).

## 1. How every hazard is wired

| Step             | File                                                                                                                                         | What to add                                                             |
| ---------------- | -------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------- |
| spec → road      | `src/data/missions/hazards-layout.js` `layoutRoadProps` (72 of 150 lines)                                                                    | the key; simple ones use `layoutOnRoad`: an offset or `[offset, raise]` |
| run state        | `src/sim/hazards/road-hazards.js` `createRoadHazards`, `updateRoadHazards` (76 of 150)                                                       | `create…(mission.x)`, `update…(game)`                                   |
| struck by a blow | `src/sim/hazards/road-props.js` `strikeRoad(game, area, direction, struck)` or `lake-strikes.js` `strikeProps`                               | the `…In(game, area)` call                                              |
| drawing          | behind the fighters: `src/render/draw-world.js` (145 of 150 lines!) or `scene/road-props.js` `drawRoadProps`; over them: `drawOverheadProps` | the `draw…` call                                                        |
| sounds           | `src/audio/live/hazard-sounds.js`, `trap-sounds.js`; gathered in `live-sounds.js`; names listed in `test/unit/audio/live-sounds.test.js`     | `game.io.sfx(name, big, { x, vol })`                                    |

- `strikeRoad` is called by a **hero's** swing (`combat/resolve-hits.js`), a player-side shot
  (`projectiles.js`) and a player-side shockwave (`shockwaves.js`). Raiders' and bosses' blows never
  touch props. `struck` is the swing's `hitTargets` set, or null for shots and waves, so a prop that
  takes several blows needs a cooldown of its own.
- A hazard hits through `hazardAttacker({ x, direction, side }, weaponId)` and `applyHit`. On a raider
  pass `side: 'player'` (it scores and builds the combo), on a hero `side: 'enemy'`.
- Skip `target.entering`, and use `hurtBox(target)`: null for ko, removed, vanished or surfacing.
- State lives on `game`; `createRoadHazards` rebuilds it as a mission starts. Continue keeps it.
- Heights: spec rises count up from the road (`top: 48` is `y = 184 - 48`).
- Limits: a file 150 lines, a function 40, complexity 10, depth 3, 4 parameters. No hex in `src/`
  outside `src/art/`. Particle helpers `addDust`/`addSparks` draw `Math.random()` (fine in a new
  mission); `burstLeaves`, `burstGrit`, `puffSoil` draw the seeded `fxRandom`.

**Tests that pin a hazard to named roads** and fail the moment Sambor uses it; extend the list:

| Key                                     | Test under `test/unit/data/`                   | It says today                                                     |
| --------------------------------------- | ---------------------------------------------- | ----------------------------------------------------------------- |
| `trees`                                 | `trees-layout.test.js`                         | only the five forests; level 128 w each side; no deck within 32 w |
| `nests`                                 | `nests-layout.test.js`                         | only the five forests, one or two each; 60 w from zone walls      |
| `slabs`                                 | `slabs-layout.test.js`                         | only the Bayon's gallery                                          |
| `towers`                                | `towers-layout.test.js`                        | only the Bayon                                                    |
| `spikeTraps`, `boulders`                | `spike-traps-layout`, `temple-boulders-layout` | only the Mirage Temple                                            |
| `campfires`                             | `campfires-layout.test.js`                     | `CAMPS` = Raider Camp, Koh Rong, Banteay Srei                     |
| `moats`, `gullies` not `'air'`/`'pool'` | `moat-rules.test.js`                           | 48 w at most, by name. A wide arm must be `'pool'`                |
| the count of missions                   | `missions.test.js`                             | "twenty", and the order of themes                                 |

Kegs, breakables, fences, covers, falling blocks, props, root strikes and planks have no road list.

## 2. Each hazard

### 2.1 Falling blocks: `fallingBlocks`

```js
fallingBlocks: [
  { at: 208, trigger: 140, stays: true }, // Ta Prohm: hangs in a root, stays as a 32 w step
  { at: 616, trigger: 580 },              // shatters
],
```

- Layout `root-hazards-layout.js` `layoutFallingBlocks`: `ceiling` = the lowest underside of the zone's
  `blocks` over it, or the top of the view; `floor` = the ground there.
- Sim `falling-blocks.js`: `hanging` → (the **lead hero's** x passes `trigger`) `warning` 45 ticks (66
  if it stays) → `falling` (gravity 0.35) → `landed` | `rested` | `gone`. It strikes 14 w each side of
  `at`, 48 high: raider 60, hero 18 (`STONE_HIT`, `src/data/towers.js`).
- One that stays pushes `{ x, y, width: 32, kind: 'fallenBlock' }` onto `game.terrain.platforms`. **This
  is the pattern for a fallen thing that becomes floor.** It is not `afloat`, so down + jump drops
  through it.
- Art `scene/falling-blocks.js`, named in the backdrop as dress pieces:
  `fallingBlocks: { hanger, open, block, shatter, prop, propFallen, propStone, glow, warn }`. A block
  that stays hangs 58 w (`held`) under its ceiling, so the hanger picture must be 58 tall. Without
  `shatter`, and on a kit with a block tile and `bricks`, the ceiling's own brick falls and leaves a
  hole, which needs a back wall behind it (tested in `ta-prohm-scenes.test.js`).
- It is drawn up to 40 px off the screen, one with `crumbs` up to 90 (its dust rolls that far): older
  roads have no crumbs, so their recorded runs keep every call. **[done]**
- **Impossible today:** loose brickwork that falls when struck or hooked (the court's wall). Only the
  trigger's x drops it. Smallest change: a spec flag `struck: true`; in `lake-strikes.js` a blow on its
  hanging box sets `state: 'warning'`; the hauler's move calls the same export.

### 2.2 Timber props: `timberProps`

```js
timberProps: [{ at: 938 }],
```

- `timber-props.js`: `standing` → one blow → `fallen`. Box 20 × 55 w. `knockProp` pushes a `propped`
  falling block from 40 w up that strikes 36 w each side (`reach`), then rests. Sounds: `timber`, then
  `break`. Struck from `lake-strikes.js` `strikeProps`.
- **`warns: true` gives a prop a warning, and is on for both of the Dig's. [done]** One blow → `giving`
  for 36 ticks (`PROP_WARN`): `creak`, a puff and dust running from under the block, a lean of one
  pixel and then two, and the floor the block will strike blinks red until it is down
  (`scene/timber-props.js`, `scene/danger-mark.js`). Then it lets go as before; the block takes 15 ticks
  more. It takes no second blow, and raiders who wait under it do not look up (`loiter.js`).
- A prop with a `size` strikes half its width each side (20 for the Dig's 40 × 32), one without 36 as
  Ta Prohm's does. Ta Prohm's prop has neither key, so its recorded run is as it was.
- A prop holds only its own block. It has no height, no owner and no second effect, so a shore of a
  leaning tower cannot be one. Use the topple's own shores (section 4).
- Every zone uses the backdrop's one set of pictures (`prop`, `propFallen`, `propStone`).
- **To make the Dig's block stay as a step** (`{ at, stays: true }`), four small edits:
  `layoutTimberProps` passes `stays`; `knockProp` passes it on; `hangsAt` must not add `held` to a
  `propped` block (else it lands at once); `hangerOf` in the renderer must skip `propped` ones. Then
  `land` pushes the deck and `blockPicture` already picks `propStone`. The deck is 32 w; the plan's
  block is 28 × 24, so take its size from the prop (`size`) or paint 32 × 32.

### 2.3 Trees: `trees: [634]` or `[[634, raise]]`

- `src/data/trees.js`, `sim/hazards/trees.js`: `standing` → `creaking` 20 → `falling` 8 → `fallen`, in
  the direction of the blow. Trunk box 16 × 104. It strikes 8 to 124 w from the stump, 36 high, once, as
  it lands: raider 60, hero 20. Then it is scenery.
- Art: one shared strip `assets/sprites/fx/deadTree.png` (4 frames of 169 × 117, scale 2, `SET_IN` 4).
  No per-mission art. Tests: `test/unit/sim/trees.test.js`, `regression/bugs/felled-trunk-floating`.

### 2.4 Towers: `towers: [955]`

- `towers.js` + `tower-stones.js`: one blow, 36 ticks, it is gone and four stones drop on marked spots over
  192 w (raider 60, hero 18). Art `fx/faceTower.png`, a Bayon face. No use for a bridge, but its red
  marks (`drawStoneMark`) are the model for warning whoever is under a topple.

### 2.5 Cracked slab: `slabs: [400]`

- `slabs.js`, `slab-fall.js`: 72 w wide, flush. Cracked by a hero's **dive** or a raider thrown or
  knocked out onto it; 30 ticks later it breaks. Raiders on it are out (+200), a hero takes 14, never
  the last point, and is thrown out on the nearer edge.
- The hole is only a picture: afterwards it is walkable rubble. "Into a shallow pit" does not exist.
- Art is fixed: `fx/crackedFloor.png`, 4 frames of 102 × 58, anchor (51, 16), scale 1.5. Own art needs a
  sprite name per mission (like `lakeProps`) in `scene/slabs.js`, and an entry in `fx-sprites.js`.

### 2.6 Planks that give way: `fallingPlanks: [340]` (the loose bridge section)

- `falling-planks.js`: always 64 w wide (`FALLING_PLANKS.width`), an `afloat` deck. A **hero** standing
  on it starts 50 ticks of red blinking, then it goes for good. Raiders cross freely.
- Its height is the **ground** just left of it (`x - 33`). In the middle of a rope bridge that is the
  bed, 64 w too low. Smallest change: accept `[at, raise]` in `layoutLakeProps` (`bankBeside`). The
  plan's one-block section must become 64 w, or `width` must come from the spec.
- Art: `lakeProps` set → `planks` sheet, 3 frames of 66 × 87, anchor (33, 8).

### 2.7 Crumble and the floor that breaks

- `crumble: { platform: 0, block: 0, below: 0.5, warn: 120 }` on a **boss** zone: a tile deck and its
  block leave at a share of the boss's health (`crumbles.js`). It makes a **new** platform list so the
  tiled picture is laid again. Only for decks with `kind: 'tile'`.

### 2.8 Root strikes: `rootStrikes`

```js
rootStrikes: [{ at: 1120, every: 260, first: 120, glow: 'amber' }],
```

- `root-strikes.js` plants a `figRoot` projectile (12 damage, 18 × 38 w box, ticks 8–24 of its strip)
  under a crack that glows 40 ticks first. `glow` is `'amber'` or left out (gold).
- Runs only while `stage.waveIndex === lastWave`, an arena is set and a raider stands. It hits **heroes
  only** and follows `groundAt`, never a deck: under a topple's deck it bursts in the bed.
- Changes the plan needs, all in `layoutRootStrikes` and `isLockWaveFighting`: `wave: 0` to name a wave,
  and `below: 0.5` to wait for the boss's health. Own art: `drawFigRoot` in
  `render/fx/bayon-hazards.js` names `figRoot` outright; pass `root.sprite ?? 'figRoot'`, with an
  `FX_SPRITES` entry of 8 frames × 4 ticks (the painting has 4 frames; hold each twice).

### 2.9 Nests and bees: `nests: [740]` or `[[656, 32]]`

- `nests.js`, `hornets.js`: hangs 64 w over its `y`, body 20 × 20. Knocked down by a blow that reaches it
  (a jump attack) or a raider launched up into it. 16 ticks of sway, it drops, breaks, and six hornets
  sting **whoever is closest, raiders too** (2 damage a sting, 270 ticks, 120 w from the nest). So the
  plan's open question is already answered: they do.
- A raise lifts where it breaks as well: `[656, 32]` breaks in the air at +32. Raise it only over a deck.
- The tree it hangs from is cut from the backdrop's `layers` and `nestTree`. A tile road has
  `layers: []`, so only the nest is drawn: set a bough as dressing over it.
- Art is fixed (`fx/hornetNest.png`, 3 frames 89 × 72). The comb needs a sprite name per mission in
  `scene/nests.js`. Honeycomb falling as health does not exist: call `spawnPiece(game, { kind: 'apple',
… })` in `breakOpen`, or `spillPieces`.

### 2.10 Spikes, kegs, campfires, boulders

| Spec                | Files                             | Rules                                                                                                                                                                                        |
| ------------------- | --------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `spikeTraps: [366]` | `spike-traps.js`, `spike-beat.js` | three tiles 114 w wide; beat 84 rest, 36 warn, 4 + 30 + 14 up; raider 48, hero 14. Level road                                                                                                |
| `kegs: [420, 650]`  | `kegs.js`, `keg-blast.js`         | a blow lights it (40 ticks), a thrown raider 10; reach 42 w, 60 up; raider 60, hero 18; chains. A blast does **not** knock shores or props                                                   |
| `campfires: [570]`  | `campfires.js`                    | 22 × 26 w; raiders burn 240 ticks, a hero is singed 6 every 40                                                                                                                               |
| `oilFires: [500]`   | `oil-fires-layout.js`             | the same, undrawn: set your own fire as dressing                                                                                                                                             |
| `boulders: [340]`   | `temple-boulders.js`              | loosed once the hero passes; rolls **from the right edge to the left** at 3 w a tick, climbs 8 w steps, breaks on more; raider 50, hero 16. Its test wants an unbroken way across the screen |

### 2.11 Breakables and fences

```js
breakables: [
  [80, 'crate'],            // on the ground
  [748, 'jar', 'top'],      // on the highest deck over the spot
  [300, 'jar', 'top', 4],   // and lifted 4
],
fences: [660],              // 3 blows; holds fighters on their side; [at, raise]
```

- Kinds (`BREAKABLE_KINDS`, `src/data/lake-hazards.js`): `jar` 3 coins; `crate` apple, 2 coins;
  `basket` 2 coins, apple; `barrel` (2 blows) 3 coins, gem; `sack` apple, 2 coins. `barrel` and `sack`
  share frame 6, so a road has one or the other. Each is worth 50 points.
- Art: `lakeProps: 'kohKer'` on the mission picks a set in `LAKE_PROP_SETS` (`lake-sprites.js`): a sheet
  of 8 frames 48 × 30 (whole, broken × 4), anchor (24, 29) in `road-prop-sprites.js`; a 3-frame `fence`; a
  3-frame `planks`. A new set `samborPreiKuk` needs all three names.
- `'top'` is worked out at layout, before any topple falls. Loot meant for the fallen deck must be set
  with a number, and would hang in the air until then: put it at the far bank or under the bridge.
- A palisade is a `fence`. It opens to three blows at any time; the zone's locked arena is what holds
  the hero until the wave is down.

## 3. Raiders in hiding, waves, loot

### 3.1 Covers and tells

```js
// 22-sambor-prei-kuk-tells.js, after 18-bokor-life.js's CROW_TELL (a bird that takes off first)
export const DOVE_TELL = {
  sprite: 'dove-tell',     // dress piece with frames; frame 0 rests, the rest twitch
  period: 120, twitch: 8,  // ticks
  glintRange: 120,
  burst: 'leaves',         // or 'grit': the theme's ambient.leaves or debris colours
  flush: 'dove-flight', flushTicks: 6, flushRise: 0.6,
  flees: true,             // it goes as he gathers himself, 22 ticks before the leap
};
export const cover = (at, name) => [at, ...COVERS[name]];
const COVERS = { cart: ['hide-cart', { width: 75, height: 40, tuft: [-6, 2] }] };
// in the zone
covers: [cover(256, 'cart')],
waves: [{ ...hideIn(['assassin', 'knife', 'grunt'], { cover: 256, tell: DOVE_TELL }), at: 200 }],
```

- `cover` must equal a cover's offset, or list several (`[520, 640]`, one is picked each play with
  `Math.random`). Only the wave's **first** kind hides; the others walk in.
- Options: `where` (raise, or `'top'`), `tuft: [dx, dy]`, `stir: true` (shakes, he rises from behind it),
  `sprung: 'piece'` (part flies off), `rise`. Width ≥ 30 and height ≥ 36 (tested for Banteay Srei).
- Timings (`src/data/ambush.js` `HIDE`): 70 w reach, 22 ready, alone 90. A blow on the cover knocks him
  out dazed. A cover is **not solid**: fighters pass in front of it. "Cover from bricks" does not exist.
- `coverAt` takes the nearest cover to the named x, so two covers within a few w confuse it.
- The topple's crush does not reach a hider: call `strikeCoversIn(game, area)` as it lands.
- Files: `covers.js`, `cover-leap.js`, `cover-waves.js`, `render/scene/cover-tells.js`, `cover-stir.js`.
  Tests: `covers-layout`, `covers`, `hide-ambush`; copy `banteay-srei.test.js` for the mission's own.

### 3.2 Waves

```js
waves: [
  ['grunt', 'knife'],                                            // spread evenly
  { kinds: ['shield', 'sling'], at: 610, from: 'right' },        // at: hero's x that calls it
  { ...hideIn(['lurker'], { cover: 800, tell }), at: 780 },
  dropIn(['assassin', 'knife']),                                 // also burrowIn, boatIn
],
reinforcements: ['knife', 'assassin', 'bomber'],                 // the boss calls one every 420 ticks
```

- `at` is an offset where the **lead hero** calls the wave. In a zone of several screens it comes once
  one raider or fewer stands; on one screen when none does. The **last** wave locks the camera to the
  screen the hero is on then: it needs 112 level w with no water around its `at` (`tile-road-rules`).
- A wave raider walks in from the screen's edge on `groundAt` (never a deck), left, right, left …
  unless `from`. The side flips only if water lies within 28 w of that edge, bridged or not.
- Ranged raiders (`sling`, `bomber`, `sentry`, `roller`) climb a deck that is 9–48 w over them, within
  120 w, not `afloat`, with the hero at throwing distance. That is the only way onto a wall top.
- **To stand a Brick Hod on the wall from the start** (new): a wave's `standing: [[kind, at]]`;
  `spreadWaves` adds the zone's left; `releaseWave` queues them with `standsAt`; `spawnFromQueue` calls
  `spawnRaiderAt(game, kind, { x, y: floorBelow(terrain, x, -Infinity) })`. Files `layout.js`,
  `zones.js`, `spawn-enemy.js`; also add the kinds to `mission-enemies.js`, or their sheet loads late.
- No wave waits for a prop, and no prop for a wave.
- Health, for the crush: grunt 36, knife 32, sling 28, assassin 34, vineman 34, bomber 40, shield 64,
  juggernaut 90, khla 320 + 4 % a mission.

### 3.3 Loot

- A raider pays with chance 0.4 (1–3 coins, gem 0.15) and an apple 0.06; a boss leaves a chest. A
  crate spot lies before each walked zone and at `left + 444` in a wide one, and takes the mission's
  `crates` in turn; only a `'ration'` is ever set, as weapon crates are off.
- A piece blinks out after 300 ticks, and is taken by touch. It falls through to the first floor under
  it, so loot spilled in a gap before the bridge falls stays in the bed, and over water it is lost.
- **Loot on a ride. [done]** What was wrong: `stepRide` never ran `updateLoot`, so coins and chests froze,
  even in the air, and `drawFighters` drew them in the heroes' own layer, which stands still on the
  screen. The chest the critic saw came from the tour: its autopilot knocked out the lions waiting at the
  top on the ride's first tick (`dev/tour/src/autopilot/drive.js`; it now leaves everybody alone on a
  ride), and their chest hung over the Gallery until the hoist was up. Now (`sim/stage/ride-loot.js`), on
  every fall and lift of every mission: what lies on the carrier, or on the floor about to give, goes to
  the heroes as they set off; the rest falls, rolls and fades on the screen it was dropped on, is drawn in
  that zone's band (`fighters-on-road.js`, `riders: false`) and so goes out of sight with it, and is
  dropped as the heroes arrive.

## 4. The topple

### 4.1 What the player sees, in ticks

| State      | Ticks                 | Sim                              | Picture and sound                                                                                                                   |
| ---------- | --------------------- | -------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------- |
| `standing` | —                     | shores can be struck             | upright or leaning 8–12°, two shores                                                                                                |
| `leaning`  | until the last shore  | after the first of two           | leans 4–5° more, rocks 1 px for 20 ticks; `timber`, `creak`; grit trickles on. The floor under it blinks red along its whole length |
| `giving`   | 22, or its own `give` | the last shore is out: get clear | shudders; `creak`                                                                                                                   |
| `falling`  | 34                    | nothing yet                      | angle = lean + (90 − lean) · t^2.2: slow, then all at once                                                                          |
| `down`     | for ever              | crush once, deck in              | dust along its length, `shake(6, 22)`, `boom` + `crumble`, chunks, doves, leaves                                                    |

22 + 34 = 56 ticks, under a second. **[done]** The moat's shell, the Ravine's tower and the Fig Ruin's pier
say `give: 36` in their specs (70 ticks in all), as their beds are walled at both ends and the way out is a
jump; the forest's tree and the terrace's piers keep 22. `giveOf(topple)` in `src/data/topples.js` is read
by the clock, the shake, the two giving pictures (8/22 of it for the first), the red floor and
`last-fall.js`. The red floor (`scene/topple-danger.js`) shows from the first shore out until it is down,
over the fallen timbers, and on the water where the bed is waded in: at the bed the moat's painted water
hid it altogether. One shore only: `standing` → `giving`. After a shore goes the rest
cannot be struck for 24 ticks (`guard`), so one swing, or one shockwave, never takes both and the warning
is always seen.

### 4.2 In a spec

```js
topples: [
  // the Ravine; the moat's inner arm [592, 704, 'pool']; the Fig Ruin's split
  { at: 336, top: 48, length: 128, look: 'tower', deck: 'spTowerBridge', shores: [{ at: 376 }, { at: 424 }] },
  { at: 592, top: 32, length: 112, foot: -16, look: 'shell', deck: 'spShellBridge', shores: [{ at: 556 }, { at: 582 }] },
  { at: 560, top: 48, length: 64, look: 'pier', deck: 'spPierBridge', shores: [{ at: 536 }] },
  // the Lion Terrace: no deck, rubble, one falls left
  { at: 120, top: 0, length: 70, look: 'terracePier', shores: [{ at: 136 }] },
  { at: 248, top: 0, length: 70, look: 'terracePier', direction: -1, shores: [{ at: 232 }] },
],
```

- `at` is the gap's near edge, where the deck starts, and `length` reaches the far one; `foot` only moves
  the standing picture; `top` is the walk line's rise. Both banks must be within 8 w of `top`.
- A shore stands on the ground under its own `at`. Two shores closer than 20 w are one target.
- A shore over a dry gap stands in the **bed**. Over water it has no floor: the shell's stand on the bank.
- The dead tree has no shore: give it one at its own trunk and no shore picture, so a blow fells it.
- `direction` defaults to 1: every bridge falls right.

### 4.3 The sim (ran as a prototype on the real engine)

New: `src/data/topples.js` (numbers), `src/data/missions/topples-layout.js`, and in `src/sim/hazards/`
`topples.js` (state, shores, clock) and `topple-crush.js` (who is hit, the landing's effects).

```js
export const TOPPLE = { guard: 24, give: 22, fall: 34, over: 36, under: 72, dustEvery: 16 };
export const SHORE = { halfWidth: 10, height: 55 };
export const TOPPLE_HIT = {
  raider: { damage: 120, knockback: [1.4, -2.6], knockdown: true, hitstop: 10, hitstun: 30 },
  boss: { damage: 24, knockback: [0, 0], hitstop: 12, hitstun: 30 },
  hero: { damage: 20, knockback: [1.4, -2.6], knockdown: true, hitstop: 8, hitstun: 26 },
};

export function strikeShoresIn(game, area) {
  for (const topple of game.topples ?? []) {
    const shore = topple.guard ? null : topple.shores.find((one) => standsIn(one, area));
    if (shore) {
      knockShore(game, topple, shore);
    }
  }
}
```

`land(game, topple)`: for each `hurtBox` in the span, from 36 w over the deck to 72 w under it and not
`entering`, `applyHit`; `strikeCoversIn`; then, if it has a `deck`,
`game.terrain.platforms.push({ x, y, width: length, kind: deck, afloat: true, roof: true })`; dust every
16 w; shake; sounds; `topple.landedAt = game.tickCount`.

**[ran]**, the Ravine's numbers (rims +48, bed −16, 128 w, shores at 360 and 410), a hero striking
with his own light attack: leaning at tick 6, giving at 38, falling at 59, down at 93; a juggernaut (90)
and a shield (64) in the bed both knocked out; the hero under it 100 → 80; then he walked the deck at +48
from rim to stack without a dip.

Why each choice:

- **Push, never replace.** The tiled ground's picture is kept by the identity of `terrain.platforms`
  (`tile-stretches.js` `laidStretch`). A new list lays every stretch in view again: a hitch at the
  mission's best moment. Pushing keeps it, and `drawDecks` reads the live list, so the bridge shows by
  itself.
- **`terrainFor` must give the road its own list**, or the push lands in the shared mission and the bridge
  is already down on the next run. Add `topples` to its test in `reset-run.js`, and to `runOwn` the decks
  of those already down (the tour's editor calls it in the middle of a run).
- **`afloat: true`** is what the engine calls solid: no drop-through, and never chosen as a perch.
- **`roof: true`** is what lets raiders in the bed leap 64 w up to a hero on the deck; without it they
  never reach him **[ran, five kinds]**. It works only while he is on the deck, not on the stack.
- **120 damage**, not the usual 60: 60 leaves a Shore Man (90) standing under a fallen tower.
- Platforms catch only what comes down onto them, so whoever survives in the bed is never stuck in the
  deck, and heads never bump it.
- The height table and `terrain.water` do not change. `wadesIn`, `planLeap` and `updateMoat` all look at
  the deck first, so walking over water on it is safe **[ran]**.

### 4.4 Modules to touch

| File                                                  | Change                                                                                                                                        |
| ----------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------- |
| `src/data/missions/hazards-layout.js`                 | `topples: layoutTopples(zoneSpecs, zones, terrain)`                                                                                           |
| `src/sim/hazards/road-hazards.js`                     | `createTopples`, `updateTopples`                                                                                                              |
| `src/sim/hazards/road-props.js`                       | `strikeShoresIn(game, area)` in `strikeRoad`                                                                                                  |
| `src/sim/reset-run.js`                                | `terrainFor` as above                                                                                                                         |
| `src/render/scene/topples.js` (new)                   | `drawTopples` (standing, leaning, shores, the red floor), `drawFallingTopples`                                                                |
| `src/render/scene/road-props.js`                      | call both: the first in `drawRoadProps`, the second in `drawOverheadProps`. Pass `backdrop` in from `draw-world.js`, which has 5 lines left   |
| `src/render/scene/painted-backdrop.js` `loadTileRoad` | `topples: spec.topples ?? null` (names, as `fallingBlocks`)                                                                                   |
| `src/render/scene/ground.js` `sinceFlush`             | also count `topple.landedAt`: doves set as dressing with `flies` go up, and pieces with `wakes: 'flush'` (the oxen) startle, with no new code |
| `src/audio/live/hazard-sounds.js`                     | `towerFall` (a long `thump`, `crunch`, bricks rattling); add it to `live-sounds.test.js`. Until then `boom` + `crumble` + `timber`            |
| `src/data/backdrops/sambor-prei-kuk*.js`              | `decks: { spTowerBridge: { file, walk } }`, `dress` for the frames and shores, `topples: { tower: { … } }`                                    |
| `src/art/fx-colors.js`                                | a brick and a brick-dust colour (there is none; `rootDust` is olive)                                                                          |

### 4.5 Drawing the fall

Do not call `context.rotate`: at two screen pixels a w it puts brick pixels off the grid, which
`regression/bugs/boss-effects-off-grid.test.js` exists to stop for bosses. Bake it: a script in
`concepts/stages/sambor-prei-kuk/scripts/` turns the cleaned upright picture about its foot with nearest
sampling, at 1 px to 1 w, into frames on one canvas with one hinge pixel.

```js
topples: {
  tower: {
    foot: [40, 176],                       // the hinge in every frame, in px
    standing: 'topple-tower-0', leaning: 'topple-tower-1',
    falling: ['topple-tower-2', 'topple-tower-3', 'topple-tower-4', 'topple-tower-5', 'topple-tower-6'],
    shore: 'shore', shoreFallen: 'shore-fallen',
  },
},
```

- Angles 8, 13, then 20, 32, 48, 66, 82. Pick the frame whose angle is next under the sim's angle, so the
  last ones show for 2–3 ticks each. A tower canvas is about 190 × 180 px: seven frames are under 1 MB.
- The last frame and the deck picture are two paintings: play the bursts on the landing tick to hide the swap.
- `drawDecks` centres the picture on the span: the 135 w tower on a 128 w deck hangs 3–4 w past each end.
  Pad the PNG if the foot must overlap the rim by more. `walk` is the picture row the feet stand on.
- The deck is drawn with the ground, so **fighters in the bed are drawn in front of the bridge**. With the
  tower 44 w thick and the deck 64 w over the bed, only 20 w stay clear under it; a raider is 32–40 tall.
  It reads as fighting beside it, not under it. Lower the bed, thin the tower's underside to 24 w, or lay
  that underside over the fighters in `drawOverheadProps`.
- Pool water is drawn after the decks, so the shell's belly sinks into the moat for nothing.
- Dust: `addBurst(game, { sprite, x, y, scale })` along the length every 40 w. `rockBurst` (104 × 140,
  8 frames) stands in. A strip of our own goes into `src/data/fx-sprites.js` and `assets/sprites/fx/`; it
  is drawn as plain alpha, so turn the black of `sp-fx-dust-burst` into alpha first.
- Leaves: `burstLeaves`. Chunks: `kind: 'chunk'` particles, as `keg-blast.js` `scatterStaves` makes them.

### 4.6 The pier on a lion

- `deck` left out: it lands, strikes, shows a rubble frame and adds no floor.
- **A boss is not stunned by a hit.** His armour or his juggle takes it. After the hit lands and he is not
  `ko`, set `vx = 0` and `startMove(game, boss, boss.def.crushed)`, as `sun-curse.js` `watchJars` does.
  `crushed: 'pinned'` goes on the type; the move is `defineMove({ name: 'Pinned', frames: [0, 180, 20],
damage: 0, hitbox: null, quiet: true, exposed: true, strip: 'hurt', stars: { every: 16, up: 38 } })`.
  `exposed` already means double damage and no flinching. **[ran]** on `khla` with Ironhorn's `dazed`:
  320 → 296, in the move for 123 ticks, then on.
- The `khla` sheet has no `dazed` strip (it has idle, walk, attack, hurt, ko, slam, pounce, roar, charge,
  leap, dive): name `hurt` or `dive`, or it draws nothing useful.
- A lion that `vanish`es has no hurt box, and stone is best made the same way, so a pier wasted on stone
  does nothing. That is right, but the player loses one of two chances: let the shore be struck only while
  a lion is awake, or stand the pier up again after a while.
- **[done]** Shores on a boss's ground (`forBoss`) hold until he has stepped 8 px off his plinth
  (`ai.home`), or for 120 ticks after he is met (`KEPT` in `src/data/topples.js`). The first lion leaves
  its own about 60 to 80 ticks after it wakes. A blow before that puffs dust from the shore with a dull
  knock, once in 12 ticks. His roar is not held back.
- "A roar brings a pier down": in the roar's cue (`src/sim/bosses/khla.js` `roar`), for the first standing
  topple within `reach`, knock its last shore. Export `knockLastShore(game, topple)`.
- Piers at 7 and 15 with 70 w of fall: the right one must fall left, or it lands on the plinth.

### 4.7 Who else must know

| Who                             | Today                                                                                                                                                                                              | Change                                                                                                                                                                                                                                                                                                                 |
| ------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Raiders                         | cross the deck on foot **[ran, five kinds]**; ranged ones stop at range                                                                                                                            | none. Before it falls: item 3 of section 0                                                                                                                                                                                                                                                                             |
| Co-op, one device               | both heroes are in `game.fighters`; the crush hits both; either may strike                                                                                                                         | none. Two heroes on two sides of a gap: the camera holds both on one screen, and either side's shore works                                                                                                                                                                                                             |
| Teleports                       | `placeOnGround` puts a fighter on `groundAt`, the bed, not the deck                                                                                                                                | an `assassin` or `monk` that blinks (`blink: true`) onto the span lands in the bed or the moat, and the Warden's hook (`chain-pull.js` `dragIn`), the model for the Rope Hauler's, drags a hero off the deck. Use `floorBelow(terrain, x, y)` in both; that touches older runs, so only where a deck is under the feet |
| Online, saves                   | there is no netcode in the sim: `src/online/` is the leaderboard and the phone pad (input only); a run is saved only as a mission starts                                                           | nothing                                                                                                                                                                                                                                                                                                                |
| Recorded runs                   | `test/support/snapshot.js` holds no hazards; old fixtures do not move, since `game.topples` is empty there and no draw call is added                                                               | snapshot `topples` only when there are any (`...(game.topples?.length && …)`), or every fixture changes                                                                                                                                                                                                                |
| The test bot                    | `test/support/bot.js` strikes only raiders. At a wide moat it jumps in, is hauled out on the near bank and does it again until the run ends                                                        | add `shore` to `observe()` in `game-driver.js` (nearest standing shore of a topple ahead) and, with no raider about, walk to it and strike                                                                                                                                                                             |
| Route tests                     | `route-walker.js`; the Banteay Srei test's `walkRight` reads `floorBelow`, so it sees decks (Koh Ker's reads `groundAt` and does not)                                                              | copy Banteay Srei's; a helper `fellTopple(game, index)` that knocks the shores and runs 60 ticks                                                                                                                                                                                                                       |
| Tour autopilot                  | `dev/tour/src/autopilot/steer.js` strikes only when stuck for 90 ticks, wherever it stands; at 300 it is moved 40 w on, which the "without help" test counts as a failure. It only ever goes right | when no foe stands and a shore of a topple ahead stands within a screen: walk to it either way, strike; hold still while it is `giving` or `falling`; count that as `held` in `trackProgress`. Put a step up to the stack on the bed's **right** side, or it can never leave                                           |
| Tour seek                       | `seekTo` "as if the road before had been walked" sets the hero down on the far bank with the bridge still up behind him                                                                            | `settleTopples(game, x)`: every topple whose far end is behind x goes `down`, its deck pushed, no effects                                                                                                                                                                                                              |
| Tour editor                     | `live-mission.js` `showMission` rebuilds jars, fences, covers and terrain                                                                                                                          | rebuild `topples` too; a `KINDS` entry in `object-kinds.js` (label, `x: [['at']]`, height `top`) makes them draggable                                                                                                                                                                                                  |
| New missions in the tour's test | `NEW_MISSIONS` in `integration/dev/tour/autopilot.test.js`                                                                                                                                         | add ours                                                                                                                                                                                                                                                                                                               |
| Layout tests                    | `mission.terrain.platforms` has no topple deck in it                                                                                                                                               | new `topples-layout.test.js`: both banks within 8 w of `top`, a deck picture listed, each shore on solid ground and reachable from the near side, no two shores of one topple within 20 w                                                                                                                              |

### 4.8 The paintings (`~/ComfyUI-Shared/output/sambor-prei-kuk/`, looked at)

- `sp-tower-topple`: the first seed has a doorway, a pediment and tiers, which the plan forbids to
  topple. `-b` is barer, but still has three stepped tiers, a panel and a dark opening on its shaded right
  side, and a seam in the magenta. Neither is bare; `-b` is the one to clean up.
- `sp-tower-bridge`: the first has a doorway pit in its top and a spire tapering to a point over the last
  40 %; `-b` is tilted and cut off. **Neither is a deck.** Turn `sp-tower-topple-b` a quarter instead, and
  lay a straight walk line on it.
- `sp-tower-topple-moat`: good. The fallen one's top bends down over its last quarter: raise that end by
  hand, or let the walk line cover it. Its two shores are painted **onto** the leaning one: cut them off.
- `sp-pier-topple`: good, all three states; the middle one hardly leans. `sp-tree-fall`: good; the fallen
  top is uneven at the roots. `sp-tower-shores`: good, three states.
- `sp-dig-props`: good. `sp-terrace-props`: pier, plinth, rubble and gateway, all usable; no leaning pier.
- `sp-slab-crack`: painted as a wall seen face on. The engine's slab is a floor seen on edge (deep, 72 w
  wide, about 24 w tall). Not usable as it is.
- `sp-root-burst`: a blunt stump; the Bayon's `figRoot` reads better. `sp-life-bees`, `sp-bridge-rope`: usable.

### 4.9 Tests to write with it

- `test/unit/sim/topples.test.js`: one swing takes one shore; the guard; the ticks of 4.1; one solid deck,
  gone after a second `resetRun`; who is hit; a lion pinned, one that is stone not hit.
- `test/unit/render/scene/topples.test.js`: the frame for an angle; nothing drawn off screen.
- Routes: each bridge walked once it is down; the bed can be left without it.
- A recorded run whose bot fells a bridge (`late-scenarios.js`), and a co-op test over one.

### 4.10 Risks, worst first

1. **A hero with no way on.** Every shore must stand where he can reach it with the wave over, and the bed
   must have a way out with the tower still up. A shore broken early is safe: it only brings the bridge
   down early.
2. **A zone that never clears.** Raiders in the bed while the hero is on the stack stand there for ever
   **[ran]**: hopping out needs a ledge no more than 48 w up. Give the bed's right side a step at +16.
3. **The wave dies before it fights**, by leaping the moat (section 0, item 3) or by one lucky blow:
   120 damage to a whole wave. Keep the last wave of the zone out of a topple's span.
4. **Felled too soon.** The shores of the Ravine can be struck the moment he drops in, before wave 2 has
   walked in (its raiders come in at the rims, then drop). Call wave 2 with `at` at the ledge.
5. **The picture.** The frames, the deck and the bed's layering (4.5) are more work than the sim.
6. **A locked camera.** Keep each topple 40 w or more inside the screen a last wave locks.

### 4.11 If it must be smaller

Keep the sim of 4.3, draw `standing` and `leaning`, and hide the fall under `rockBurst`s: the play is all
there, and the falling frames can come later without touching it.

## 5. What the fairness fixes did (2026-12-22)

The tester's own bots (`bot2`, who runs at everything at once; `bot3`, who fights with more care), whole
missions as Moss with 0.6 skill, the same seeds on a frozen copy of the tree without and with these fixes
alone. Harm is the health lost, a refill the times it fell under a third.

| Bot, runs   |        | Time  | Clock | Harm | Refills | Shell | Tower | Fig pier | Dig props | Terrace piers |
| ----------- | ------ | ----- | ----- | ---- | ------- | ----- | ----- | -------- | --------- | ------------- |
| `bot2`, ten | before | 401 s | 358 s | 349  | 4.0     | 4/10  | 4/10  | 2/10     | 9/12      | 17/20         |
|             | after  | 399 s | 356 s | 261  | 2.9     | 2/10  | 2/10  | 0/10     | 7/13      | 11/20         |
| `bot3`, six | before | 393 s | 351 s | 294  | 3.3     | 5/6   | 3/6   | 2/5      | 3/6       | 0/12          |
|             | after  | 404 s | 361 s | 280  | 3.0     | 3/6   | 0/6   | 1/6      | 2/6       | 0/12          |

The last five columns are falls that caught the hero, out of all. The first terrace pier went 0 to 16 ticks
after the lions woke in 13 of 16 runs before; now never before tick 69. The bots know nothing of the props'
warning: whoever they hit now was fighting beside one. Seed 2 of `bot2` is left out on both sides and seed
11 put in: with the fixes that bot got caught in a loop in the Ravine's last wave, leaping on one spot (x 800)
under a Bulwark on the deck at 48 and striking up into his shield for two minutes. The raider and the hero
both moved as they should; a player goes up another way. With seed 2 counted as it stood, `bot2`'s harm would
read 345 before and 251 after.

Taken from a frozen copy: the art changed under it since, and the sim files of these fixes only in names.
