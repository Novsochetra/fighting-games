# Mission 18, Bokor Mountain: build spec

Written by the Bokor designer for the Bokor coder. `plan.md` is the story and the mood,
`prompts.md` is every picture's size and cut; this file is what to build. Where they differ, this
file wins. Sections are marked READY as they are sent. Changes after a section is READY are listed
at the end under "Changes".

Priorities: **P0** must be in for a zone's sign-off, **P1** should be in for the mission's
sign-off, **P2** only when everything else is signed off.

## 0. Global — READY

### 0.1 Units and words

- View 384 × 216. Base line `GROUND_Y` 184. One block is 16 px. `rise` is px above the base line.
  Offsets are px from the zone's left wall; negative offsets reach onto the road before it.
- A walked riser is 8 px, a tread 16 wide. A jumped step is 16 or 24, never more than 32 on a
  route the hero must take. A gap he must jump is at most 32 wide.
- **Nothing the hero can stand on is above rise +72** (Preah Vihear's ruling C7: a jump from higher
  hides him behind the HUD). No floor is below rise −16. So the plan's maps are re-levelled here:
  this file's `ground` arrays are the real heights, not the plan's ASCII.
- Every wave is fought on a level run of at least 112 px; the runs are named per zone.
- **Over and under.** The second route of every zone is a low floor with a deck above it: the
  ground array holds the low floor, the deck is a platform (`kind: 'tile', bare: true` over a
  `block`, as Ta Prohm's cornice, or a picture deck). The hero walks onto the deck from the road
  beside it, drops through it with down + jump, and climbs back out by steps of 24.
  A clear height of 40 or more under every deck.
- Engine words are Preah Vihear's and Ta Prohm's as they are in `src/data/missions/` today. If one
  does not do what a line here needs, tell me the nearest thing it does; do not redesign round it.

### 0.2 The mission

```js
name: 'Bokor Mountain', theme: 'bokor', boss: 'lamplighter',
reinforcements: ['knife', 'assassin', 'bomber'],
entry: <Koh Ker's end door turned round>, endWall: 'bokorDoor',
zones: road (3 screens, exit lift) · heath (3) · terraces (3, exit fall) · cellars (3, exit lift) · roof (boss)
```

- `lamplighter` is a new enemy type that copies `djinn` whole (body, sprite, kit), as `khleng`
  did, with `name: 'Me Chongkieng'` (the user approved the name; "the Lamplighter" in comments) and hp as `khleng`'s. P1: its dust devils drawn pale (fog) by a
  palette entry, not sand. His own frames come later; nothing of `bk-boss*` goes in the game but
  the summary card.
- Stand-ins are used by their own kind in the waves: Fog Stalker = `assassin`, Lantern Bearer =
  `bomber`, Trunk Porter = `shield`. No new raider type.
- **Rides are show only** (the rule Preah Vihear got from the main session): a ride starts when
  the zone is clear and every hero stands on the lift; nobody fights and nobody is hurt on it. What
  the plan says "comes aboard" is not built. The rides are made alive by what passes (sections 2
  and 6).
- No text, flag, banner with a symbol, sign, crest, cross, grave, skull or face-statue anywhere.
  The chapel, the pagoda, the spirit houses, the cairn and every candle shrine stand behind the
  fight (`'behind'` or a layer): never a breakable, never a platform, never a cover.
- Version 1.25.0.

### 0.3 Heights of the whole climb

| Stretch         | Rise at its start | Main runs                        | Lowest               | Highest stood on       |
| --------------- | ----------------- | -------------------------------- | -------------------- | ---------------------- |
| Cliff Road      | 0                 | 0 · +48 · +32 · +64 · +72        | −16 (culvert, gully) | shelf +72, apron +72   |
| cable car ride  | +72 → 0           | —                                |                      |                        |
| Chapel Heath    | 0                 | +32 · +48 · 0 · +16              | −16 (stream)         | veranda +48, shelf +40 |
| Hotel Terraces  | +16               | −16 · +32 · +64 · +48 · +16 · +8 | −16 (forecourt)      | balcony +72            |
| the fall        | +8 → +24          |                                  |                      |                        |
| The Cellars     | +24 (rubble)      | 0 · +16 · 0 · +32 · 0            | −16 (cistern bed)    | catwalks +64, +72      |
| goods lift ride | 0 → 0             |                                  |                      |                        |
| Roof Terrace    | 0                 | 0 · +16                          |                      | chimney tops +48, +56  |

### 0.4 Light, colour and grading

One light from the **upper left**, cool, getting greyer, bluer, then moonlit. Two warm things
only: amber where a lamp or candle burns, rust-orange lichen. Aqua is the ghost lights' alone.
Shade is deep teal, never black, never purple. Nothing pink survives the key.

| Where           | Plate                       | Grade over world and fighters (under the HUD)                                         | Fog veil α                            | Warm                                                      |
| --------------- | --------------------------- | ------------------------------------------------------------------------------------- | ------------------------------------- | --------------------------------------------------------- |
| Cliff Road      | `back-road`                 | multiply `#dfe8e6` α 0.10; silver wash from the left α 0.05                           | 0.10                                  | 1 street lamp, spirit house, camp fire, station lamp      |
| cable car ride  | road → heath                | cross-fade                                                                            | to 0.9 in the cloud                   | the car's lantern                                         |
| Chapel Heath    | `back-heath`                | multiply `#cdd8d6` α 0.18                                                             | 0.24                                  | lamp posts, chapel sill, shrine rock, cairn, pagoda altar |
| Hotel Terraces  | `back-heath`, darkened 12 % | multiply `#b6c6d2` α 0.24                                                             | 0.14 (rain thins it)                  | five windows, loggia lamps, chandelier                    |
| The Cellars     | `back-cellar`               | `dark` wash α 0.26 cut by cones (Ta Prohm's tunnel lights); multiply `#bcd0cc` α 0.12 | none (steam)                          | wall candles, bottles, lift lamp                          |
| goods lift ride | cellar → roof               | cross-fade                                                                            |                                       | wall lamp per floor                                       |
| Roof Terrace    | `back-roof`                 | multiply `#9fb6cf` α 0.28; silver rim wash from the left α 0.08                       | 0 over the roof; the fog sea round it | 3 roof lamps, the beacon, his lantern                     |

- The washes come from the **left** edge (the sky over the sea). If the scene grade's `sun` wash
  is right-hand only, give it a side in a Bokor-only palette/grade entry; say if that touches a
  shared file.
- Readability rule (as Preah Vihear's): behind the fighters' bodies the picture is pale or
  mid-tone, never a dark mass; dark masses sit above head height, below the feet, or in the front
  layer below row 150. In the Cellars the back wall behind the fighters is lifted 15 % and the
  floor is the palest thing in the room.
- Every lamp is three things: its sprite (lit glass, no painted halo), a breathing halo
  (`lit` point, 64 px disc for a lamp, 20 px for a candle, α 0.30–0.45, period 70–110 ticks, each
  lamp out of step), and an amber pool on the ground or wall under it (`lights` wash `amber`,
  α 0.10–0.14, 28–40 px wide). In fog a halo is 1.5× wider and softer: that is the stage's look.
- Hex lives only in `src/art/painted-themes/bokor.js` (and concept scripts).

Ramps for the export's folds, dark to light:

| Ramp                     | Colours                                           |
| ------------------------ | ------------------------------------------------- |
| teal shade               | `#0e1c22` `#16272e` `#20373f` `#2f4c55` `#44656c` |
| wet stone                | `#3b4b52` `#56686e` `#74878a` `#97a8a8` `#bccac6` |
| plaster                  | `#6d7f78` `#8fa094` `#aebbaa` `#cdd6c4`           |
| brick, rust, lichen      | `#4a2620` `#6e3526` `#94482c` `#b8603a` `#d98a4e` |
| iron                     | `#1c2c30` `#2b4146` `#3f5b5f` `#5f7f7f`           |
| leaves                   | `#17302c` `#23463c` `#356052` `#5a7c5c` `#8a9a66` |
| timber, rope             | `#2e2622` `#4a3a30` `#6b5442` `#8d7458`           |
| amber                    | `#b8641e` `#e08a2a` `#f4b24a` `#ffd27a` `#fff0b8` |
| aqua (ghost lights only) | `#2a6e78` `#4aa6a8` `#8fd8d0` `#d6f6ee`           |
| fog                      | `#8fa3aa` `#b8c8cc` `#dbe5e6` `#f2f6f4`           |

Layers and kits 48 colours, fronts and sprites 32–40. Anything near the hero's green `#24be59`
folds to the leaves ramp. Kit `deep` rows darken 20 % per two rows.

### 0.5 Picture picks (I looked at every painting at full size)

| Slot        | Use                                                                                         | Not used, why                                                        |
| ----------- | ------------------------------------------------------------------------------------------- | -------------------------------------------------------------------- |
| roof sky    | `bk-sky-roof` (the moon's path lies under the moon)                                         | `-b`                                                                 |
| road top    | `bk-tile-road-top-b` for 5 of the 8 top cells, `bk-tile-road-top` for 3                     |                                                                      |
| chapel      | `bk-church`                                                                                 | `-b`: its belfry opening keys out and its right end touches the edge |
| hotel front | `bk-hotel-facade`, made longer (0.7)                                                        | `-b`: cut by the bottom and both sides                               |
| terrace top | `bk-tile-terrace-top-b` (finer chequer) for the top, `bk-tile-terrace-top` for 2 worn cells |                                                                      |
| grand stair | `bk-tile-terrace-stairs`                                                                    | `-b`: its top tread leaves the picture                               |
| car         | `bk-hide-car` (true side view), its windows filled (0.7)                                    | `-b`: three-quarter view                                             |
| ground fog  | `bk-fx-fog-low`, the thin arc lines along its top faded out                                 | `-b` (flatter)                                                       |
| fog tide    | `bk-fx-fog-wall-b` (cleaner tongues)                                                        | first seed: a grey hole in its edge                                  |
| cable car   | `bk-cablecar-b` (seen flat from the front)                                                  | first seed: three-quarter view                                       |
| goods lift  | `bk-goods-lift-b` (flat)                                                                    | first seed                                                           |
| hotel shaft | `bk-shaft-hotel`                                                                            | `-b` is the spare for a second stretch if the join shows             |
| end door    | `bk-door-end-b`, its lamp-room glass filled (0.7)                                           | first seed: pinker glass; `-tall`: not needed                        |
| boss card   | `bk-card-boss`                                                                              | `bk-boss*`, `bk-stalker`, `bk-lampman`, `bk-porter`: reference only  |

CHECK rulings, binding:

- `bk-heath-front`: the leaning post with a cross-bar reads as a grave marker: never cut. The pale
  wedge in its top-left corner is sky that leaked: crop it.
- `bk-hotel-front`: the lamp post leaves the top of the picture: never cut. The plant in the urn
  is pink-red: fold it to rust and olive.
- `bk-road-far`: its lower-right corner is near black: haze the lowest 50 rows to `#b8c8c4` and
  set its foot on row 170 so that corner is under the ground.
- `bk-road-near`: the right-hand tree fern and the log touch the right edge: use the whole fern in
  the middle, and the log only if its right end is whole after the cut (else leave it out).
- `bk-tile-cellar-dress`: every thing stands on a teal floor tile painted under it: cut the tile
  away (keep the thing and a 1 px shadow), or it will show as a square on the flagstones.
- `bk-roof-skyline`: the skylight's glass is magenta-pink: fill it pale teal `#8fb8b8` with two
  lighter glints before the key.
- `bk-dress-raiders`: the crate with a curved horn on it: use it only if it reads as a knife or a
  buffalo's horn, never a tusk; else leave it out.
- `bk-fx-rain`: its sheets are only the source of splashes, ripples and the gutter stream; the
  falling rain is the engine's own `rain` ambient (0.8).
- `bk-life-curtain`: the shutter's slats are magenta in two cells: fill them `#56686e`.
- Anything with a painted letter, number, badge or face: tell me before it goes in.

### 0.6 Tile kits

Five kits, one per zone, each the atlas Preah Vihear's `tiles.py` makes (128 × 128, 16 px cells:
`top` ×8, `fill` ×8, `deep` ×8, caps/faces/inner corners, `under`, `hang`, `half` and ledges,
`back`). A kit reads as one material at one stone size; the export fixes hue and scale, the game
does not.

| Kit          | Look                                                                            | `top`                                                                               | `fill`, `deep`                                                                                                | caps, faces                                                             | `under`, `hang`                                                       | `half`, ledges                                                                             | `back`                              |
| ------------ | ------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------- | --------------------------------------------------------------------- | ------------------------------------------------------------------------------------------ | ----------------------------------- |
| `bk-road`    | wet grey-blue paving over a mossy kerb, cobble retaining wall below             | `road-top-b`/`road-top`: grass and white flowers rise 4 px over the walk line       | fill: the cobble courses of `road-top`; deep: `bk-tile-rock-fill` at a 12–16 px boulder, darkened 25 %        | `road-caps` (left pale, right teal shade), faces `road-face` cols 2–3   | `road-under` (ferns, lichen): its lowest teeth; hang: its fern fronds | half: `road-steps` flight treads; ledges `road-ledges` tops                                | `road-arches` dark cobble wall      |
| `bk-heath`   | tussock grass and moss over rounded wet bedrock with rust lichen                | `heath-top`: grass 4–6 px over the walk line, feet stand in it                      | fill: `heath-top`'s rock courses with lichen in 3 of 8; deep: `bk-tile-rock-fill` darkened 30 %               | `heath-caps`, faces from `heath-steps` sides                            | `heath-under` (roots, drip teeth)                                     | half: none (every step is jumped: use `heath-steps` blocks as caps); ledges `heath-ledges` | deep, darkened 45 %                 |
| `bk-terrace` | green-and-cream chequer tiles on a stone cornice, plaster fallen to brick below | `terrace-top-b` chequer + cornice                                                   | fill and deep: `terrace-fill` (plaster islands on brick) at a 3 px brick course; deep is brick only, darkened | `terrace-caps`, faces `terrace-face`                                    | `terrace-under` (plaster teeth, weeds)                                | half: `terrace-stairs` single treads (pale nosing); ledges `terrace-ledges` slabs          | `hotel-arcade`'s plain wall band    |
| `bk-cellar`  | worn pale flagstones over red-brown brick with slate bricks mixed in            | `cellar-top` WITHOUT its grass (crop the lip to the flagstone; moss only in 2 of 8) | `cellar-fill` at a 4 px course; deep darkened 30 %                                                            | `cellar-caps` refolded to brick with a stone quoin, faces `cellar-face` | `cellar-ceiling` (brick vault, the two pipes)                         | half: `cellar-steps` capstones; ledges: none (catwalks are decks)                          | `cellar-fill` darkened 40 %, cooled |
| `bk-roof`    | red-brown and slate roof tiles in a lip over a deep plaster cornice             | `roof-top` tile lip                                                                 | fill: `roof-top`'s plaster-and-brick cornice; deep: `terrace-fill` brick darkened                             | `roof-caps`, faces `terrace-face`                                       | `terrace-under`                                                       | half: —; ledges: `roof-top` lip on brick (the chimney tops)                                | —                                   |

- `top` ×8: eight different cells, picked per column by a hash; no block twice in a row.
- Light is baked from the LEFT: `capL`, `faceL` are the lit ones here (the opposite of Preah
  Vihear), tops lit, right faces and undersides teal shade.
- First art checkpoint **C0**: the five atlases at 4× in one PNG and under each a 384 × 96 test
  strip (a run of top, a 16 step, a 32 wall with faces, a gap with both caps, a floating ledge 3
  wide with under and hang, a 4-tread stair). I review kits there, not in a zone.

### 0.7 Art I make myself (so you do not wait on them)

I write these into `ROOT/concepts/stages/bokor/art/` as PNG with a magenta `#ff00ff` ground, at
the painting's own scale, ready for your `key`: `hotel-long.png` (the façade with its middle bays
repeated to about 17 bays, so at `key 0.3214` it is about 720 w long), `hide-car-filled.png`
(windows solid teal-grey glass with a glint, no see-through), `door-end-filled.png` (the lamp
room's glass solid pale teal). Cut the provisional ones meanwhile; swap when I say they are there.

### 0.8 Effects (Bokor-only, new files)

**Ground fog** (`bk-fx-fog-low`, alpha from brightness, source-over, never `lighter`: pale on pale
only blows out). Two bands per outdoor zone, both drifting left: one behind the fighters at
parallax 0.6, α 0.45, its top near row 150; one in front of their feet at parallax 1.15, α 0.35,
its top at row 186, 34 rows tall, so feet and the foot of every obstacle sink into it. Fade the
top 30 % of each band to nothing. Where the ground is a pit (gully, stream) one more patch lies in
it in world space, α 0.6.

**Veil** (`bk-fx-fog-veil`): two depths, parallax 0.04 (between plate and far) and 0.3 (between
mid and near), drift 0.12 and 0.3 px a tick to the left, α per zone in 0.4. It is what makes far
layers paler than near ones: check each zone has three clear depths of grey.

**The fog tide** (`bk-fx-fog-wall-b`), the one new effect. A zone lists `fogTide: [{ wave, cover,
lamp }]`: the wave (by its place in `waves`) that comes out of it, how much of the screen it
covers (0.34–0.5), and the offset of the lamp that warns of it.

1. Warn, 40 ticks: that lamp flickers (its halo α jumps between 0.1 and 0.5 every 5 ticks), then
   burns steady and brighter.
2. In, 90 ticks, eased out: the front slides in from the screen's right edge until it covers
   `cover` of the screen. It is anchored to the screen, not the world. Three ground tongues lead
   it by 40 px. Behind the front it is a flat fill of the fog ramp at α 0.92: it really hides.
   It is drawn after the fighters and the props, before the fronts and the HUD.
3. Hold: the wave's raiders start inside it (their `from` is the right) and walk out one at a
   time, 50 ticks apart; each plays `bk-fx-fog-part` (4 frames, 6 ticks each) at the front's edge
   as he crosses it. A `bomber`'s lantern shows first: an amber disc (α 0.5, 24 px) inside the fog
   for 40 ticks before he steps out. The front breathes ±3 px on a 120-tick sine.
4. Out, 120 ticks: when every raider of the wave is out of it or down, it slides back.

A hero who walks into it is hidden too and is not hurt. If the wave machinery cannot stagger the
walk-out, the raiders spawn 24 px apart inside it: P0 is the look (it rolls in, they come out of
it, it rolls back), the amber disc is P1.

**Rain**: the engine's `rain` ambient, tinted to the fog ramp, slanting down to the right (wind
from the sea on the left), light on the forecourt (40 % of heavy), heavy on the upper terrace,
none under the loggia. It needs a world span; if `rain` has none, a Bokor-only `rainSpan` ambient
that wraps it. Splashes: 2-frame `bk-fx-rain` splashes on the top tiles at random columns (6 on
screen light, 14 heavy), ripples on every puddle piece, and two gutter streams falling from the
façade's cornice.

**Drips**: `bk-fx-drips` under every `under` strip, deck and ceiling: one drop every 90–160 ticks
per 48 px, a 3-frame splash where it lands.

**Hiding raiders** come from the shared `hideIn` (Koh Ker's coder builds it; bring it over).
What Bokor needs of it, the same every time:

| Thing          | Value                                                                                                                                                                                 |
| -------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| trigger        | the hero within 64 px of the cover, or 90 ticks into the cover's wave, whichever is first                                                                                             |
| tell, 36 ticks | the crow on the cover (`crow-sit`, 2-frame idle) takes off up and to the left (`crow-fly`, 3 frames, gone in 40 ticks); the cover shakes ±1 px three times; one glint on its top edge |
| leap           | the raider rises from behind the cover (the cover drawn over him), arcs over it toward the hero, lands 28 px on with `bk-fx-fog-part`, and attacks                                    |
| after          | the cover stays as scenery; its lowest 2 px are drawn after the fighters' feet                                                                                                        |

Three covers of the sixteen hide nobody (the landslide, the well, the boiler): each still has its
crow, which just flies off when the hero is near. Covers never break and never block the road.

### 0.9 Doors

- Entry: Koh Ker's end door turned round, standing flat on the road at rise 0 (the Cliff Road's
  first 300 px are level for it). Its name comes from the Koh Ker coder. P1: a cool tint over it
  (multiply `#dfe8e6` α 0.2) so the jungle stone sits in the silver light; if that needs a shared
  file, ask the Koh Ker coder.
- End: `bokorDoor` from `door-end-filled.png` by `tools/side_doors.py`, about 170 × 190 s, steps
  on the left, the doorway in the left wall, warm dark inside. It stands on the roof's tiles at
  rise 0; the last 64 px of the roof are level for it. Check in the game: the lowest row of its
  steps and wall is one straight line ON the tile lip, nothing under it, no gap, no shadow strip.
  Its wall lamp gets a halo; its lamp room lights when the Lamplighter falls (P1).

### 0.10 Checkpoints

PNG in `concepts/stages/bokor/review/` of your worktree, 2× (768 × 432), HUD on, named as below.
For every zone frame set `window.requestAnimationFrame = () => 0`, tick by hand, toggle the canvas
opacity.

| Id     | What                                        | Frames                                                                                                                        |
| ------ | ------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------- |
| C0     | kits                                        | `c0-kits.png` (0.6)                                                                                                           |
| C1     | Cliff Road, terrain and layers, no dressing | `z1-terrain-1..3.png` (one per screen)                                                                                        |
| C2     | Cliff Road dressed, lit, alive              | `z1-dressed-1..3.png`, `z1-hide-car.png` (the tell), `z1-culvert.png` (hero in the cave), `z1-clear.png` (the car's lamp lit) |
| C3     | cable car ride                              | `ride1-1..4.png` (start, the sea open, the cloud, the head station)                                                           |
| C4, C5 | Chapel Heath                                | as C1, C2, plus `z2-tide-in.png`, `z2-tide-out.png`                                                                           |
| C6, C7 | Hotel Terraces                              | as C1, C2, plus `z3-rain.png`, `z3-loggia.png`, `z3-fall.png`                                                                 |
| C8, C9 | The Cellars                                 | as C1, C2, plus `z4-cistern.png`, `z4-squeeze.png`                                                                            |
| C10    | goods lift ride                             | `ride2-1..4.png`                                                                                                              |
| C11    | Roof Terrace                                | `z5-arena-1..2.png`, `z5-boss.png`, `z5-door.png` (the door flat on the tiles, 4× crop too)                                   |

Send C1 as soon as the ground and the layers stand, before any dressing: terrain mistakes are
cheap there. One jump frame per zone on its highest stood-on spot (head inside the screen).

## 1. Cliff Road (`scene: 'road'`, `tiles: 'bk-road'`, 3 screens) — READY

The way up: a quiet start by the door with the sea below, a fight on the lower road by the
abandoned car, a walked flight up the retaining wall, the upper road over a culvert, a gully the
road slid into (over by the broken bridge, or under through the culvert), the sagged landslide
stretch, two blocks up to the raiders' camp on the top road, and the cable car's foot station.

### 1.1 Ground

```js
ground: [
  [-300, 0], [56, 0],
  [56, 8], [88, 8], [88, 0],                 // a root-heaved slab, walked over
  [288, 0],                                  // the lower road: wave 1 (level 88–288)
  [288, 8], [304, 8], [304, 16], [320, 16], [320, 24], [336, 24],
  [336, 32], [352, 32], [352, 40], [368, 40], [368, 48],   // the flight: six walked treads
  [480, 48],                                 // the upper road, solid
  [480, -16],                                // the culvert (480–560) and the gully (560–640)
  [616, -16], [616, 8], [640, 8],            // a fallen boulder: the step out of the gully
  [640, 32], [848, 32],                      // the landslide stretch: wave 2 (level 640–848)
  [848, 48], [864, 48], [864, 64],           // two jumped blocks
  [1024, 64],                                // the top road: wave 3 (level 864–1024)
  [1024, 72], [1152, 72],                    // one tread up onto the station's stone apron
],
blocks: [[480, 560, 48, 32]],                // the road's body over the culvert
backs: [[480, 560, 32, -16, 'back-culvert']],
platforms: [
  { at: 120, width: 48, rise: 32, kind: 'tile', depth: 16 },   // loot shelf over the lower road
  { at: 480, width: 80, top: 48, kind: 'tile', bare: true },   // the upper road over the culvert
  { at: 560, width: 80, top: 48, kind: 'bkBrokenBridge' },     // over the gully
  { at: 784, width: 48, top: 72, kind: 'tile', depth: 16 },    // the slinger's shelf
],
exit: { kind: 'lift', at: 1040, width: 96, ride: 520, ease: [40, 60], arriveAt: 8, art: 'cableCar' },
```

- Routes: over = upper road → deck → broken bridge → a 16 drop onto the landslide stretch. Under
  = drop through the deck or the bridge into the culvert and the gully at −16 (a candle and a
  trunk in the culvert's left end), out by the boulder (24) and the bank (24). The slinger's shelf
  is reached from the first jumped block at 848 (24 up, to the left).
- `bkBrokenBridge` (a deck picture, its `walk` row = its paving): the stone half-arch of
  `bk-bridge-stone` springing from the culvert's pier at 560 (40 px), then the raiders' planks
  from `bk-platforms` (the dark plank top, 40 px, two planks, one cracked, lashed with rope)
  resting on the far bank. Through the arch the waterfall shows. `sink: 1`.
- `back-culvert`: the dark cobble wall of `bk-tile-road-arches` with the round culvert arch set in
  it once, at the cave's left end (offset 488–536), a candle stub on its sill.
- The gully is open behind: the tiles draw only from −16 down, so the far layers and the
  waterfall piece show.

### 1.2 What stands where

Names are dress pieces to cut (their source in brackets the first time). `b` = `'behind'`.

| Offset | Piece                                                          | Where                     | Note                                                                                                                                                |
| ------ | -------------------------------------------------------------- | ------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------- |
| −290   | (the entry door)                                               |                           | flat on rise 0                                                                                                                                      |
| −236   | `road-kerb` (road-dress)                                       |                           |                                                                                                                                                     |
| −200   | `road-fern`                                                    |                           |                                                                                                                                                     |
| −150   | `spirit-house` (road-near)                                     | b                         | lit: 2 candle flames, a 20 px halo; `off-fruit` at −132 and `off-incense` at −170 (dress-offerings)                                                 |
| −96    | `road-puddle`                                                  |                           | ripples; a `frog` beside it (life-small, 2 frames, hops once every 300 ticks)                                                                       |
| −40    | `road-milestone`                                               |                           | a blank stone, no number                                                                                                                            |
| 20     | `tree-fern` (road-near)                                        | b                         | sways 1 px, period 120                                                                                                                              |
| 70     | `road-boulder`                                                 |                           | on the heave                                                                                                                                        |
| 104    | `road-mushrooms`                                               |                           |                                                                                                                                                     |
| 144    | `shelf-pier` (road-face, the pale pier, 32 tall)               | b                         | under the loot shelf                                                                                                                                |
| 180    | `road-branch`                                                  |                           |                                                                                                                                                     |
| 216    | **`car`** (hide-car)                                           |                           | COVER, wave 1; `crow-sit` on its roof                                                                                                               |
| 268    | `road-pebbles`                                                 |                           | at the stair's foot                                                                                                                                 |
| 376    | **`street-lamp`** (road-near)                                  | b                         | lit, 64 px halo, amber pool on the road 360–400; 3 `moth`s orbit it                                                                                 |
| 400    | `wall-stub` (road-near)                                        | b                         |                                                                                                                                                     |
| 430    | `road-pitcher`                                                 |                           |                                                                                                                                                     |
| 452    | `road-bucket`                                                  |                           |                                                                                                                                                     |
| 470    | `road-rope`                                                    |                           | by the bridge                                                                                                                                       |
| 500    | `candle-stub` (lamps: the candles)                             | in the culvert            | lit, 20 px halo, amber pool on the back wall                                                                                                        |
| 520    | `road-puddle`                                                  | in the culvert            |                                                                                                                                                     |
| 536    | `road-mushrooms`                                               | in the culvert            |                                                                                                                                                     |
| 600    | `cliff-fall` (road-mid's outcrop with its waterfall, 150 tall) | b                         | its foot at −16; the fall itself is `bk-fx-waterfall` (4 frames, 8 ticks each) laid over the painted one, a mist patch and 2-frame foam at its foot |
| 580    | `road-fern`, hanging                                           | `'hang'` under the bridge |                                                                                                                                                     |
| 628    | `road-boulder`                                                 | on the boulder step       |                                                                                                                                                     |
| 668    | `road-pebbles`                                                 |                           |                                                                                                                                                     |
| 676    | `landslide` (hide-road)                                        |                           | a cover that hides NOBODY; its fallen lamp post unlit; `crow-sit` on it                                                                             |
| 762    | **`tank`** (hide-road)                                         |                           | COVER, wave 2; `crow-sit` on it; a rust-streak `road-puddle` at 740                                                                                 |
| 808    | `shelf-stem` (road-face, the teal pier, 40 tall)               | b                         | under the slinger's shelf                                                                                                                           |
| 830    | `road-fern`                                                    |                           |                                                                                                                                                     |
| 884    | `camp-rack` (dress-raiders)                                    | b                         |                                                                                                                                                     |
| 904    | `camp-pot` (dress-raiders: the cook fire)                      |                           | lit: flame 3 frames, 40 px halo, amber pool 880–930; a thin smoke plume                                                                             |
| 930    | `camp-bedroll`                                                 |                           |                                                                                                                                                     |
| 952    | `camp-tent`                                                    | b                         |                                                                                                                                                     |
| 992    | **`drums`** (hide-road)                                        |                           | COVER, wave 3; `crow-sit` on it                                                                                                                     |
| 1012   | `camp-lanterns`                                                |                           | lit, 20 px halo                                                                                                                                     |
| 1040   | `station-foot` (cable-stations, the left one)                  | b                         | sink it so its stone base is the apron (+72); its wheel turns (2 frames) once the zone is clear                                                     |
| 1132   | `lantern-hang` (lamps) on the station's post                   |                           | unlit; lights when the zone is clear (the lift's cue), then swings, 3 frames                                                                        |

Breakables: `[150, 'jar', 'top']` (on the loot shelf), `[250, 'crate']`, `[440, 'jar']`,
`[508, 'trunk']` (in the culvert, the secret's prize), `[690, 'crate']`, `[800, 'jar', 'top']`,
`[940, 'crate']`, `[1004, 'jar']`. Crate and trunk from `bk-breakables-crates`, jar and urn from
`bk-breakables-urns` (new kinds if the breakables table is per theme; else the game's own crate and
jar: tell me which).

No bare run of tiles longer than 48 px: where the table leaves one, add `road-fern`,
`road-pebbles` or a grass tuft (two frames, sway period 50) and list it for me.

### 1.3 Scene

```js
road: {
  plate: { name: 'back-road', parallax: 0.03 },
  layers: [
    { name: 'veil', parallax: 0.04, drift: -0.12 },          // α 0.10
    { name: 'road-far', parallax: 0.12, shiftX: -60 },
    { name: 'road-mid', parallax: 0.25 },                    // 760 w: outcrop · trees · aqueduct · hut · pylon
    { name: 'veil', parallax: 0.3, drift: -0.3 },
    { name: 'road-near', parallax: 0.45 },                   // 900 w: tree fern · handcart · wall · fern · log
  ],
  fronts: [{ name: 'road-front', parallax: 1.3 } /* and the ground fog at 1.15 */],
}
```

- The sea is on the plate's left: at the zone's start it fills the left half behind the door. Two
  rows of `glints` on it (silver, slow). By screen 3 the plate has slid so the mountain's shoulder
  is behind the station.
- `road-mid`: the pylon stands last, behind the station, so the cable (a 1 px line in code, teal
  shade, from the station's wheel up and to the right off the screen's top) runs toward it.
- Ground fog only from offset 440 on (the gully breathes it out), thickest 560–640.
- Life, all P0: the sea's glints; a slate `birds` flock far off every 900 ticks; 4 crows
  (3 covers and the lamp post's top at 376); the frog; moths at the street lamp; the tree fern and
  the tufts swaying; the waterfall and its mist; drips under the deck and the bridge; the cook
  fire and its smoke; candle flames; 5 `leaves` drifting left (olive, wind −0.3).

### 1.4 Waves

| #   | `at` | Raiders                                                                        | From  | Hidden                   |
| --- | ---- | ------------------------------------------------------------------------------ | ----- | ------------------------ |
| 1   | 190  | `knife`, `grunt`, `sling`                                                      | right | `assassin` behind `car`  |
| 2   | 744  | `assassin`, `knife`, `shield`, and a `sling` who starts on the slinger's shelf | right | `assassin` behind `tank` |
| 3   | 940  | `bomber`, `knife`, `grunt`, `hound`                                            | right | `knife` behind `drums`   |

If a `hideIn` wave cannot mix with walkers, split each row into the walkers' wave and a `hideIn`
wave at the same `at`, the hidden one second. No fog tide on this zone.

### 1.5 When the zone is clear

The station's lantern lights and swings, the wheel turns, the cable car (carrier `cablecar`) is
already hanging at 1040–1136 with its deck flush with the apron (+72), the engine's ready ring on
its planks tinted amber.

## 2. Cable car ride — READY

Carrier `cablecar` from `bk-cablecar-b`: deck 96 w wide, `top` = its plank row, its lantern lit
(`lit`, 40 px halo, swinging with the sway), `sway: { amount: 2, period: 100 }`, the cable a 1 px
line through its two wheels to both screen edges, rising a little to the right. `cue: 'light'`,
`openAir: true`. Shaft about 1150 tall.

| Layer              | Art                                                                                                                | From (above the zone left) | Note                                                                                                                                      |
| ------------------ | ------------------------------------------------------------------------------------------------------------------ | -------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------- |
| sky                | `back-road` → `back-heath`                                                                                         |                            | cross-fade between 45 % and 65 % of the ride, inside the cloud                                                                            |
| the sea            | `ride-sea`: `back-road`'s sea and shoulder, rows 100–216, parallax 0.1                                             | −200                       | sinks and fades out by 45 %                                                                                                               |
| the cliff          | `shaft-cliff-low`, `-high`: two different crops of `bk-shaft-cliff` (never one mirrored), 24 rows of overlap faded | 0, 560                     | its left edge cut ragged at x 120–150 so the open air and the sea show on the left third; `bk-tile-rock-fill` behind it to the right edge |
| a thread waterfall | `bk-fx-waterfall` on the cliff at x 250                                                                            | 180                        |                                                                                                                                           |
| the pylon arm      | `ride-pylon` (`bk-lift-gear`'s bracket arm, 50 × 20) at x 150                                                      | 330                        | as it passes the car jolts 2 px for 6 ticks                                                                                               |
| crows              | `ride-crows` (3 flying crows, 2 frames), parallax 1.3, front                                                       | 150                        | cross right to left                                                                                                                       |
| the cloud          | `ride-cloud`: `bk-fx-fog-veil` thickening into a flat fog band 260 rows tall, front, source-over                   | 480                        | at 50–60 % the screen is fog at α 0.9; only the car's lantern halo and its amber glass show through (draw them after the cloud)           |
| a ghost light      | one `bk-fx-ghost-lights` light, parallax 0.5, drifts and goes out                                                  | 900                        | aqua, the first one seen                                                                                                                  |
| the head station   | the Chapel Heath's own `station-head`                                                                              | top                        | its lamp lit                                                                                                                              |

Frames wanted (C3): the start with the road falling away, the sea open at the left with a crow,
the cloud with only the lantern, the head station coming down out of grey.

## 3. Chapel Heath (`scene: 'heath'`, `tiles: 'bk-heath'`, 3 screens) — READY

Inside the cloud. Off the car at the head station, two rock steps up to the chapel's terrace
(wave 1, the fog tide for the first time), a stream gully under a stone footbridge (over it, or
down in it past frogs and an urn), the cairn's ledge, a step up to the pagoda's knoll (wave 2),
the pagoda's veranda running on over the drive on posts (fighters pass under it), and the hotel's
drive in the thickest fog (wave 3) to the gate.

### 3.1 Ground

```js
ground: [
  [-300, 0], [112, 0],                       // the head station's apron; the car lands at 8–104
  [112, 16], [128, 16], [128, 32],           // two jumped rock steps
  [336, 32],                                 // the chapel's terrace: wave 1 (level 128–336)
  [336, -16], [376, -16], [376, -8], [392, -8], [392, -16], [416, -16],   // the stream gully, a stepping stone
  [416, 8], [432, 8], [432, 32],             // the far bank, two hops
  [496, 32],                                 // the cairn's ledge
  [496, 48],                                 // one jumped step
  [704, 48],                                 // the pagoda's knoll: wave 2 (level 496–704)
  [704, 0],                                  // a sheer rock face; the veranda runs on over the drive
  [784, 0], [784, 24], [800, 24], [800, 0],  // a boulder: the step back up to the veranda
  [928, 0],                                  // the drive's low end: the well, the slab, the shelf
  [928, 8], [944, 8], [944, 16],             // two walked treads up
  [1452, 16],                                // the gate court: wave 3 (level 944–1152), on through the gate
],
platforms: [
  { at: 336, width: 80, top: 32, kind: 'bkStoneBridge' },      // the footbridge (bk-bridge-stone, whole)
  { at: 704, width: 64, top: 48, kind: 'bkDeckPagoda' },       // the veranda on posts (bk-platforms, the dark plank deck), its posts 48 tall
  { at: 856, width: 32, top: 24, kind: 'bkDeckSlab' },         // a stone slab on two stubs (bk-platforms): the step to the shelf
  { at: 900, width: 48, top: 48, kind: 'tile', depth: 16 },    // the rock shelf over the drive: a slinger's perch
],
fogTide: [
  { wave: 0, cover: 0.34, lamp: 150 },
  { wave: 1, cover: 0.4, lamp: 512 },
  { wave: 2, cover: 0.5, lamp: 952 },
],
```

- Routes: over the footbridge, or down + jump through it into the stream (an urn with loot, the
  guide ghost light over it), out by the far bank's two hops. On the knoll: on along the veranda
  and off its end, or off the knoll's edge is the same drop; under the veranda lies the raiders'
  stash. Coming back, the boulder (24) and the veranda (24).
- The footbridge's arch frames the stream: the far layers show through it. The stream is a strip
  of shallow water 5 px deep over the gully's floor (teal, α 0.7, 2-frame ripple, drawn over the
  fighters' feet) with a `trickle` falling into it from the left bank. If a water strip is more
  than a small new file, P1; then three `heath-puddle`s stand in.

### 3.2 What stands where

| Offset   | Piece                                                                          | Where                     | Note                                                                                                                                                                            |
| -------- | ------------------------------------------------------------------------------ | ------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 60       | `station-head` (cable-stations, the right one)                                 | b                         | its stone base sunk to the apron; its lantern lit (40 px halo)                                                                                                                  |
| 24, 100  | `heath-grass`, `heath-stones` (heath-dress)                                    |                           |                                                                                                                                                                                 |
| 120      | `heath-rock`                                                                   | on the first step         |                                                                                                                                                                                 |
| 150      | **`street-lamp`**                                                              | b                         | lit; the lamp that warns of tide 1; moths                                                                                                                                       |
| 232      | **`chapel`** (`bk-church`, 190 × 120)                                          | b                         | its door at the left; one candle on a sill lit (20 px halo, flame); the `owl` in its belfry (2 frames, blinks every 200 ticks); a `crow-sit` on its ridge that is never flushed |
| 180      | `off-candles` (dress-offerings)                                                | b                         | on the chapel's step, lit                                                                                                                                                       |
| 284      | **`fountain`** (hide-heath)                                                    |                           | COVER, wave 1; `crow-sit`                                                                                                                                                       |
| 320      | `heath-scrub`                                                                  |                           |                                                                                                                                                                                 |
| 350, 400 | `heath-fern`                                                                   | `'hang'` under the bridge |                                                                                                                                                                                 |
| 360      | `frog` ×2                                                                      | in the gully              |                                                                                                                                                                                 |
| 404      | (breakable urn)                                                                | in the gully              | the guide ghost light hovers over it                                                                                                                                            |
| 444      | `heath-pitcher`                                                                |                           |                                                                                                                                                                                 |
| 464      | `off-cairn-krama` (dress-offerings: the cairn with the red cloth)              | b                         | the cloth is plain red; `heath-candles` at 480 lit                                                                                                                              |
| 512      | **`street-lamp`**                                                              | b                         | lit; warns of tide 2                                                                                                                                                            |
| 530      | `heath-stump`                                                                  |                           |                                                                                                                                                                                 |
| 552      | `off-lotus-bowl`                                                               |                           | at the pagoda's stair foot                                                                                                                                                      |
| 604      | **`pagoda`** (`bk-pagoda`, scaled to 136 × 100 so its roof stays under row 36) | b                         | two altar candles lit (20 px halo); a `crow-sit` on its ridge                                                                                                                   |
| 652      | **`fallen-roof`** (hide-heath)                                                 |                           | COVER, wave 2; `crow-sit`                                                                                                                                                       |
| 690      | `heath-mushrooms`                                                              |                           |                                                                                                                                                                                 |
| 724      | `camp-basket`, 744 `camp-bedroll` (dress-raiders)                              | under the veranda         | the stash                                                                                                                                                                       |
| 790      | `heath-grass`                                                                  | on the boulder            |                                                                                                                                                                                 |
| 824      | **`well`** (hide-heath)                                                        |                           | a cover that hides NOBODY; `crow-sit`                                                                                                                                           |
| 924      | `shelf-stem` (a rounded rock from heath-steps, 32 tall)                        | b                         | under the rock shelf                                                                                                                                                            |
| 952      | **`street-lamp`**                                                              | b                         | lit; warns of tide 3                                                                                                                                                            |
| 1036     | **`lion`** (hide-heath: the lion on its pedestal)                              |                           | COVER, wave 3; `crow-sit` on its head                                                                                                                                           |
| 984      | `camp-tent`                                                                    | b                         |                                                                                                                                                                                 |
| 1076     | `camp-pot`                                                                     |                           | the cook fire, lit, smoke                                                                                                                                                       |
| 1096     | `camp-rack`, 1112 `camp-cape`                                                  | b                         |                                                                                                                                                                                 |
| 1128     | `street-lamp`                                                                  | b                         | lit                                                                                                                                                                             |
| 1150     | **`gate`** (`bk-gate-break`)                                                   | b                         | P0: its open state (leaves swung back), the hero walks between its piers; its wall lamp lit. P1: closed until the zone is clear, then the half state for 20 ticks, then open    |

Breakables: `[200, 'jar']`, `[404, 'urn']`, `[470, 'jar']`, `[560, 'crate']`, `[736, 'urn', 'top']`
(on the veranda), `[760, 'crate']` (under it), `[870, 'jar', 'top']`, `[1060, 'crate']`.

### 3.3 Scene

```js
heath: {
  plate: { name: 'back-heath', parallax: 0.03 },
  layers: [
    { name: 'veil', parallax: 0.04, drift: -0.12 },            // α 0.24
    { name: 'heath-far', parallax: 0.12, fade: true },         // the hotel's pale shape on the fog ridge
    { name: 'heath-mid', parallax: 0.25, fade: true },         // 760 w: ruin · water tower · pines · tor · lodge
    { name: 'veil', parallax: 0.3, drift: -0.3 },
    { name: 'heath-near', parallax: 0.45, fade: true },        // 900 w: wall · bench · shrine rock (lit) · arch · scrub · pole
  ],
  fronts: [{ name: 'heath-front', parallax: 1.3 } /* ground fog 1.15, then the fog tide */],
}
```

- `heath-far`: set its `shiftX` so the hotel's shape comes onto the screen only on the last
  screen (from offset 800): that is the reveal. Three depths of grey must read: far almost white,
  mid pale grey-teal, near mid-tone.
- Ghost lights (new ambient, Bokor-only): 2 or 3 aqua lights at parallax 0.25–0.5 between rows 90
  and 150, each alive 300–500 ticks, fading in and out, bobbing on a sine, drifting left. One
  more is fixed in the world over the gully's urn (offset 404, 12 px over it) and fades out when
  the hero is within 60 px.
- Life, all P0: ghost lights; the veil and both ground fog bands; crows (3 covers, the well, the
  chapel, the pagoda); the owl; two frogs; moths at four lamps; grass tufts (2 frames) every 60–90
  px; candle flames at five places; the cook fire and smoke; the trickle; drips under the bridge,
  the veranda and the shelf.
- P1: drizzle from offset 1000 on (the `rain` ambient at a fifth of heavy).

### 3.4 Waves

| #   | `at` | Hidden first                 | Walkers, out of the tide                                     |
| --- | ---- | ---------------------------- | ------------------------------------------------------------ |
| 1   | 236  | `assassin` behind `fountain` | `knife`, `sling`, `assassin`                                 |
| 2   | 600  | `knife` behind `fallen-roof` | `bomber`, `ghoul`, `assassin`                                |
| 3   | 1010 | `assassin` behind `lion`     | `shield`, `bomber`, `hound`, and a `sling` on the rock shelf |

## 4. Hotel Terraces (`scene: 'terraces'`, `tiles: 'bk-terrace'`, 3 screens) — READY

The rain. Two treads down into a sunken forecourt under the whole front of the hotel, the grand
stair up to the lower terrace (wave 1, a slinger on a broken balcony), two blocks up to the upper
terrace (wave 2, heavy rain), whose far half is a slab over an undercroft; the collapsed section
(over by a hop on a broken balcony, or down through the pit and the undercroft), the landing, a
stair down into the loggia under its roof (wave 3, lamps, the chandelier), and the ballroom floor.

### 4.1 Ground

```js
ground: [
  [-300, 16], [0, 16], [0, 8], [16, 8], [16, 0], [32, 0],
  [32, -8], [48, -8], [48, -16],             // four treads down from the gate court into the sunken forecourt
  [96, -16],
  [96, -8], [112, -8], [112, 0], [128, 0], [128, 8], [144, 8],
  [144, 16], [160, 16], [160, 24], [176, 24], [176, 32],  // the grand stair: six walked treads
  [368, 32],                                 // the lower terrace: wave 1 (level 176–368)
  [368, 48], [384, 48], [384, 64],           // two jumped blocks
  [464, 64],                                 // the upper terrace, its solid half
  [464, 0],                                  // the undercroft (464–576) and the pit (576–640)
  [640, 0], [640, 24], [656, 24], [656, 48], // the rubble heap: two hops up
  [736, 48],                                 // the landing
  [736, 40], [752, 40], [752, 32], [768, 32], [768, 24], [784, 24], [784, 16],   // four treads down
  [800, 16], [800, 40], [816, 40], [816, 16],// the bar's counter: a hop, and the step to the gallery
  [1040, 16],                                // the loggia: wave 3 (level 816–1040)
  [1040, 8], [1152, 8],                      // one tread down onto the ballroom floor (1056–1136)
],
blocks: [
  [464, 576, 64, 48],                        // the upper terrace's slab over the undercroft
  [784, 1152, 216, 112],                     // the floor over the loggia: its ceiling
],
backs: [
  [464, 576, 48, 0, 'back-undercroft'],
  [784, 1152, 112, 8, 'back-arcade'],
],
platforms: [
  { at: 464, width: 112, top: 64, kind: 'tile', bare: true },  // wave 2 is fought on 384–576
  { at: 304, width: 48, top: 72, kind: 'bkBalcony48' },        // a broken balcony over the lower terrace
  { at: 600, width: 32, top: 56, kind: 'bkBalcony32' },        // the hop over the pit
  { at: 824, width: 64, top: 64, kind: 'bkBalcony64' },        // the loggia's gallery (from the counter, 24 up)
],
exit: { kind: 'fall', at: 1056, width: 80, arriveAt: 16, ride: 150, brace: 36, midFloor: 120, art: 'ballroomFall' },
```

- Routes: over = upper terrace → a 24 gap to the balcony → a 24 gap to the landing. Under = off
  the slab's end or through it into the undercroft (a wall candle, a trunk, drips) and the pit,
  out by the rubble heap (24, 24). The balcony over the lower terrace is reached from the first
  jumped block at 368 (24 up, to the left).
- `bkBalcony48`, `bkBalcony32`: deck pictures from `bk-tile-terrace-ledges` (the chequer slab; its
  iron rail is cut off and drawn as a `'behind'` dress piece 10 px tall on the same spot), each on
  a stone bracket (`bal-bracket`, behind). P2: the 32 one shakes for 20 ticks and falls 40 ticks
  after it is stood on, and is back when the hero leaves the screen.
- `back-undercroft`: one arch of `bk-hotel-arcade` with its shuttered door, darkened 25 %.
  `back-arcade`: the arcade band, its arch feet on the loggia's floor (rise 16), 96 px tall.
- `ballroomFall`: `bk-floor-break`'s three states over 1056–1136 (whole, cracked at the brace,
  gone), as Ta Prohm's `yardFall`.

### 4.2 What stands where

| Offset               | Piece                                                   | Where                           | Note                                                                                                                                                                                                                       |
| -------------------- | ------------------------------------------------------- | ------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 44                   | `terr-puddle` (terrace-dress)                           |                                 | ripples in the rain                                                                                                                                                                                                        |
| 60                   | (breakable urn)                                         |                                 |                                                                                                                                                                                                                            |
| 84                   | `terr-weed`                                             |                                 |                                                                                                                                                                                                                            |
| 190                  | `roof-lamp` (roof-props: the lit lamp post)             | b                               | lit, halo, pool                                                                                                                                                                                                            |
| 206                  | `terr-table`, 222 `terr-chair`                          |                                 | a `cat` sits on the table (2 frames, tail); P1: it jumps down and runs off right when the hero is within 40 px                                                                                                             |
| 244                  | `terr-suitcase`                                         |                                 | open, empty                                                                                                                                                                                                                |
| 272                  | **`furniture`** (hide-hotel)                            |                                 | COVER, wave 1; `crow-sit`                                                                                                                                                                                                  |
| 328                  | `bal-bracket` + `bal-rail-48`                           | b                               | under and on the balcony                                                                                                                                                                                                   |
| 350                  | `terr-plaster`                                          |                                 |                                                                                                                                                                                                                            |
| 400                  | `terr-urn-small`                                        |                                 |                                                                                                                                                                                                                            |
| 424                  | **`trolley`** (hide-hotel)                              |                                 | COVER, wave 2; `crow-sit`                                                                                                                                                                                                  |
| 500                  | `terr-slates`, 536 `terr-candle` (lit), 560 `terr-weed` | on the slab                     |                                                                                                                                                                                                                            |
| 484                  | `lamp-wall` (lamps, lit)                                | in the undercroft, raise 28     | halo, pool on the back wall                                                                                                                                                                                                |
| 520                  | `terr-puddle`, 552 `terr-plaster`                       | in the undercroft               | drips into the puddle                                                                                                                                                                                                      |
| 596                  | `terr-shutter`, 624 `terr-plaster`                      | in the pit                      |                                                                                                                                                                                                                            |
| 616                  | `bal-bracket` + `bal-rail-32`                           | b                               | the hop                                                                                                                                                                                                                    |
| 676                  | `terr-urn-small`                                        |                                 |                                                                                                                                                                                                                            |
| 716                  | `roof-lamp`                                             | b                               | lit                                                                                                                                                                                                                        |
| 760                  | a gutter stream (`bk-fx-rain`, 6 × 96, 2 frames)        | b                               | falls from the loggia's roof edge onto the stair, a splash at its foot                                                                                                                                                     |
| 840, 920, 1000, 1080 | `lamp-wall`                                             | raise 56, on the arcade's piers | lit, 64 px halo, amber pool on the wall and the floor; moths                                                                                                                                                               |
| 808                  | `terr-bottles`                                          | on the counter                  |                                                                                                                                                                                                                            |
| 856                  | `bal-rail-64`                                           | b, on the gallery               | a `sling` stands here in wave 3                                                                                                                                                                                            |
| 944                  | **`chandelier`** (`bk-chandelier`, state 1)             | `'hang'`                        | its six candles lit (six 2 px flames, one 40 px halo); sways 1 px, period 90. P1: a blow drops it (states 2, 3) on whoever is under it, if `timberProps` or `fallingBlocks` can carry its art without a shared-file change |
| 992                  | **`piano`** (hide-hotel)                                |                                 | COVER, wave 3; `crow-sit`                                                                                                                                                                                                  |
| 1020                 | `terr-chair`                                            |                                 |                                                                                                                                                                                                                            |
| 1040                 | `terr-candle`                                           |                                 | lit                                                                                                                                                                                                                        |

Breakables: `[60, 'urn']`, `[230, 'crate']`, `[328, 'jar', 'top']` (on the balcony),
`[410, 'trunk']`, `[500, 'trunk']` (in the undercroft: it is under the slab, so NOT `'top'`),
`[700, 'armchair']`, `[880, 'cabinet']`, `[1000, 'armchair']`. P1: the furniture barricade
(`bk-barricade-break`, 3 states) at 890 in place of the cabinet.

### 4.3 Scene

```js
terraces: {
  plate: { name: 'back-heath-rain', parallax: 0.03 },         // back-heath darkened 12 %, cooled
  layers: [
    { name: 'veil', parallax: 0.04, drift: -0.12 },           // α 0.14
    { name: 'heath-far-plain', parallax: 0.12, fade: true },  // the ridge WITHOUT the hotel's shape
    { name: 'hotel-long', parallax: 0.35, fade: true },       // my art/hotel-long.png, 720 w, its foot on row 176
  ],
  fronts: [{ name: 'hotel-front', parallax: 1.2 } /* balustrade · urn on a pedestal · fern pot · shutter · block; rain; ground fog at α 0.2 */],
}
```

- `hotel-long` starts with its left pavilion on the screen's left at the forecourt and ends with
  its right pavilion over the landing; it is hidden behind the loggia's ceiling and back wall from
  784 on. Five windows are lit: an amber rectangle (`lit`, α 0.5, breathing slowly, each out of
  step) and a soft 20 px halo on each. P1 (new Bokor-only ambient `curtains`): two torn curtains
  (`bk-life-curtain`, 4 frames, 10 ticks each) blowing out of two dark windows, drawn at the
  façade's parallax.
- Rain: light from −300 to 368, heavy from 368 to 784, none from 784 on. Splashes on every top
  tile under the rain, ripples on puddles. The rain is drawn behind the loggia's ceiling.
- The grade deepens under the loggia: a `dark` wash α 0.12 from 800 to 1152, cut by the three
  wall lamps' pools and the chandelier's.
- Life, all P0: rain, splashes, ripples; the gutter stream; lit windows breathing; crows; the cat;
  moths at lamps; the chandelier swaying and its flames; candle flames; drips in the undercroft.

### 4.4 Waves

| #   | `at` | Hidden first                  | Walkers                                                          |
| --- | ---- | ----------------------------- | ---------------------------------------------------------------- |
| 1   | 270  | `assassin` behind `furniture` | `knife`, `shield`, `grunt`, and a `sling` on the balcony at 304  |
| 2   | 480  | `knife` behind `trolley`      | `shield`, `bomber`, `assassin`                                   |
| 3   | 930  | `assassin` behind `piano`     | `shield`, `bomber`, `ghoul`, and a `sling` on the gallery at 824 |

No fog tide here (the rain thins the fog).

## 5. The fall — READY

`ballroomFall`, as Ta Prohm's yard: the floor cracks at the brace, gives way, the heroes fall one
screen and land on the rubble heap at offsets 16–96 of the Cellars, in a shaft of pale light.
As they land: a burst of `bats` (12, from the vault at offset 150, flying right and up, gone in
120 ticks), plaster dust falling for 60 ticks (motes, pale), two slates dropping after them.

## 6. The Cellars (`scene: 'cellars'`, `tiles: 'bk-cellar'`, 3 screens) — READY

Under the hotel. The rubble heap in a shaft of light, the wine cellar (wave 1), the flooded
cistern under a hole in the vault (over by a broken catwalk, or through the water), the boiler
room (wave 2, steam, a catwalk overhead), the squeeze under a low vault, the kitchens (wave 3, an
iron shelf on chains), and the lift hall.

### 6.1 Ground

```js
ground: [
  [-300, 216], [0, 216],                     // the left wall
  [0, 24], [80, 24], [80, 8], [96, 8], [96, 0],   // the rubble heap he lands on, two treads off it
  [240, 0],                                  // the wine cellar: wave 1 (level 96–240)
  [240, -16], [368, -16],                    // the cistern's bed, under 12 px of water
  [368, 0], [384, 0], [384, 16],             // two steps out of the water
  [528, 16],                                 // the boiler room: wave 2 (level 384–528)
  [528, 40], [544, 40], [544, 16],           // the coal bunker: the step to the catwalk
  [592, 16],
  [592, 0], [704, 0],                        // the squeeze
  [704, 16], [720, 16], [720, 32],           // up into the kitchens
  [768, 32], [768, 56], [784, 56], [784, 32],// the oven's brick base: a hop, and the step to the iron shelf
  [944, 32],                                 // the kitchens: wave 3 (level 784–944)
  [944, 16], [960, 16], [960, 0],            // down to the lift hall
  [1152, 0],                                 // the goods lift at 1040–1136
],
blocks: [                                    // the vault; its top is above the view
  [80, 272, 216, 120],                       // the hole he fell through is 0–80
  [336, 592, 216, 120],                      // the cistern's hole is 272–336
  [592, 704, 216, 48, { solid: true }],      // the squeeze: 48 clear over a floor at 0
  [704, 800, 216, 128],
  [848, 1040, 216, 128],                     // the kitchens' hole is 800–848; the lift's shaft 1040–1136
  [1136, 1152, 216, 128],
],
platforms: [
  { at: 240, width: 48, top: 0, kind: 'bkCatwalk48' },         // the catwalk over the cistern, broken in the middle:
  { at: 320, width: 48, top: 0, kind: 'bkCatwalk48' },         // a 32 jump, loot in the water under the gap
  { at: 448, width: 80, top: 64, kind: 'bkCatwalk80' },        // over the boiler room (from the bunker, 24 up)
  { at: 800, width: 48, top: 72, kind: 'bkCatwalk48' },        // the iron shelf in the kitchens (from the oven's base, 16 up over a 16 gap), in the hole's light
],
exit: { kind: 'lift', at: 1040, width: 96, ride: 600, ease: [40, 60], arriveAt: 8, art: 'goodsLift' },
```

- `bkCatwalk*`: deck pictures from `bk-tile-cellar-ledges` (riveted iron plates, no grating);
  their chains are `'behind'` dress pieces tiled up to the vault. `sink: 1`.
- The water: a Bokor-only strip in world space over 240–368, its surface at rise −4, 12 px deep,
  from `bk-cellar-water`'s top band, α 0.72, drawn over the fighters' legs; a 2-frame ripple line
  on its surface, rings where a fighter stands in it, a pale shimmer on the vault's wall above
  (two `glints`). A half-sunk barrel (from the same painting) stands in it at 304 behind. P2:
  wading is slow.
- The squeeze's ceiling block is solid; everything else overhead is only drawn.

### 6.2 What stands where

The set pieces of `bk-cellar-near` stand at the play plane behind the fighters, each in its own
room (not as a 0.8 layer: they must line up with the rooms).

| Offset             | Piece                                                                    | Where              | Note                                                                                                        |
| ------------------ | ------------------------------------------------------------------------ | ------------------ | ----------------------------------------------------------------------------------------------------------- |
| 20, 56             | `terr-plaster`, `terr-slates`, a broken tile of `bk-floor-break`         | on the heap        |                                                                                                             |
| 124                | `wine-rack` (cellar-near)                                                | b                  |                                                                                                             |
| 156                | `lamp-wall` candle                                                       | raise 48           | lit, halo, pool                                                                                             |
| 180                | `cel-bottles` (cellar-dress)                                             |                    |                                                                                                             |
| 204                | **`barrels`** (hide-cellar)                                              |                    | COVER, wave 1; a `rat` on it in place of the crow (2-frame idle; flushed, it runs off left along the floor) |
| 150, 430, 880      | `bats-hang` (life-bats: three hanging, 2 frames)                         | `'hang'`           | the first three burst when he lands                                                                         |
| 228                | `pump` (cellar-near: the cistern's pump)                                 | b                  | a drip from its spout into the water every 80 ticks                                                         |
| 248, 264, 328, 344 | `catwalk-chain`                                                          | b, up to the vault |                                                                                                             |
| 304                | half-sunk barrel                                                         | b, in the water    | the loot's marker                                                                                           |
| 376                | `cel-bucket`                                                             |                    | a drip lands in it: a ring every 110 ticks                                                                  |
| 424                | `boiler-big` (cellar-near)                                               | b                  | its gauge needle twitches (2 frames); `steam` from its valve                                                |
| 470                | the steam pipe's elbow (from `bk-cellar-front`'s pipes, a 16 × 24 piece) | b, raise 40        | the hazard's mouth: see 6.3                                                                                 |
| 500                | **`boiler`** (hide-cellar: the small boiler)                             |                    | a cover that hides NOBODY; the `rat` on it; a jar behind it                                                 |
| 536                | `cel-coal`                                                               | on the bunker      | 520 `cel-coal-shovel`                                                                                       |
| 572                | `lamp-wall` candle                                                       | raise 56           | lit                                                                                                         |
| 620                | `cel-crate-candle`                                                       |                    | lit: the squeeze's only light, 20 px halo                                                                   |
| 660                | `cel-mushrooms`, 690 `cel-puddle`                                        |                    | three drips in the squeeze                                                                                  |
| 852                | `range` (cellar-near: the range with its rail of copper pots)            | b                  | one pot swings (2 frames, period 100)                                                                       |
| 744                | `cel-pot`                                                                |                    |                                                                                                             |
| 836                | `camp-lanterns`                                                          |                    | lit                                                                                                         |
| 896                | **`laundry-cart`** (hide-cellar)                                         |                    | COVER, wave 3; the `rat` on it                                                                              |
| 926                | `linen-shelf` (cellar-near)                                              | b                  |                                                                                                             |
| 940                | `cel-mop`                                                                |                    |                                                                                                             |
| 984                | `cel-keg`                                                                |                    |                                                                                                             |
| 1004               | `lamp-wall`                                                              | raise 56           | unlit until the zone is clear: the lift's cue                                                               |
| 1034, 1142         | `lift-rail` (`bk-tile-lift-frame`)                                       | b                  | the two guide rails, running up into the shaft                                                              |
| 1128               | `bell` (lamps)                                                           | raise 60           | swings when the zone is clear, 3 frames                                                                     |

Breakables: `[120, 'crate']`, `[304, 'jar']` (in the water), `[410, 'crate']`, `[484, 'jar',
'top']` (on the catwalk), `[512, 'jar']` (behind the small boiler), `[640, 'trunk']`,
`[824, 'jar', 'top']` (on the iron shelf), `[870, 'crate']`, `[980, 'cabinet']`.

### 6.3 Scene, light, hazard

```js
cellars: {
  plate: { name: 'back-cellar', parallax: 0.6 },              // tiled along the zone, lifted 15 % behind the fighters' band
  layers: [],
  fronts: [{ name: 'cellar-front', parallax: 1.2 }],          // pipes above row 50, a barrel and a crate stack below row 160
}
lights: [
  { kind: 'wash', color: 'dark', from: -300, to: 1152, alpha: 0.26, cut: true },
  { kind: 'cone', at: 40, topRise: 216, floorRise: 24, topWidth: 44, floorWidth: 76, alpha: [0.32, 0.12], pool: 0.24 },
  { kind: 'cone', at: 304, topRise: 120, floorRise: -4, topWidth: 40, floorWidth: 64, alpha: [0.3, 0.12], pool: 0.22 },
  { kind: 'cone', at: 824, topRise: 128, floorRise: 32, topWidth: 36, floorWidth: 56, alpha: [0.28, 0.1], pool: 0.2 },
  // an amber wash 28 px wide round every lit candle and lamp of 6.2, alpha 0.12
  // the lift hall, 960–1152: amber 0 → 0.12, lit 0.04 → 0.2 once the zone is clear (Ta Prohm's lift passage)
]
```

- The cones are the cool pale blue-green of the sky, not amber (a new cone colour in Bokor's
  palette if cones are amber only). Motes drift in each (the `shafts`' own).
- Steam pipe: at 470 a jet bursts down and to the left for 50 ticks every 240 (20 ticks of hiss
  first: the elbow shakes 1 px and a wisp shows). The engine's `vents` (Iron Works) if it can be
  drawn as this jet from Bokor's own files; it may hurt as `vents` does. Else it is show only
  (ambient `steam`), P0 either way as a thing that moves.
- Life, all P0: bats (hanging, the burst); the rat on three covers; drips at eight places and the
  bucket's ring; the water's ripple and shimmer; steam at the boiler and the pipe; the gauge; the
  swinging pot; motes in three shafts of light; candle flames at five places; the bell.

### 6.4 Waves

| #   | `at` | Hidden first                            | Walkers                                                            |
| --- | ---- | --------------------------------------- | ------------------------------------------------------------------ |
| 1   | 170  | `assassin` behind `barrels`             | `knife`, `grunt`, `bomber`                                         |
| 2   | 456  | — (the small boiler is the false alarm) | `shield`, `assassin`, `knife`, and a `sling` on the catwalk at 448 |
| 3   | 860  | `assassin` behind `laundry-cart`        | `shield`, `bomber`, `ghoul`, `knife`                               |

## 7. Goods lift ride — READY

Carrier `goods-lift` from `bk-goods-lift-b`, scaled so its deck is 96 wide: `top` = its plank
row, chains from the ends of its cross-head beam up off the screen (`ropes`), its lantern lit, its
bell swinging for the first 60 ticks, a 1 px shake for 20 ticks at the start and the stop. Shaft
about 1400 tall.

| Layer                | Art                                                                                                          | From | Note                                                                                    |
| -------------------- | ------------------------------------------------------------------------------------------------------------ | ---- | --------------------------------------------------------------------------------------- |
| the shaft's brick    | `shaft-brick`: `bk-tile-cellar-fill` darkened 35 %, repeat                                                   | 0    | behind everything, the whole way                                                        |
| the hotel's floors   | `shaft-hotel` (`bk-shaft-hotel`, 384 × 684: kitchen, lobby, corridor, attic)                                 | 200  | the corridor's wall lamp lit (a baked amber halo, 40 px); the attic's round window pale |
| the far guide rails  | `lift-rail` at x 136 and 248, repeat                                                                         | 0    | behind the deck                                                                         |
| the counterweight    | `ride-weight` (`bk-lift-gear`'s weight on its chain), parallax 2 (it passes downward twice as fast) at x 300 | 500  |                                                                                         |
| bats                 | `ride-bats` (the swarm, 2 frames), parallax 1.3, front                                                       | 760  | pour up past the deck as the attic passes                                               |
| dust                 | pale motes, a few `bk-fx-fog-wisps`                                                                          | 600  |                                                                                         |
| the near guide rails | `lift-rail-near` (darkened 40 %) at x 18 and 346, parallax 1.15, repeat, front                               | 0    |                                                                                         |
| the sky              | `back-roof` strip, `fade` in from 85 %                                                                       | top  | the moon comes in behind the head-house                                                 |
| the head-house       | the Roof Terrace's own `lift-head`                                                                           | top  | its wheel turning                                                                       |

Frames wanted (C10): the start in the lift hall, the lobby with its chandelier, the attic with
the bats, the roof with the moon.

## 8. Roof Terrace (`scene: 'roof'`, `tiles: 'bk-roof'`, boss) — READY

Above the fog at blue hour. Out of the lift's head-house, two raised skylight bases, the fight
between them, two chimney tops to hop onto, and the beacon house, the end door, flat on the tiles.

### 8.1 Ground

```js
boss: 'lamplighter', label: 'Roof Terrace', scene: 'roof', tiles: 'bk-roof',
ground: [
  [-300, 0], [104, 0],                       // the lift lands at 8–104
  [104, 16], [136, 16], [136, 0],            // the first skylight base
  [256, 0],                                  // the fight (level 136–256)
  [256, 16], [288, 16], [288, 0],            // the second base
  [384, 0],                                  // level for the beacon house
],
platforms: [
  { at: 104, width: 32, top: 48, kind: 'tile', depth: 16 },    // a chimney's flat top, over the first base
  { at: 260, width: 24, top: 48, kind: 'tile', depth: 16 },    // the second chimney's top
],
```

The tiles' body below the lip is the deep cornice; under row 196 it sinks into the front fog sea.

### 8.2 What stands where

| Offset       | Piece                                                                                            | Where | Note                                                                                                                                                           |
| ------------ | ------------------------------------------------------------------------------------------------ | ----- | -------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 56           | `lift-head` (the head-house of `bk-roof-skyline` with its wheel, or `bk-lift-gear`'s head frame) | b     | the wheel turns while the lift arrives                                                                                                                         |
| 24, 200, 336 | `roof-lamp` (roof-props)                                                                         | b     | lit, 64 px halo, pool on the tiles; moths. P1: they light one by one from the right in the three quiet seconds before the boss, and go out in his second phase |
| 76           | `roof-bucket`, 92 `roof-rope` (roof-dress)                                                       |       |                                                                                                                                                                |
| 120          | `chimney-stack` (kit faces, brick, 32 tall on the base) + two pots behind its top                | b     | the first platform is its top                                                                                                                                  |
| 152          | `roof-vane` (fallen weather vane, no letters)                                                    |       |                                                                                                                                                                |
| 176          | `tank-roof` (roof-props: the water tank, 44 × 38)                                                |       | a cover that hides nobody; a `crow-sit` that flies when the boss appears                                                                                       |
| 216          | `roof-puddle`                                                                                    |       | the moon in it: one glint                                                                                                                                      |
| 232          | `lantern-rack` (roof-props)                                                                      | b     | four small lanterns lit, each a 12 px halo                                                                                                                     |
| 246          | `roof-weed-a`                                                                                    |       |                                                                                                                                                                |
| 272          | `chimney-stack` + `roof-nest` on it                                                              | b     | the second platform                                                                                                                                            |
| 306          | `roof-baluster`, 318 `roof-slates`                                                               |       |                                                                                                                                                                |
| 344          | `off-candles`                                                                                    |       | by the beacon's step, lit                                                                                                                                      |
| (end)        | `bokorDoor`                                                                                      |       | flat on rise 0                                                                                                                                                 |

### 8.3 Scene

```js
roof: {
  plate: { name: 'back-roof', parallax: 0.03 },
  layers: [
    { name: 'fog-sea-far', parallax: 0.06, drift: -0.1 },     // bk-fx-fog-sea, rows 118–200, α 0.6, source-over
    { name: 'roof-skyline', parallax: 0.3 },                  // its foot on row 176, hazed 15 % to #7c98a8 from row 110 down
  ],
  fronts: [
    { name: 'roof-front', parallax: 1.15 },                   // the dark chimney at the left, balusters, slates, a pot
    { name: 'fog-sea-front', parallax: 1.1, drift: -0.2 },    // rows 194–216, α 0.7
  ],
}
```

- Life, all P0: both fog seas drifting; 3 `bats` crossing the moon every 600 ticks; star `glints`
  (6, slow); the moon's path on the sea shimmering (2 `glints` rows); wisps of fog crawling left
  over the tiles (`bk-fx-fog-wisps`, α 0.25, 4 on screen); lamp halos breathing; moths; the
  lantern rack's four flames; candle flames; the crow; the skyline's wheel.
- The fight (P1, Bokor-only files): when the Lamplighter is at half health the fog tide comes in
  over the roof's right end (cover 0.36) and stays, the roof's lamps go out, and 3 ghost lights
  drift over the arena. When he falls the tide draws back, the lamps relight, and the beacon's
  lamp room lights (an 80 px halo) before the door opens.

## 9. Order of work

C0 → C1 → C2 → C3, then the Heath (C4, C5: the fog tide lives or dies there), the Terraces, the
Cellars, the lift, the Roof. If time runs short, cut in this order and tell me: P2s, the amber disc
in the tide, the curtain, the chandelier's fall, Bokor's own breakables sheet. Never cut: terrain
as given, the second routes, every cover and its tell, lamps with halos, the fog tide's roll-in,
rain, the life lists, the door flat on the tiles.

## Changes

### 2026-12-08, the coder's engine notes (accepted)

- Fog α is baked per PNG (`fog-veil-10`, `fog-veil-24`, …); "ground fog only from 440 on" is a
  world-space patch piece, the bands are zone-wide at the zone's α.
- The left silver wash is P1 (the grade's `sun` is right-hand only, a shared file).
- `hideIn` as Koh Ker built it: the hidden raider is the wave's FIRST kind (the wave tables above
  are written that way), trigger within 70 px or a blow on the cover, tell = twitch frames on the
  cover's top (the crow or rat: frame 0 at rest, 1–2 a wing or tail twitch) and a glint, flush =
  the crow climbing away. The three empty covers carry a plain crow or rat and no wave.
- The cable car's cable: bake it into the carrier's picture (a 1 px teal-shade line through the
  two wheels, as wide as the carrier's picture may be, the screen's width if it can) so it hangs
  from a level cable, not from a rope. No jolt.
- Breakables: the game's own crate and jar first; Bokor's own sheet (crate, trunk, jar, urn,
  armchair, cabinet) is P1. Where the tables say `trunk`, `urn`, `armchair`, `cabinet`, use
  crate or jar until then.
- The fog tide runs on a timer until the wave state reaches the ambient draws.
- Entry is `bokorDoorOut` until Koh Ker merges.

### 2026-12-08, relief added after my own silhouette check (no screen is level end to end)

- Cliff Road: the cable station stands on a stone apron one tread up (+72 from 1024); the
  landslide moved to 676 and the tank to 762 so the two covers stand apart.
- Chapel Heath: the drive rises two treads at 928 to a gate court at +16 (wave 3 at 1010, the
  lion at 1036); the Hotel Terraces therefore start at +16 and go four treads down into the
  forecourt.
- Hotel Terraces: the loggia has the bar's counter (a 24 hop at 800–816), a gallery over it
  (`bkBalcony64` at 824, top +64, a slinger in wave 3), a ceiling at 112, and one tread down onto
  the ballroom floor at 1040.
- The Cellars: the oven's base moved to 768–784 and the iron shelf to 800 (in the hole's light).

### 2026-12-08, designer's review of the first export (C0 kits and the layers in `assets/backdrops/bokor/`)

Open until I tick them off in a later entry. Kits (scores now: road 6, heath 5, terrace 5, cellar
6.5, roof 6):

- All kits: one continuous lit edge 2 px tall along every `top` cell and cap top, the same
  brightness in all 8 cells (the walk line must read at a glance). `hang` reads as grey bent
  nails: fern fronds or roots in the leaves ramp, 4–8 px, two of eight cells empty. Faces are the
  kit's own material at the fill's stone size with a 2 px lit left edge (`faceL`) or teal shade
  (`faceR`), never a second texture.
- Road: faces are 5 px cobbles beside 16 px boulders: cut them from the fill. Lift the paving to
  the wet-stone ramp's two lightest so the road is paler than its wall.
- Heath: the fill is a crate of pale eggs with black outlines. Halve its contrast (outline no
  darker than `#2f4c55`, stone no lighter than `#97a8a8`), make 4 of the 8 fill cells larger
  merged boulders from `bk-tile-rock-fill`, lichen in 3 of 8 only. The grass lip one colour family
  on top and caps (`#356052` body, `#8a9a66` tips, 4–6 px, ragged).
- Terrace: the chequer at ONE scale (4 px squares, 2 rows) on top and caps, the pale cornice line
  unbroken across steps. The teal face panels carry marks that read as letters: faces are
  plaster over brick from the fill. No plaster island twice in neighbouring cells.
- Cellar: no grass lip (flagstone, moss in 2 of 8); the floating ledge's underside to `#16272e`.
- Roof: no white seams at the fill cells' edges; faces brick with plaster, the tile lip on top only.

Layers:

- `road-far`: the slope fills the picture to its top (cut off), its haze is a rectangle, bars under
  it. Scale the painted slope to about 110 px tall, foot on row 170, clear sky above row 60; haze
  only its own pixels; ragged tree-line ends.
- `road-mid`: five pieces bunched in a haze rectangle. Spread over 760 px (outcrop 40, trees 210,
  aqueduct 380, hut 520, pylon 650), haze their own pixels only.
- `road-near`, `heath-mid`, `heath-near`: remove the pale pad under each piece. `road-near` holds
  the tree fern twice (one mirrored, 12 % smaller), the handcart, the wall and the log; the street
  lamp and the spirit house are dress pieces at the play plane.
- `heath-far`: red-pink key fringes on trees and villas: fold to the fog ramp. Set the hotel's
  shape between rows 92 and 118, its fog bank down to row 170.
- `heath-front`: the pale wedge and the post with the cross-bar are still in it: out. Pieces are
  10–20 px: make them 30–60 px silhouettes (tussock, two boulders, the fallen baluster), 4 or 5
  over the strip, a 1 px pale rim on each upper-left edge.
- `hotel-long` replaces `hotel-facade`: `key 0.28` (626 × 188) at parallax 0.3, its foot on row
  176, so the pavilions' roofs end at row 5 and nothing is cut by the top (this replaces 0.3214 and
  0.35 in 4.3).
- `hotel-front`: the lamp post is still in it (out), and the pieces are too small: balustrade run
  60 px tall at the left end, the urn on its pedestal 56, the fern pot 34, the leaning shutter 44,
  with gaps of 200 or more.
- `roof-front`: the left chimney's cap is a block on a block and reads as a cross: one flat cap
  with two pots.
- `cellar-near`: its six pieces are dress at the play plane at their sizes in `prompts.md` (wine
  rack 60 tall, boiler 70, range 50, pump 34, barrels 52, linen shelf 60), not a 0.8 layer.
- `fog-low`: the arc outlines along its top still show: fade the top 30 % of the band's alpha to
  nothing. `fog-veil`: a vertical bar at its left end (a bad join): overlap and cross-fade 40 px.

### 2026-12-08, C1 review (Cliff Road terrain and layers, in game): terrain signed off, six fixes

The ground is right: every height, both routes, the shelf, the apron. Scores now: environment 6,
composition 6.5, lighting 6, colour 5.5, terrain 7 (VFX not judged yet). To do, in this order:

1. **The far forest is the darkest, most saturated thing on the screen.** `road-far` must be the
   palest layer after the sky: haze it 55 % toward `#b8c8c4` and pull its saturation down by half,
   so its greens sit between `#8fa3aa` and `#5a7c5c`; its waterfalls stay near white. `road-mid`
   (the pines above all): haze 30 %, and no piece of it taller than 100 px.
2. **Both ground fog bands end in a ruled line** (rows 162 and 196). Their top 40 % must fade to
   nothing along the painted billows, never along a row.
3. **The road's body is a wall of the same cobbles** (worst on the third screen, 64 px tall and
   288 wide). Dress the body below the walk line, as Preah Vihear's `TERRACE_BODY` did, with sunk
   pieces (`[offset, name, -depth]`):
   - `road-buttress` (from `bk-tile-road-face`: the pale pier with its cap, a 16 px wide pier
     from the first joint down to the screen's foot) at 392, 456, 672, 800, 896, 976, 1056, 1120,
   - `road-drain` (the square drain of `bk-tile-road-arches`, 16 × 16) sunk 24 at 420, 728, 928,
     1088, each with a 2-frame trickle falling from it and a dark wet streak 20 px long under it,
   - `road-body-fern` (the fern fronds of `bk-tile-road-under`) sunk 14 at 400, 660, 720, 880,
     960, 1040, 1100, and `road-lichen` (a rust patch 10 × 6 from the same sheet) sunk 30 at 440,
     700, 840, 920, 1010, 1070,
   - the kit's `deep` rows 20 % darker per two rows, so the wall falls into shade toward the
     screen's foot.
4. **The loot shelf's pier is a flat teal shape.** `shelf-pier` and `shelf-stem` are stone: cut
   them from `bk-tile-road-face` with their courses and cap, lit on the left.
5. The kit fixes of the C0 review (walk line, faces, hang).
6. The car's deck flush with the apron (you have it).

Then dress the zone (1.2) and send C2.

### 2026-12-08, C2 review (Cliff Road dressed, in game) and kit sheet 2

Kit sheet 2: road 7.5, heath 7, terrace 7.5, roof 7 pass for now. Cellar 6: its top became a 2 px
line over brick; the floor is pale worn flagstones 6 px thick (two courses of slab joints), then
brick.

Cliff Road now: environment 7, composition 6.5, VFX 6, lighting 7, colour 7, terrain 7.5. The far
haze, the lamp's halo and pool, the drains with their rust, the culvert and the station are
right. What keeps it under 8:

1. **No sea.** The zone's first feeling is height over the sea, and `road-far` covers the plate's
   sea on the first screen. Start `road-far` further right (`shiftX`) so that on the first screen
   the plate's sea and horizon fill the left 45 % of the sky band, with only the mid layer's
   outcrop and its waterfall standing before it; add the two rows of slow silver `glints` on it.
2. **The buttresses are white marble columns.** `road-buttress` is the wall's own stone, one step
   lighter than the wall (`#74878a` lit face, `#56686e` shade, a `#97a8a8` cap only), 14 px
   wide, battered (2 px wider at its foot), and only at 392, 672, 896, 1056. Take out the other
   four.
3. **The ground fog still ends in a ruled row** (row 162, the whole width, clearest on the first
   screen). No straight edge anywhere: fade along the billows.
4. **The loot shelf's pier is still a flat teal ramp.** Stone courses, cap, lit left (C1's 4).
5. **The gully has no waterfall.** `cliff-fall` at 600 behind, its foot at −16, with the animated
   `bk-fx-waterfall`, foam and a mist patch (1.2). It is this zone's centrepiece of life.
6. **The camp is a heap.** Drums, jar, lanterns and the station overlap. New places: `camp-rack`
   872 b, `camp-pot` 896 (its fire lit: flame, 40 px halo, amber pool, smoke: none of that
   shows yet), breakable crate 924, `camp-tent` 948 b, `drums` 980 (the cover: nothing in front of
   it), `camp-lanterns` 1014; the jar at 1004 goes.
7. **The near layer does not read.** Two tree ferns 90 px tall and the handcart should stand
   behind the road on every screen (parallax 0.45): check `road-near`'s size and `offsetY`.
8. **Breakables.** The game's fruit crate and terracotta jar are the warmest, most saturated
   things in a grey world. Bokor's own sheet (teal trunk with brass corners, the lichen jar, the
   weathered crate) moves up to P1-first: do it right after the Heath's terrain.
9. The slinger's shelf: a teal oval shows under it (a puddle piece hanging in the air?): out.

### 2026-12-08, Cliff Road round 2: environment 8, composition 8, VFX 7, lighting 7.5, colour 7.5, terrain 8

The sea, the outcrop, the gully's waterfall and the camp are right. Left for its sign-off (do them
with the life pass, after the Heath's terrain):

- the waterfall: 70 % of its width, α 0.85 (it is a white column now), 2-frame foam where it
  lands and a mist patch over the gully's floor; ground fog lying in the gully,
- the street lamp's halo on the first screen is blown to white: cap every halo at α 0.38,
- the life still missing: moths at the lamp, the frog, drips under the deck and the bridge,
  trickles from the four drains, grass tufts swaying, 5 leaves drifting left,
- the dark rock of `road-front` that passes under the loot shelf reads as a ramp: no front piece
  taller than 40 px, each with a 1 px pale rim on its upper-left edge,
- the cook fire's flame and amber pool must show beside the rack (it hides behind whoever stands
  at 896: move it to 906 and raise its halo to 40 px),
- the cable baked into the car's picture; Bokor's own breakables.

### 2026-12-08, C4 review (Chapel Heath, terrain and first dressing): terrain signed off

Environment 7.5, composition 7.5, VFX 5, lighting 7.5, colour 7.5, terrain 7.5. The station, the
chapel with its lamp, the pagoda beside the water tower, the gate court with the hotel's pale
shape behind are right. To do:

1. **The fog tide reads as a broken picture** (stepped blocks). Use the painting: the front is
   `bk-fx-fog-wall-b`'s own billowed edge and tongues (alpha from brightness, source-over), the
   body behind it a flat fill of the fog ramp at α 0.92. Soften it with a second copy of the edge
   12 px ahead at α 0.45, and let both bob ±2 px out of step on a 120-tick sine. No row-banded
   or blocky edge anywhere.
2. **The water tower stands behind the chapel's roof and reads as its dome.** Nothing of
   `heath-mid` may rise above the chapel's or the pagoda's roofline while they are on the screen:
   put the tower at 600 on the strip (it then stands clear to the right of the pagoda and over the
   drive, as on the second and third screens), the ruin and the pines stay low.
3. **The rock shelf's stem on the drive reads as a ladder** (a narrow striped post). It is a
   rounded boulder 32 tall and 28 wide from `bk-tile-heath-steps`, moss on its top. Nothing in
   this mission may read as a ladder.
4. The heath kit in play: the rust lichen mark repeats under the grass in every cell like a
   ribbon: 3 cells of 8. The fill still reads as a built wall of equal pale stones: every third
   cell a merged boulder two cells wide, joints no darker than `#2f4c55`.
5. The veranda (`bkDeckPagoda`) reads as a stone slab: it is the pagoda's dark timber deck, plank
   ends showing, on two timber posts with a cross brace.
6. Next shots: the stream under the bridge with the hero in it, the veranda with the hero under
   it, the hide tell at the fountain, a tide with raiders walking out.

### 2026-12-08, Heath round 2: environment 8, composition 8, VFX 7, lighting 7.5, colour 7.5, terrain 8

The procedural tide front passes (an ambient effect draws no pictures; no engine change asked).
Two touches: three or four large soft lobes inside its body one step darker (`#dbe5e6` on
`#f2f6f4`), 60–90 px wide, drifting left 0.1 px a tick; and the lamp nearest the front keeps its
amber halo through the first 40 px of fog (drawn after the tide at α 0.25).

Left for the Heath's sign-off (life pass): ghost lights, the stream's 5 px water strip with a
ripple (or three puddles), the sill candle and the owl, moths at four lamps, tufts swaying, the
fountain's tell shot, `bk-fx-fog-part` on raiders leaving the tide, the gate lamp's halo, Bokor's
own breakables.

### 2026-12-08, C6 review (Hotel Terraces terrain) and first looks at the Cellars and the Roof

**Hotel Terraces**: terrain signed off. Environment 7.5, composition 7.5, VFX 6.5, lighting 7,
colour 7, terrain 8. The long façade in the rain, the undercroft with its lamp, the arcade with
the gallery are right. To do:

1. **The loggia's ceiling is a wall of brick and plaster islands over half the screen.** The
   loggia is a one-storey arcade wing in front of the hotel: its ceiling block becomes
   `[784, 1152, 136, 112]`, a 24 px entablature (a pale cornice line top and bottom, plain plaster
   between, no islands), with `bal-rail` pieces standing on it (behind). Above it the sky, the rain
   and `hotel-long` show again. Rain falls above rise 136 there and never under it.
2. **The terrace kit's body is two ribbons of zigzag plaster.** The body is the hotel's own wall:
   plain pale plaster (`#aebbaa`, a few stains and hairline cracks) with brick showing in 2 cells
   of 8 only, one cornice line under the chequer. Same for the kit's `deep` rows, darker.
3. `hotel-long` is as crisp as the play plane: haze it 20 % toward `#a8b8bc`, its lowest third
   10 % darker, so fighters read against it. Five windows lit (amber rectangle + 20 px halo,
   breathing): most are dark in the shots.
4. The chandelier's six candles lit (flames, one 40 px halo, a pool on the floor); the four wall
   lamps' halos at 64 px, α 0.38 (they are faint).
5. The dark ramp-like shape in the pit (a front-layer shutter?) reads as a stair: take it out of
   the pit's span.

**The Cellars**, first look (not a checkpoint yet): two must-fixes before C8.

1. **The wine racks in `back-cellar` read as rows of skulls** (round dark holes with two pale
   dots). Never ship that. I make `art/back-cellar-calm.png` myself: the rack holes filled as
   bottle ends, contrast down 40 % toward `#3f5b5f`, cooled, so the back wall recedes and the
   floor is the palest thing in the room. Use it as the plate.
2. The `barrels` cover is about 20 px tall: every hiding cover is at least 36 tall and 30 wide
   (the pyramid is 48 × 42). The catwalks' chains are posts 40 px tall: chains go up to the vault.
   The cistern has no water yet. The floor is a line: flagstones 6 px thick.

**The Roof**, first look: it is the weakest frame now (environment 6, composition 5).

1. **No moon, no sea of fog, no sky.** The skyline fills the screen edge to edge and is as dark
   and crisp as the play plane. Cut `roof-skyline` into its pieces and place them so the screen's
   left and middle (x 40–250) are OPEN: only the balustrade there (26 rows tall), the moon, the
   sea's silver path and the far fog sea above it. The water tank, the turret and one chimney
   stand in the right third (x 250–384), behind the beacon house; the skylight goes. Haze every
   skyline piece 35 % toward `#7c98a8`.
2. **`roof-front` buries the floor**: the left chimney is 120 px wide and the full height of the
   screen, and its cap reads as a cross. No front piece above row 180 here; the chimney becomes a
   low stack 40 px tall with a flat cap and two pots; the balusters and the pot stay.
3. The tank cover on the arena is small: 44 × 38. The chimney stacks under the two platforms:
   brick, 32 tall, the roof-tile lip as their cap (they are right, keep).

### 2026-12-08, round 3 (Terraces r2, Cellars 2, Roof 2): where every zone stands

| Zone           | Environment | Composition | VFX | Lighting | Colour | Terrain |
| -------------- | ----------- | ----------- | --- | -------- | ------ | ------- |
| Cliff Road     | 8           | 8           | 7   | 7.5      | 8      | 8       |
| Chapel Heath   | 8           | 8           | 7   | 7.5      | 8      | 8       |
| Hotel Terraces | 8           | 8           | 7   | 7.5      | 7.5    | 8       |
| The Cellars    | 7.5         | 7.5         | 7   | 8        | 7.5    | 7.5     |
| Roof Terrace   | 7.5         | 8           | 6.5 | 7.5      | 8      | 7.5     |

Bokor's own breakables settle the colour on the first three zones. The roof with the moon, the
balustrade and the low front is right. The calm cellar wall with the cone of light is right.

Small fixes left on art and terrain:

- Terrace kit: the brick still runs as one zigzag ribbon under the cornice: brick patches in 3
  cells of 8, the others plain plaster with a stain.
- Loggia: the entablature (plain plaster between two cornice lines) and its rails, no rain under
  it, the chandelier's flames and pool.
- Cellars: `barrels` 48 × 42 (wider than tall); chains up to the vault; flagstones 6 px thick;
  the cistern's water; wall candles' halos; then `z4-terrain-1` and `-3` again.
- Roof: the front fog sea (rows 194–216) so the cornice sinks into fog; fog wisps crawling over
  the tiles; 6 star glints; 3 bats across the moon; the moon a touch softer (a 1 px paler rim).

Everything else is the life pass (each zone's "Life, all P0" list) and the two rides. After it,
the final shot set per zone: three screens, the specials of 0.10, one jump frame on the highest
stood-on spot, and for each ride its four frames.

### 2026-12-08, the rides' first frames (ride1-2, ride1-4, ride2-2)

The level cable and the car, the lift with its wheel, bell and lantern are right. One fault in
both rides: **the shaft pictures are at twice the pixel size of everything else** (the cliff's
ferns are as big as the car; the lobby's doors are twice the hero's height).

- `shaft-cliff`: scale 0.3, not 0.5 (about 230 px wide), standing in the screen's right 60 %
  (x 154–384) with its ragged left edge; two different crops stacked, `bk-tile-rock-fill` at the
  kit's own scale behind and between. Ferns on it no larger than 30 px.
- `shaft-hotel`: scale 0.3 (about 230 × 410, a door about 40 px tall), centred between the guide
  rails, the shaft's brick (the cellar kit's fill, darkened 35 %) on both sides and between the
  two stretches (`shaft-hotel`, then `shaft-hotel-b` above it for the upper floors).
- On the cable car ride the open air on the left shows a ruin and a wall floating in the sky
  half way up: nothing of the Heath's layers before 80 % of the ride; until then only the sea,
  the far ridge sinking, the crows, and the cloud.
- The car arrives with the hero at the screen's very edge: `arriveAt` so the car stands at 24–120.

## Punch list for the next coder (2026-12-08, after the first coder's run ended)

I walked all five zones myself in the game (preview on 8895, mission index 16) after the last
export. Not signed off yet. Scores, mine, from the game:

| Zone           | Environment | Composition | VFX | Lighting | Colour | Terrain |
| -------------- | ----------- | ----------- | --- | -------- | ------ | ------- |
| Cliff Road     | 8           | 8           | 7.5 | 7.5      | 8      | 8       |
| Chapel Heath   | 8.5         | 8.5         | 7.5 | 8        | 8      | 8       |
| Hotel Terraces | 8           | 8           | 7   | 8        | 8      | 8       |
| The Cellars    | 8           | 7.5         | 7.5 | 8.5      | 7.5    | 7.5     |
| Roof Terrace   | 7.5         | 8           | 7   | 7.5      | 8      | 7.5     |

What lifts every cell to 8, most worth first:

1. **Entry door.** The mission still opens on `pvOpenEdgeBroken` (a clear picture): there is no
   door at the start. After Koh Ker merges: `entry` = Koh Ker's end door turned round, flat on
   rise 0, cool tint (0.9).
2. **The Heath's gate stands closed across the road while the GO arrow points through it.** Its
   open state when the zone is clear (3.2), closed only while the last wave is up.
3. **Hotel Terraces**: no rain under the loggia (the `rainSpan` wrap); the entablature over the
   loggia is still the zigzag brick ribbon: plain plaster between two cornice lines, rails on it;
   a pool of light under the chandelier.
4. **The Cellars**: the cistern's water strip with its ripple and shimmer (the biggest missing
   effect of the zone); flagstones 6 px thick on every floor (the floors are a pale line on
   brick); the balustrade standing in the lift hall is hotel dressing: out; steam at the boiler
   and the pipe; wall candles' halos and pools; the rat on the covers.
5. **Roof Terrace**: the front fog sea so the cornice sinks into fog (the roof must float on the
   cloud); wisps crawling over the tiles; the lift's ropes run up into the open sky after it
   arrives: end them at the head-house's wheel (or hide them once it stands); the boss's intro
   (lamps lighting one by one) and the tide at half health are P1.
6. **Cliff Road**: the broken bridge's planks are a thin teal bar: two planks 5 px thick, one
   cracked, rope lashings; foam and a mist patch at the waterfall's foot; ground fog in the gully.
7. **The fog tide** everywhere: `bk-fx-fog-part` where a raider crosses its edge, the warning
   lamp's flicker, the lamp's amber halo through the first 40 px of fog; it must follow the wave
   (in when its wave is next, out when the wave is out), not a timer.
8. **Cable car ride**: a column of round boulders (the rock fill as a string of beads) runs down
   the cliff's left edge: the edge is the painted cliff's own ragged outline over open air. The
   cable ends in mid-sky on the left: screen-wide. Frames 1 and 3 (start, the cloud) not yet seen.
   **Goods lift ride**: frames 1, 3, 4 not yet seen (lift hall, attic with bats, roof).
9. The final shot set of 0.10 for every zone and both rides, one jump frame per zone on its
   highest stood-on spot, the door with a 4× crop, the hide tells at the fountain, the trolley,
   the piano, the barrels and the cart.
10. P1 left: the chandelier's fall, the curtains, the gate's three states, the amber disc of a
    `bomber` in the tide, the Lamplighter's pale devils, the stream's water strip, wading.

## Designer's sign-off (2026-12-09)

After P1, P2 and P3 (the coder's frames in `review/` and my own walk in the game), every zone is
8 or more on all six marks. Signed off for the fresh reviewer.

| Zone           | Environment | Composition | VFX | Lighting | Colour | Terrain |
| -------------- | ----------- | ----------- | --- | -------- | ------ | ------- |
| Cliff Road     | 8           | 8           | 8   | 8        | 8      | 8       |
| Chapel Heath   | 8.5         | 8.5         | 8   | 8        | 8      | 8       |
| Hotel Terraces | 8           | 8           | 8   | 8        | 8      | 8       |
| The Cellars    | 8           | 8           | 8   | 8.5      | 8      | 8       |
| Roof Terrace   | 8           | 8           | 8   | 8        | 8      | 8       |

Known and not blocking, in the order I would do them:

1. The entry door: still the clear placeholder; Koh Ker's end door turned round after the merge,
   flat on rise 0, cool tint.
2. The boss stand-in's sand devils are tan in a blue-grey world: tint them to the fog ramp.
3. Cable car ride: in the cloud only a faint ghost of the car shows; the lantern's amber halo
   should burn through it. A paler upright band stands beside the cliff's edge on the open side.
4. Goods lift ride: as the roof comes down, the front fog shows as a flat block under the tiles
   for a moment: fade it in with the roof's plate.
5. Not seen by me: jump frames on each zone's highest spot, and the hide tells at the fountain,
   the trolley, the piano, the barrels and the cart (the car's leap I saw).
6. P1 never built: the chandelier's fall, the curtains, the gate closed during the last wave, the
   amber disc of a `bomber` in the tide, the Lamplighter's fog phase, wading.

## After quality round 1 (2026-12-09): the designer's part

The fresh reviewer did not pass round 1 (`quality/round-1.md`); my sign-off above was too easy and
is withdrawn. From here every checkpoint is judged against that report, row by row. Art I made for
its list, all final game-size PNGs in `ROOT/concepts/stages/bokor/art/` (scripts beside them):

| File                           | Size                      | Use                                                                                                                                                                                                                                                                                                             |
| ------------------------------ | ------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `kit-heath-rows.png`           | 128 × 32                  | row 0 = the heath kit's `fill` ×8, row 1 = its `deep` ×8: coursed rubble, moss seams, a crack and a lichen mark in one cell each. Any cell tiles beside any other. Replaces the painted slabs; no per-block shading on top of it                                                                                |
| `kit-terrace-rows.png`         | 128 × 32                  | `fill` (plaster, stains, a moulded string course along its foot) and `deep` (banded rustication, plain). No brick in the cells any more                                                                                                                                                                         |
| `terr-brick-a.png`, `-b`, `-c` | 26 × 16, 16 × 22, 34 × 12 | three fallen-plaster patches, placed by hand, unevenly: at most two on a screen, never two of one shape on a screen                                                                                                                                                                                             |
| `terr-blind-arch.png`          | 26 × 36                   | a shallow blind arch in the plaster: two under the lower terrace (offsets 220, 300, sunk so their sills stand 4 px over the forecourt's line), one under the landing                                                                                                                                            |
| `terr-vent-slit.png`           | 8 × 14                    | a vent slit with a rust streak: one per screen                                                                                                                                                                                                                                                                  |
| `kit-cellar-rows.png`          | 128 × 48                  | row 0 = `top` ×8 (flagstones 6 px thick with a lit edge, joints and a shaded foot, brick under), row 1 = `fill`, row 2 = `deep`: a cooler, darker brick in running bond with slate bricks mixed in. The courses line up from row to row                                                                         |
| `back-cellar-long.png`         | 904 × 216                 | the Cellars' back wall, drawn ONCE at parallax 0.6 (never tiled): racks and barrels (two bays, behind the heap and the wine cellar), the boiler bay, a blind arch (the squeeze), the range with its copper pots, jar shelves (the kitchens), a dark blind arch (the lift hall). Lit points on its seven candles |
| `shaft-cliff-tall.png`         | 230 × 554                 | the cliff of the cable car ride with its own ragged outline on the open (left) side, a 1 px dark rim there, no sky left in it, its foot dissolving in a dither over the last 40 rows                                                                                                                            |
| `heath-skirt-cliff.png`        | 230 × 488                 | the same cliff from just under its grass rim: the rock under the Chapel Heath, seen only from the ride                                                                                                                                                                                                          |

The cable car ride with them (replaces section 2's table where they differ):

- The car starts on the right (the road's apron) and ends on the left (the Heath's apron at
  24–120), so the cliff it rises beside is the Heath's own: `heath-skirt-cliff` hangs under the
  Heath's first screen at x 120–350, its top touching the bottom of the Heath's tiles (as Preah
  Vihear's `rim-skirt`), with the kit's `deep` rows darkened 30 % filling x 350–384 beside it and
  the engine's opening for the lift left clear at 24–120. Nothing has sky under it.
- Below it the cloud. Below the cloud the Cliff Road's own tiles, camp and station go down with
  the scroll until they leave the screen: nothing of the road may hang in the air. If the engine
  drops the zone's tiles when a ride starts, a fog band rises with the car from the first tick
  and covers the cut.
- The sea and the road's far layers show only below the cloud; above it the Heath's plate and
  layers. No cliff returns after the cloud other than the Heath's own.

### 2026-12-09, where the round-1 list stands after three fresh walks (designer)

Checked by me in the game, in a freshly reloaded tab, against `quality/round-1.md`.

Closed: rows 3, 4, 6, 7?, 8, 9, 10, 11, 12, 13, 15, 16, 17, 18, 20 of its table (7, the stray
outline, I did not look for again); "Every zone" 1 (light), 2 (edges) for the rows named; the
fog tide; the heath, terrace, cellar and road fills; the cellar's three rooms and colour; steam;
the cistern and stream water; the roof's ground (−16 / 0 / +16 / +48, a grating over a well, the
tank on a deck), its half-health fog and pale whirlwind, the beacon; both rides' pictures; the
fall's shaft and debris; the first-screen outcrop.

Open, the coder's (report bullets nobody has answered yet):

1. Terraces terrain 5: the "piano" cover is a jar under a sheet, smaller than a raider. A real
   sheeted grand piano from `bk-hide-hotel` (52 × 38 or more).
2. Terraces terrain 4: the grey rubble heap repeats through the zone: vary it (a slate pile, a
   broken shutter, a cafe chair).
3. Terraces composition 2: the front urn over the grand stair moves left of the first step.
   Terraces VFX 2–3: the chandelier's fall; rain splashes on the tiles; a drip line at the eave.
4. Cellars terrain 3: an underside for the brick mass over the squeeze (arch stones, a pipe,
   drips). Cellars environment 2: the kitchens' furniture barricade.
5. Roof VFX 1: the intro (lamps lighting one by one). Roof lighting: lamp pools on the tiles and
   a moon rim on the left edges of the stacks and tank. Roof colour: a cool tint on the stand-in
   boss and his raiders until his own frames exist.
6. Cliff Road lighting: an amber pool at the camp fire and at the culvert's candle; the station
   lamp's halo when the car is ready. Composition 2: the loot shelf clear of the car's back.
7. The hiding tell: the hat brim as a brim (not a block); a frame that shows the raider rising
   and leaping on the real wave.
8. Heath VFX 4: ghost lights readable.

Open, not Bokor's: row 1 (start edge, until Koh Ker merges), row 19's hole edge and "Every zone"
4's crow order (shared engine, with the Koh Ker coder), row 21's stand-in boss (his frames).

### 2026-12-09, ready for quality round 2 (designer)

The eight open bullets are answered (frames `review/r6-*`, `r7-*`), each checked by me against
`quality/round-1.md` from the coder's frames, and where marked in my own freshly reloaded tab:

- Terraces: a real sheeted grand piano (seen in my tab); varied rubble; the urn left of the stair;
  rain splashes; no rain or drips under the loggia's roof.
- Cellars: an underside for the mass over the squeeze; the kitchens' barricade (as dressing).
- Roof: the intro (lamps dark, then lit, then the boss); a pool under the lamp, a moon rim on the
  stack; the stand-in in a greyed sheet with the moonlit multiply, his bolt in fog with an amber
  core.
- Cliff Road: pools at the camp fire and the culvert's candle; the car's lamp lit when ready; the
  shelf clear of the car; the hiding tell in four frames on the real wave (rest, a straw hat's
  brim over the car's roof, half risen, the leap with dust).
- Heath: ghost lights.
- Cable car ride (ridden by me start to arrival): the fog band over the road's cut, no sea after
  the cloud, the Heath on its own rock, a quoin over the seam, no mirrored rock.
- Front layers: no pale outlines; the soft rubble block and the frame with rungs are out.

Left out on purpose: the chandelier's fall (needs a shared-engine change).

Known exceptions for the round-2 reviewer: row 1 (the start edge, until Koh Ker's door merges);
row 19's hole edge and the crow's order in the tell (shared engine, asked of the Koh Ker coder);
row 21 (the boss is a stand-in until his frames exist).

Not re-checked by me after the last fixes: the fall from its first tick (it would not trigger in
my tab while a hidden raider was pending), the goods lift ride (last seen in `r2-row20-*`), the
roof's pool and rim at 1× (seen only in the coder's 3× crop).

The coder reports the full check green: 10390 tests passed, 1 skipped; only Bokor's own recorded
run changed.

### 2026-12-09, after quality round 2: art in `art/r2/` (designer)

Round 2 passed the Heath and the Terraces; the Cliff Road, the Cellars and the Roof are at 7.5 on
one to three marks, the rides and the fall under 8 (`quality/round-2.md`). Art cut for its list,
final game size, with the scripts that made it:

| File                                              | Size                         | Where                                                                                                                                           |
| ------------------------------------------------- | ---------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------- |
| `road-mid.png`                                    | 760 × 216                    | replaces the game's: each piece cut to its own outline from the painting, one tree piece, then hut, aqueduct, pylon; feet on row 188 dissolving |
| `road-far.png`                                    | 590 × 216                    | replaces the game's: no mirror image, both ends sloping down to nothing, the foot melting into mist                                             |
| `shelf-under-48a/48b/32.png`                      | 48 × 18, 32 × 18             | under each tile shelf, in place of the flat dark bar                                                                                            |
| `ride-fog-band.png`                               | 768 × 120                    | the cable ride's cloud in the stage's own soft fog (replaces the scalloped one in `art/`)                                                       |
| `station-head-rock.png`                           | 120 × 60                     | the rock under the head station's ledge                                                                                                         |
| `fall-hole-rim.png`                               | 96 × 40                      | a ragged rim of paving, joist ends and laths drawn over the engine's hole                                                                       |
| `shaft-day-160/124/96.png`                        | 82 × 168, 82 × 132, 68 × 104 | the Cellars' daylight on the landing, the cistern and the kitchens' gold, pool baked at the foot                                                |
| `steam-wisp-0..3.png`                             | 18 × 44                      | the boiler's and the pipe's steam as a rising wisp, four frames                                                                                 |
| `roof-well.png`                                   | 56 × 22                      | the well's brick lining and warm glow; no front piece or front fog over 236–308                                                                 |
| `roof-chimney-plinth.png`                         | 28 × 34                      | the face of the new +32 plinth: ground `[96,16],[112,16],[112,32],[136,32],[136,0]`, platform `{ at: 112, width: 24, top: 64 }`                 |
| `lift-opening-shaft.png`, `lift-opening-curb.png` | 104 × 64, 112 × 8            | the goods lift's opening in the roof slab                                                                                                       |

### 2026-12-09, round-2 list after the third coder's `r8` and `r9` frames (designer)

Checked against `quality/round-2.md` in the coder's frames; the shelves and the roof also in my
own reloaded tab.

Closed: Cliff Road (one tree piece cut to its outline, the far hill's ends, both shelf undersides,
the stray outline, puddle rings, gully mist); the Cellars (three daylight cones with motes, steam
wisps, cistern rings and glint, chains, bats); the Roof (the well reads as a lit brick pit the
hero stands in, a +32 plinth with the chimney top at +64); the fall (a ragged hole in deep teal
with joist ends and laths, no pale column, bats); the goods lift (an opening with its shaft, a
lantern pool, grit and cold streaks; the deck sits over the opening at the last tick); the cable
car (a fog floor rides 24 px under the deck the whole way, so nothing of the road hangs in clear
air; the lantern lit through the white-out; rock under the head station's ledge); the small
balcony on two posts.

Open:

1. Cable car: the fog floor's top is a ruled line with two hairlines over it. `art/r2/` has the
   fix, mine: `ride-fog-band.png` without thin wisps and `ride-fog-floor.png` (768 × 112) with a
   billowed top; use the floor picture as it is and drift it slowly.
2. Leftovers on the two passed zones: N2 (the hotel block showing early at the Heath's gate), N3
   (a paler rectangle over the stair block right of the undercroft), N4 (a straight tint line
   down the hotel's front where the pavilion meets the body).
3. Engine asks with the Koh Ker coder: the raider rising from behind his cover for two or three
   frames before the leap.

`bk_layers.py` now loads `road-far` and `road-mid` from `art/r2/`.

### 2026-12-09, my own walk after the third coder's last change (fresh reload)

Seen by me in the game: the cable car ride at ticks 130, 220, 400 and 470; the Cellars' landing,
cistern and kitchens; the roof with the hero standing in the well. All of round 2's fixes for
those hold: the fog floor under the car is billowed (no ruled line, no hairlines), nothing of the
road hangs in clear air, the Heath arrives on rock; the three daylight cones, the wisps and the
cistern's light read; the well is a lit brick pit.

Left for the next coder, all small:

1. Cable car, about tick 130: a stippled (chequer-dither) strip lies across the cliff's left edge
   and again right of the car (rows about 95–105 of the 216). It is the veil baked on
   `shaft-cliff-tall` by `bk_cliff_veil.py`: make it a soft alpha band or drop it.
2. Cable car, about tick 220: a paler block with a straight left edge stands under the car's deck
   down into the fog (the car's lit frame or the station showing through): no straight edge.
3. The fog floor's slow drift (shaft layers have no drift: an engine ask).
4. N2, N3, N4 of `quality/round-2.md` (the passed zones' leftovers).
5. The raider rising from behind his cover before the leap (engine ask).

Not seen by me after the fixes: the fall in motion and the goods lift ride (the coder's `r9`
frames only); the Cliff Road's first screen and shelves in my tab were seen before the last art
swap.

### 2026-12-09, after quality round 3: art in `art/r3/` (designer)

Round 3 passed the Cliff Road, the Terraces, the Cellars, the Roof and the goods lift. Three marks
are at 7.5 (`quality/round-3.md`): the Heath's VFX (the tide's parting swirl is a hard ball), the
cable ride's edges (a hut fixed over the sea, dither patches), the fall's environment (one dark
wall). Art cut for them:

| File                                 | Size      | Where                                                                                                                                                                                                                                  |
| ------------------------------------ | --------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `tide-wisp-0..3.png`                 | 80 × 48   | the fog parting round a raider who steps out of the tide: sideways sweeps on both sides of an open gap, at most half opaque, 4 ticks a frame. New names: `fx/tide-part-*` stays for the whirlwinds, the old puffs and the cover's dust |
| `fall-shaft.png`                     | 384 × 684 | replaces the game's: adds a torn floor's edge with a hanging beam (rows 188–262), a doorway into a dark room (298–376) and a pipe run across the shaft (438–456)                                                                       |
| `ride-wisp-a.png`, `ride-wisp-b.png` | 256 × 22  | soft wisps for the cliff on the cable ride, in place of the dithered veil strips                                                                                                                                                       |
| `halo-amber.png`                     | 48 × 48   | a round lamp halo with a smooth rim (M4)                                                                                                                                                                                               |
| `steam-wisp-0..3.png`                | 18 × 44   | thinner, curling steam (M5)                                                                                                                                                                                                            |

### 2026-12-09, round-3 list closed (designer's own walk, fresh reload)

Seen by me in the game after the fourth coder's fixes: the Heath's first wave with raiders
stepping out of the tide (thin fog sweeping aside, no ball); the cable car ride at ticks 80, 220,
290–340 and 440 (no hut over the sea, no dither patch, no block under the deck, the cloud floor
swallows the road and drifts, nothing of the sea after the cloud but the Heath's own plate); the
fall at ticks 45, 72, 88, 104 and 140 (the torn floor's edge, the doorway and the pipe run each
cross the screen, then the landing in its shaft of light). From the coder's crops: the round lamp
halo and the redrawn steam wisp (one per source).

Small things left:

1. Cable car, white-out (ticks about 290–380): the cable stops at the car's right wheel and
   hangs in mid-air once the cliff is gone: it must run to the right edge too.
2. Cable car, about tick 300: the cliff's top leaves at the bottom right as a stippled strip with
   a flat top: a soft alpha fade on `shaft-cliff-tall`'s top rows.
3. N2, N3, N4 of the reviewer's leftovers (the hotel showing early at the Heath's gate; a pale
   rectangle over a stair block; a tint line down the hotel's front).

The coder reports the full check green: 10437 tests; only Bokor's recorded run changed.

### 2026-12-09, cable ride: two edges closed, one pop open (designer)

From the fourth coder's frames (`review/r10-ride1-0300.png`, `r10-ride1-0300-0356-sheet.png`):
the cable now runs off the right edge through the white-out, and the lower cliff's top fades
into the cloud. Both closed.

Open, found in the same sheet: between ticks 342 and 346 the Heath's cliff goes from nothing to
a full dark cliff over the right 60 % of the screen in four ticks, over a clear sky. The coder's
guess, not confirmed: the Heath's skirt rock rides on the Heath's band, and the shared ride
render only draws a band once it is within two screens, so it arrives all at once. Two ways:

- data only (`bokor-rides.js`): move the front `fog-veil-90` band so the white-out is still
  dense at ticks 335–355 and the cliff arrives inside it; or
- an engine option from the Koh Ker coder so a dress piece can fade in by ride progress
  (0.58–0.66), which is the better look.

Still open besides: N2, N3, N4 of the reviewer's leftovers.

### 2026-12-09, the Heath's cliff on the cable ride: accepted as a ghost in the cloud (designer)

`review/r10-ride1-heath-cliff-in-2.png` (ticks 325, 340, 346, 355): nine front fog bands, each
held to about 0.78, cover the whole screen from about tick 312 to 385. The car and its amber
lantern stay readable through them, and the Heath's rock first shows at tick 346 as a pale ghost
at about a third of its strength, then firms up as the fog thins. That reads as rock looming out
of cloud, not as a pop: accepted.

To make it better still (engine asks for the Koh Ker coder, not needed for 8): a dress piece that
fades in by ride progress, and the carrier's lantern glow drawn over the front layers so the fog
can be fully dense while the lamp burns through.

Open besides: N2, N3, N4.

### 2026-12-09, Bokor on Koh Ker: the new start signed off (designer)

Bokor is mission 18 (index 17) and opens on Koh Ker's end door turned round. From the fifth
coder's frames (`review/r11-*`): the door stands flat on the Cliff Road's tile lip with one
straight bottom row, nothing is cut inside the screen, the hero comes out and down the steps at
the right height, and the spirit house, crate, puddle and milestone read beside it. The old open
edge and the fern rock that covered it are gone (the fern is cleared from `road-front`).

Colour: Bokor's way-in uses its own baked copy of the door, `doors/koh-ker-out-mist.png`
(`scripts/bk_entry_door.py`: 25 % toward grey, × `#dfe8e6`, darkest shadows 30 % toward
`#2f4c55`), picked by `entryInMist: true`. Koh Ker's own end door is unchanged. This closes
round 1's row 1, the start-edge exception.

The tour frames (camp, cable ride at 220, chapel, loggia, kitchens, lift end, roof well, end
door) show nothing moved. Not seen in my own tab; the full check was still running.
