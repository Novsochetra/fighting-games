# Mission 17, Koh Ker: build spec

Written by the KK designer for the KK coder. `plan.md` is the story and the mood; this file is what
to build. Where the two differ, this file wins. Sections are marked READY as they are sent.

Status: 0 Global READY, 1 Jungle Road READY, 2 The Moat READY, 3 Hoist ride READY, 4 Lower Tiers
READY, 5 Pedestal ride READY, 6 Upper Tiers READY, 7 The Summit READY. Changes after the first
send are listed at the end under "Changes".

Priorities: **P0** must be in for a zone's sign-off, **P1** should be in for the mission's
sign-off, **P2** only if everything else is signed off.

## 0. Global

### 0.1 Units and words

- View 384 × 216. Base line `GROUND_Y` 184. One block is 16 px. `rise` is px above the base line,
  so rise 48 is screen row 136. Offsets are px from the zone's left wall.
- There is no camera y. **No ground is below rise 0** (the plan's maps go to −48: this spec has
  re-based every zone so its lowest floor is rise 0). The highest thing a fighter stands on is
  rise +96, so his head stays under the HUD's rows.
- A walked riser is 8 px. A stair is treads 16 wide and 8 high (the kit's `half` cell). A jumped
  step is 16. A gap the hero must jump is at most 32 wide, and never also a step up.
- Every wave is fought on a level run of at least 112 px (7 blocks). The runs are named per zone.
- Engine words are Preah Vihear's and Ta Prohm's: zone fields `tiles`, `ground`, `moats`,
  `platforms` (`kind: 'tile'`, `depth`), `blocks`, `backs`, `dress`, `breakables`, `waves`,
  `lights`, `fallingBlocks`, `timberProps`, `fences`, `exit: { kind: 'lift' }`; scenes with
  `plate`, `layers`, `fronts`, `ambient`, `grade`; rides with `carrier` and `shaft.layers`; the kit
  atlas `kit-<kit>.png` (rows `top`, `fill`, `deep`, caps and faces, `under`, `hang`, `half` and
  ledges, `back`). If a name is different in the code, map it and tell me; do not redesign.

### 0.2 The mission

```js
name: 'Koh Ker', theme: 'kohKer', boss: 'thmor',
reinforcements: ['knife', 'assassin', 'scrapper'],
crates: ['ration', 'sword', 'ration', 'spear', 'ration', 'axe'],
entry: the Koh Ker entry building (kk-door-entry, turned round), endWall: kk-door-end
zones: road (2.5 screens) · moat (3.5, exit lift 'hoist') · tiers (3, exit lift 'pedestal')
       · upper (3, exit lift 'pedestalTop') · summit (boss)
```

- `thmor` is a new enemy type that copies `colossus` whole (body, sprite, kit), `name: 'Me Thmor'`,
  hp as the boss of mission 16 plus the game's usual step. No new moves in P0/P1.
- Stand-ins: Leaf Lurker = `assassin` in a `hideIn` wave. Pry Raider = `roller`. Stone Porter =
  `shield`. `macaque` and `vulture` are themselves.
- Rides are show only, as on Preah Vihear: they start when the zone is clear and every hero stands
  on the lift; nobody fights and nobody is hurt on them. (The plan's fights on the rides are cut.)
- Three rides: the hoist (after The Moat), the pedestal (after the Lower Tiers), and a short last
  ride on the pedestal (after the Upper Tiers, P1; if it is trouble, the Upper Tiers' exit is the
  same pedestal with `ride` halved and nothing else new).
- The storm wind only leans the art and blows leaves: it never pushes a fighter (no `wind` field).
- The lightning mast is a show in P0 (a bolt on the mast's tip, a flash, thunder shake); P1 it
  hurts whoever is within 24 px of the mast's foot, raiders too, after a 90-tick hum and glow.
- `kk-cover-stone`'s pillar on its basin is **not used anywhere** (it reads as a holy thing).
- The Summit's safe step is the raiders' planked hatch (`sm-hatch`), not a pedestal.
- Version 1.24.0.

### 0.3 The picks (looked at, full size)

| Twins                         | Pick                                                                                                        | Why                                                                                                                                                                                               |
| ----------------------------- | ----------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `kk-door-entry`, `-b`, `-c`   | **`kk-door-entry`**                                                                                         | steps and plinth on one straight bottom row, nothing under it; `-b` has a stray line under the steps                                                                                              |
| `kk-door-end`, `-b`, `-c`     | **`kk-door-end`**                                                                                           | the only one that is a sanctuary (a tiered stone roof with a finial), so it does not look like the entry house again; trim the black line under it (1–2 rows) so the last row is steps and plinth |
| `kk-sky-storm`, `-b`          | **`-b`**                                                                                                    | less black; the rain curtain sits right of the middle; lift anything darker than `#1c2c3c` to it                                                                                                  |
| `kk-pyramid`, `-b`            | **`kk-pyramid`**                                                                                            | face-on, seven tiers, one stair, the crane on the flat top; crop the black band under the trees                                                                                                   |
| `kk-red-gate`, `-b`           | **`-b`**                                                                                                    | a whole doorway with a warm inside, no hole in it. CHECK its top row: if the sapling touches the picture's top, cut the sapling off at the brick                                                  |
| `kk-tiers-above`, `-b`        | **`kk-tiers-above`**                                                                                        | face-on and even, no dark return on the right                                                                                                                                                     |
| `kk-summit-crane`, `-b`       | **`-b`**                                                                                                    | its legs stand whole on stone footings; the first one's legs run out of the picture                                                                                                               |
| `kk-cover-road`, `-b`         | **`kk-cover-road`** (cart, shrine, mound)                                                                   | bigger and richer; `-b`'s brick pile is kept as `cover-bricks`, a cover with nobody                                                                                                               |
| `kk-cover-stone`, `-b`        | **`kk-cover-stone`** lintel and block stack; `-b`'s block stack as `cover-blocks-b`                         | the pillars are not used                                                                                                                                                                          |
| `kk-lift-deck`, `-b`          | **`kk-lift-deck`**                                                                                          | posts at the two ends, the deck clear between them                                                                                                                                                |
| `kk-lift-pedestal`, `-b`      | **`-b`**                                                                                                    | flatter, wider top to stand on, whole pallet                                                                                                                                                      |
| `kk-tile-lift-frame`, `-b`    | **`kk-tile-lift-frame`**                                                                                    | square bays with a cross, not a ladder                                                                                                                                                            |
| `kk-tile-tier-top`, `-b`      | both                                                                                                        | 4 `top` cells from each, so the lip never repeats                                                                                                                                                 |
| `kk-tile-top-caps`, `-b`      | **`-b`**                                                                                                    | its pale gold rim on the left edges is the storm light                                                                                                                                            |
| `kk-fx-lightning`, `-b`       | **`kk-fx-lightning`** bolts, `-b`'s cloud flash                                                             |                                                                                                                                                                                                   |
| `kk-boss`, `-b` and the slams | not used in the game (the boss is `colossus`); `kk-boss` goes on the summary card only if the card needs it |

Not used: `kk-tile-tier-steps` (balusters, not steps: build steps from `half` cells),
`kk-mock-tiers` (a target to build toward, look at it), `kk-cover-stone` pillars, `kk-lurker`,
`kk-porter`, `kk-prybar` (reference only).

### 0.4 Light, colour and grading

One sun, on the **upper left**, behind the hero. The storm comes from the **right**. Shade is teal,
then slate: never purple, never black.

| Where         | Sky plate     | Key light               | Shade     | Grade in game (theme `kohKer`)                                                                                              |
| ------------- | ------------- | ----------------------- | --------- | --------------------------------------------------------------------------------------------------------------------------- |
| Jungle Road   | `back-road`   | green-gold `#f0e890`    | `#2a4c58` | multiply `roadWash` `#e4f0c4` α 0.10; sun `greenGold` α 0.08                                                                |
| The Moat      | `back-moat`   | warm white `#fff0c0`    | `#2a4c58` | multiply `moatWash` `#fff4dc` α 0.06; sun `whiteGold` α 0.10                                                                |
| hoist ride    | moat → tiers  |                         |           | cross-fade with the plate                                                                                                   |
| Lower Tiers   | `back-tiers`  | white-gold `#fff6d0`    | `#3e6a70` | multiply `tiersWash` `#fff0cc` α 0.08; sun `whiteGold` α 0.14                                                               |
| pedestal ride | tiers → storm |                         |           | cross-fade                                                                                                                  |
| Upper Tiers   | `back-storm`  | pale gold rim `#f8e8a0` | `#2c4a5c` | multiply `stormWash` `#c8dce6` α 0.22; sun `paleGold` α 0.16                                                                |
| The Summit    | `back-storm`  | the same, harder        | `#1c2c3c` | multiply `summitWash` `#b4ccd8` α 0.28; sun `paleGold` α 0.18; `phaseTwo`: multiply `rainWash` `#88a8bc` α 0.40, sun α 0.06 |

- The sun's glow lies along the screen's **left** edge here (Preah Vihear's lies along the right).
  If `zone-grade.js` only knows the right edge, give the grade a side (`sun: [name, alpha, 'left']`
  or a theme-level `sunSide: 'left'`), general, and list the file in `engine-files.txt`.
- All hex above goes in `src/art/painted-themes/koh-ker.js` only.
- Readability: behind the fighters' bodies the picture is pale or mid-tone (haze, lit water, the
  pale back wall, pale canopy haze). Dark masses sit above head height, below the feet, or in the
  front layer below row 150.

Ramps for the export's folds (concept scripts only):

| Ramp            | Colours, dark to light                            |
| --------------- | ------------------------------------------------- |
| teal shade      | `#14222c` `#1c3440` `#2a4c58` `#3e6a70` `#5c8c8c` |
| slate storm     | `#1c2c3c` `#2c4a5c` `#3d5068` `#5c7890` `#8cb0c0` |
| laterite, brick | `#4a1e1a` `#7a3024` `#a8482c` `#cf6a38` `#e89a54` |
| earth           | `#3c241c` `#5e3626` `#864a2e` `#a86238` `#c88a50` |
| honey sandstone | `#5a4634` `#8c6c46` `#b88e56` `#dcb878` `#f2deaa` |
| bleached stone  | `#56605e` `#8a9088` `#b8b8a4` `#dcd8c0` `#f4f0dc` |
| leaf            | `#24382c` `#3a5434` `#5a7038` `#8a9448` `#c4c070` |
| straw, dry      | `#8a6a30` `#b89040` `#d8b860` `#f0dc98`           |
| timber, rope    | `#3a2a22` `#5a3e2a` `#8a6238` `#b8895a` `#d8b47c` |
| light           | `#f0d070` `#f8e8a0` `#fff6d0`                     |

- Every exported file is folded to these (plus each sky's own blues and whites): near layers and
  kits 48 colours, fronts and sprites 32–40, a 1 px `#14222c` outline on keyed sprites where Kulen
  has one.
- **The hero's green is his alone.** Krea painted emerald grass on `kk-tile-road-under`,
  `kk-tile-road-steps`, `kk-hoist-head`, the offering's leaf, `kk-road-front`, `kk-tiers-front`:
  fold every saturated green (hue 100–160°, saturation over 0.55) to the leaf ramp, and the grass
  lips of the Jungle Road to straw and olive as on `kk-tile-road-top`.
- No black: anything darker than `#14222c` in a kit, a layer or a sprite is lifted to it, except
  1 px outlines and the insides of doorways (warm brown `#3a2a22`).

### 0.5 Tile kits

Four kits: `kk-road`, `kk-moat`, `kk-tier`, `kk-top`. A kit must read as ONE material. Krea painted
the sheets of one kit in different hues (the road's caps and ledges are slate, its top is rust; the
moat's caps are teal stone, its top is orange laterite): the export fixes that, as Preah Vihear's
did. The sheet in bold is the kit's truth; every other sheet is refolded to its ramps.

| Kit       | Look                                                                                                                   | `top`                                                                                                    | `fill`, `deep`                                                                                                                                | caps, faces                                                                                                                                                             | `under`, `hang`                                                                                         | `half`, ledges                                                                                                               | `back`                                                                               |
| --------- | ---------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------ |
| `kk-road` | rust-red laterite earth in lumps under a lip of straw grass, fallen leaves and tiny ferns; roots                       | **`kk-tile-road-top`**                                                                                   | fill: its cobble courses; deep: `kk-tile-road-fill` scaled so a lump is 8–12 px, darkened 25 %, roots kept                                    | `kk-tile-road-caps` (left cap as painted; right cap refolded from slate to the earth ramp two steps darker, its green lip to straw)                                     | `kk-tile-road-under` (cut the emerald strip off its top; roots and clods kept), hang: its longest roots | half: `kk-tile-road-steps` root steps refolded to earth + straw; ledges: `kk-tile-road-ledges` refolded to earth             | `kk-tile-tunnel-back` refolded: earth ramp, 35 % darker, toward `#2a4c58`            |
| `kk-moat` | a rounded pale sandstone kerb over orange laterite blocks with small holes; green-black at the waterline               | **`kk-tile-moat-top`**                                                                                   | fill: its two laterite courses; deep: `kk-tile-moat-fill` scaled so a block is 16 px, 20 % darker                                             | `kk-tile-moat-caps` refolded from teal to laterite, kerb kept pale; the lowest course of every cap and face that stands in water gets a 4 px wet band `#2a4c58` at 50 % | `kk-tile-moat-under`                                                                                    | half: kerb + one course from `moat-top`; ledges: the three `kk-tile-moat-piers` refolded to laterite with the kerb kept pale | —                                                                                    |
| `kk-tier` | honey-buff sandstone courses with charcoal lichen streaks under a cornice overgrown with olive grass and ferns         | **`kk-tile-tier-top`** + `-b`                                                                            | fill: `kk-tile-tier-fill` scaled so a block is 16 × 8 px (two courses a cell); deep: the same 20 % darker and cooler                          | caps from `kk-tile-tier-ledges`' sides (honey), NOT `kk-tile-tier-caps` (too dark): left cap lit, right cap two steps down the ramp; faces `kk-tile-tier-face`          | `kk-tile-tier-under`                                                                                    | half: cornice + one course from `tier-top`; ledges: `kk-tile-tier-ledges`                                                    | `kk-tile-tier-backwall` as it is (pale cream: the fighters read on it), darkened 8 % |
| `kk-top`  | bare bleached stone: a pale chipped cornice lit pale gold, courses under it falling to teal-slate; dry tufts bent left | `kk-tile-top-top`, its top course refolded to bleached stone lit `#f4f0dc`, lower courses to slate storm | fill: `kk-tile-top-fill` refolded to mid bleached (`#b8b8a4` centre) and scaled to 16 px blocks; deep: the same toward `#3d5068`, 30 % darker | **`kk-tile-top-caps-b`**; faces `kk-tile-top-face` (lit strip on the left kept)                                                                                         | `kk-tile-top-under`                                                                                     | half: from `kk-tile-stair-run` (one tread, lit top); ledges: `kk-tile-top-ledges`                                            | `kk-tile-tier-backwall` refolded to bleached stone, 15 % darker, cool                |

- `top` ×8: eight different cells, picked per column by a hash. Grass may stand up to 4 px above
  the walk line; feet stand in the grass, not on it.
- Light is baked from the LEFT here: `capL` and `faceL` are the lit ones, `capR`/`faceR` shade.
- `deep` darkens 20 % per two rows going down, to at most 40 % (`depthShade`), toward teal shade.
- Check every kit laid out as its zone's map before any dressing goes on (`mock_kits.py`), and
  send me that picture: `review/kit-<name>.png`, at 3×.

### 0.6 The doors

- `kk-door-entry` → `assets/sprites/props/doors/koh-ker-in.png` (and whatever second file the
  door pipeline wants for the turned copy). It is turned round for the game: its steps come down
  to the right, onto the Jungle Road at rise 0. Its base row lies on the road with nothing under
  it. Game size: the doorway 40 px tall on screen (the hero is 30), so about 150 × 150 sprite px
  → 2 sprite px per world px as the other doors.
- `kk-door-end` → `koh-ker.png` (+ `koh-ker-out.png` for Bokor's start). Same size rule. It stands
  on the Summit's paving at rise 16, flat, the steps on the left.
- Run `tools/side_doors.py` for `opening`, `steps`, `feetY`. **Check both in the game** next to
  Pine Ridge's: the bottom row of steps and plinth sits on the walk line from end to end, no gap,
  nothing floating, nothing dug in. Screenshot each: `review/door-entry.png`, `review/door-end.png`.
- The entry's lantern (the purple-grey bracket lamp by the door) is refolded to timber and light:
  no purple.

### 0.7 Hiding raiders: `hideIn`

`hideIn(kinds, cover)` in `ambushes.js`, general (Bokor uses it with its own art):

- **Cover** is a prop on the play plane, solid to look at, never breakable, never hit for damage.
  It is drawn in front of the hidden raider (he is not drawn at all while hidden) and behind the
  fighters after. Game sizes below; never smaller than 36 × 30 px.
- **The tell** is data the mission passes: `{ tuft, glint, burst, period, near, leap }`.
  - `tuft`: a small sprite on the cover's top (Koh Ker: the leaf cape's tuft, 2 frames) that
    twitches for 10 ticks every `period` (120) ticks,
  - `glint`: two small glints beside the tuft that blink while a hero is within `near` (120) px,
  - `burst`: the effect when he leaps (Koh Ker: leaves, 12 of `kk-fx-leaves`, and the
    `kk-fx-ambush` burst frame for 8 ticks).
  - A cover with nobody behind it shows nothing, ever.
- **The leap**: when a hero is within `leap` (70) px of the cover, or a blow lands on the cover,
  he vaults over its top (the drop ambush's leap off a perch: `climb`, `leapVy`, `grit`) and lands
  on the hero's side, attacking. If a blow on the cover started it, he lands dazed (stunned 45
  ticks).
- He counts as part of the wave that names him: the wave is not cleared while he hides, and once
  every walking raider of the wave is down he leaps by himself after 90 ticks, so a zone never
  waits on a hidden raider the player did not find.
- He is in place from the moment the zone is laid out, so the tell is seen from far off.
- Tests: unit (the tell's phases, the trigger by distance and by blow, the daze, the self-leap),
  integration (a zone with a cover and a `hideIn` wave runs to clear), a recorded run of the new
  mission.

Cover sprites (`assets/sprites/props/` or where Preah Vihear's set pieces live; your call):

| Name              | From                 | Game size w × h (px) | Tuft sits at                              |
| ----------------- | -------------------- | -------------------- | ----------------------------------------- |
| `cover-cart`      | `kk-cover-road` 1    | 50 × 46              | on the tilt's top, a third from the right |
| `cover-shrine`    | `kk-cover-road` 2    | 40 × 44              | on the broken top                         |
| `cover-mound`     | `kk-cover-road` 3    | 44 × 56              | (nobody hides here)                       |
| `cover-bricks`    | `kk-cover-road-b` 2  | 40 × 36              | (nobody)                                  |
| `cover-lintel`    | `kk-cover-stone` 1   | 50 × 40              | at the high end                           |
| `cover-blocks`    | `kk-cover-stone` 3   | 40 × 50              | on top, middle                            |
| `cover-blocks-b`  | `kk-cover-stone-b` 3 | 38 × 44              | on top, middle                            |
| `cover-stack`     | `kk-cover-camp` 1    | 46 × 40              | on the tarp's ridge                       |
| `cover-crate`     | `kk-cover-camp` 2    | 36 × 46              | on the pedestal's top                     |
| `cover-windbreak` | `kk-cover-camp` 3    | 40 × 56              | over the top rail                         |

Tell art from `kk-fx-ambush`: the big tuft (top right) and the tuft at lower left as the two tuft
frames, scaled to about 14 × 10 px; the two glint marks; the burst (top left).

### 0.8 Dressing names

Cut each sheet with `pieces`, left to right, top row first, and name them so:

| Sheet                                             | Names in order                                                                                                                                           | Game height (px)                           |
| ------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------ |
| `kk-dress-road-nature`                            | `rd-grass` `rd-drygrass` `rd-fern` `rd-leaves` `rd-stump` `rd-pebbles` `rd-funguslog` `rd-mushrooms` `rd-orchid` `rd-anthill`                            | 6, 16, 10, 6, 14, 4, 9, 6, 12, 10          |
| `kk-dress-road-things`                            | `rd-candles` `rd-offering` `rd-pot` `rd-lamp` `rd-cookfire` `rd-wheel` `rd-rope` `rd-finial` `rd-bricks` `rd-post`                                       | 12, 9, 9, 8, 10, 14, 8, 10, 12, 16         |
| `kk-dress-moat-nature`                            | `mt-reeds` `mt-lotus` `mt-frog` `mt-mooring` `mt-driftwood` `mt-kerbstone` `mt-fishpot` `mt-spears` `mt-stone` `mt-arum`                                 | 18, 12, 8, 16, 6, 8, 9, 16, 5, 14          |
| `kk-dress-moat-things`                            | `mt-feet` `mt-drum` `mt-column` `mt-bricks` `mt-colonette` `mt-candles` `mt-incense` `mt-lantern` `mt-fragment` `mt-basin` `mt-garland-a` `mt-garland-b` | 12, 10, 16, 12, 8, 12, 10, 16, 9, 12, 9, 9 |
| `kk-dress-tier-nature` (the two middle rows only) | `tr-grass` `tr-fern` `tr-sapling` `tr-lichen` `tr-weed` `tr-leaves` `tr-hangtuft` `tr-tuft` `tr-chips` `tr-nest` `tr-moss` `tr-block`                    | 6, 8, 10, 6, 8, 5, 10, 8, 5, 6, 6, 8       |
| `kk-dress-tier-things`                            | `tr-mallet` `tr-prybar` `tr-chisels` `tr-rope` `tr-crate` `tr-lantern` `tr-gourd` `tr-sawhorse` `tr-broom` `tr-poles`                                    | 12, 8, 8, 12, 14, 12, 9, 14, 12, 12        |
| `kk-dress-top-nature`                             | `tp-grass` `tp-tuft` `tp-lichen` `tp-slab` `tp-chunk` `tp-cairn` `tp-twigs` `tp-nest` `tp-bowl` `tp-lump` `tp-feather-a` `tp-feather-b`                  | 12, 7, 5, 5, 7, 10, 10, 6, 6, 8, 4, 4      |
| `kk-dress-top-things`                             | `tp-tarp` `tp-lantern` `tp-lantern-lit` `tp-bell` `tp-sack` `tp-candles` `tp-stub` `tp-crates` `tp-chain` `tp-jar`                                       | 12, 12, 12, 16, 9, 12, 12, 14, 6, 10       |
| `kk-summit-props`                                 | `sm-pedestal` `sm-block` `sm-hatch` `sm-lantern` `sm-rack` `sm-crate` `sm-rubble` `sm-bell`                                                              | 30, 24, 16, 20, 20, 18, 10, 22             |
| `kk-obstacles`                                    | `ob-drums` `ob-barrow` `ob-stump` `ob-basin`                                                                                                             | 18, 16, 16, 16                             |
| `kk-road-near`                                    | `spirit-house` `brick-stump` `lean-to` `roller-cart` `bale-sledge` `fallen-trunk`                                                                        | 34, 44, 46, 30, 22, 30                     |
| `kk-moat-near`                                    | `feet-pedestal` `drum-roped` `drum-stack` `doorway` `sort-table` `fig-basin`                                                                             | 26, 16, 36, 64, 30, 56                     |
| `kk-tiers-near`                                   | `fig-blocks` `scaffold-tower` `tripod-crane` `block-stack` `tarp-shelter` `nest-stump`                                                                   | 70, 84, 84, 26, 30, 36                     |
| `kk-top-near`                                     | `lattice-crane` `wicker-crate` `mast` `tarped-pedestal` `stone-planter` `tool-rack`                                                                      | 130, 32, 110, 44, 28, 26                   |

- Everything here stands on the play plane with its last row on the walk line (grass may hide its
  foot by 1–2 px). Anything that would float (a painted shadow under it) loses the shadow.
- "Never two alike side by side" and at least 16 px between two pieces' edges unless the list
  below sets them together on purpose (a candle by a shrine).
- Animated in P1: `rd-candles`, `mt-candles`, `tp-candles`, `rd-lamp`, `rd-cookfire` flames flicker
  (2 frames made in the export by shifting the flame's top 1 px, as Preah Vihear's braziers, or
  the game's own flame ambient on them); `kk-life-spout` 4 frames; the oxen 2 frames; lotus bob.

---

## 1. Jungle Road (2.5 screens, 960 px), kit `kk-road` — READY

Out of the door, into the trees. Soft green-gold morning, mist low on the road, a roof of leaves.

### 1.1 Ground

```js
ground: [
  [-300, 0], [96, 0],
  [96, 8], [272, 8],                                  // wave 1's run, 176
  [272, 16], [288, 16], [288, 24], [304, 24], [304, 32],
  [320, 32], [320, 40], [336, 40], [336, 48],          // five walked steps onto the bank
  [416, 48],                                           // the bank, held by the giant's roots
  [416, 0], [512, 0],                                  // the dry gully's floor
  [512, 16], [528, 16], [528, 32], [544, 32], [544, 48], // three jumped block steps out
  [736, 48],                                           // the ruin's platform, wave 2's run, 192
  [736, 64], [864, 64],                                // the looters' yard, wave 3's run, 128
  [864, 56], [880, 56], [880, 48], [896, 48], [896, 40],
  [912, 40], [912, 32], [928, 32], [928, 24], [944, 24], [944, 16],
  [1260, 16],                                          // walked down to the moat's bank
],
platforms: [
  { at: 416, width: 32, rise: 48, kind: 'tile', depth: 16 },   // the bank's overhang over the hollow
  { at: 432, width: 112, rise: 48, kind: 'kkTrunk' },          // the fallen giant across the gully
  { at: 360, width: 32, rise: 72, kind: 'tile', depth: 16 },   // root ledge over the bank, loot
  { at: 648, width: 64, rise: 80, kind: 'kkLintel' },          // a lintel across two stumps, a slinger
],
backs: [[416, 448, 32, 0, 'back-hollow']],                     // the hollow's wall under the overhang
```

Heights: 0, +8, +48, +64, the gully at 0 under the +48 trunk, ledges at +72 and +80. Two routes
over the gully: along the trunk, or down through the gully (the hollow with its shrine and loot)
and up the three block steps.

- `kkTrunk`: `kk-bridge-trunk` cut to the trunk alone (no painted plants or black corners round
  it): the root plate at its left sits on the bank's overhang (root plate about 40 px tall, most of
  it above the deck line is fine, it stands behind the walk line), the walked top is one straight
  row, 112 px long; its broken right end rests on the ruin's platform edge at 544. Bracket fungus
  and the two ferns under it kept. A fighter walks ON it.
- `kkLintel`: from `kk-tile-supports`, the lintel of four honey blocks on two timber stumps,
  64 × 32 px, legs to the ground.
- The gully's two walls are the kit's faces with roots; `under` teeth and `hang` roots under the
  overhang platform and under the root ledge.

### 1.2 Layers

| Order      | Art                                                                                                                                                                                                                                             | Parallax | Where                                                                                                                |
| ---------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------- | -------------------------------------------------------------------------------------------------------------------- |
| plate      | `back-road` (`kk-sky-road`)                                                                                                                                                                                                                     | 0.03     | the pyramid's tip must be in view over the first screen: `shiftX` so it sits right of the middle at the zone's start |
| far        | `road-far`                                                                                                                                                                                                                                      | 0.12     | its foot on row 172, hazed 0.35 toward `#e6e2a8`                                                                     |
| mid        | `road-mid`: the five pieces placed over 560 px with gaps of 40–70 px, order: giant tree, bamboo, tower in roots, termite cathedral, dead tree; trees 150–190 px tall (the giant's cut top is hidden by the roof of leaves), tower 110, mound 60 | 0.25     | feet on row 180, haze 0.25, `groundhaze` rows 110–180                                                                |
| play plane | kit, dress, props, fighters                                                                                                                                                                                                                     | 1.0      |                                                                                                                      |
| front top  | `road-canopy`, 504 × about 70 px hanging from row 0; a second copy shifted by half so it never repeats in view; it thins out and stops by offset 820 (the sky opens toward the moat)                                                            | 1.2      | drawn after fighters; no leaf lower than row 62                                                                      |
| front      | `road-front` pieces, 30–60 px tall, all below row 150, gaps of 200 px or more: fern at 60, buttress fin at 330, mossy log at 600, ginger at 840                                                                                                 | 1.3      | dark, with the green-gold rim on the left                                                                            |

No near parallax layer: the near pieces stand on the play plane as `behind` dressing, so they rise
with the ground.

### 1.3 Dressing (`dress`), from the left

`'behind'` pieces stand behind the fighters and the other pieces.

```js
dress: [
  // screen 1: the road
  [20, 'rd-post'], [44, 'rd-grass'], [70, 'rd-pebbles'], [104, 'rd-fern'],
  [120, 'spirit-house', 'behind'], [112, 'rd-candles'], [140, 'rd-offering'],
  [150, 'cover-mound', 'behind'], [176, 'rd-drygrass'], [200, 'oxen', 'behind'],
  [262, 'rd-wheel'], [250, 'rd-leaves'],
  // the bank
  [300, 'rd-mushrooms'], [344, 'rd-orchid'], [366, 'rd-grass', 'top'], [384, 'rd-anthill'],
  [400, 'rd-drygrass'],
  // the gully and the hollow
  [420, 'rd-candles'], [434, 'rd-lamp'], [452, 'rd-funguslog'], [478, 'rd-pebbles'],
  [496, 'rd-fern'],
  // the ruin's platform
  [556, 'rd-bricks'], [580, 'brick-stump', 'behind'], [632, 'rd-finial'], [690, 'rd-leaves'],
  [668, 'rd-grass', 'top'], [712, 'rd-pot'], [724, 'rd-stump'],
  // the looters' yard
  [744, 'lean-to', 'behind'], [760, 'rd-cookfire'], [784, 'rd-rope'], [820, 'bale-sledge', 'behind'],
  [850, 'rd-post'],
  // down to the bank
  [876, 'rd-grass'], [906, 'rd-mushrooms'], [934, 'rd-drygrass'],
],
```

- `oxen`: `kk-life-oxen`, the pair at 44 px tall, behind the cart, heads down grazing; P1 they
  lift their heads (frame 2) when the Lurker leaps.
- Hanging from the overhang and the root ledge: the kit's `hang` roots (the kit does it).
- The covers with a Lurker are props, not `dress`: see 1.5.
- `roller-cart` and `fallen-trunk` (of `kk-road-near`) are spare: use `fallen-trunk` `behind` at
  470 lying in the gully if the gully looks empty.

### 1.4 Light and air

```js
grade: { multiply: ['roadWash', 0.10], sun: ['greenGold', 0.08] },
ambient: [
  // shafts through the leaves, slanting down to the right from the upper left
  { kind: 'shafts', plane: 'back', world: true, slope: 0.4, fade: [0.2, 0.08],
    shafts: [{ x: 60, width: 14, floor: 184 }, { x: 236, width: 18, floor: 176 },
             { x: 388, width: 12, floor: 136 }, { x: 610, width: 20, floor: 136 },
             { x: 800, width: 14, floor: 120 }] },
  { kind: 'mist', plane: 'back', y: 160, height: 24, drift: 0.2, strength: 1.2 },
  { kind: 'motes', plane: 'back', count: 26, drift: 0.3, top: 40, bottom: 176 },
  { kind: 'motes', plane: 'front', count: 10, drift: 0.9, top: 40, bottom: 190 },
  { kind: 'butterflies', plane: 'back', count: 6, top: 110, bottom: 176, drift: 0.5 },
  { kind: 'birds', plane: 'back', period: 1100, y: 34 },          // the hornbill, far off
  { kind: 'leaves', plane: 'front', count: 8, drift: 0.9, wind: 0, fleck: true },
],
lights: [
  // the hollow: cool shade with the lamp's amber pool
  { kind: 'wash', color: 'shade', from: 416, to: 448, topRise: 32, bottomRise: 0, alpha: 0.22 },
  { kind: 'wash', color: 'amber', from: 422, to: 448, topRise: 28, bottomRise: 0, alpha: 0.16 },
],
```

Still air: nothing leans, leaves fall straight. P1: the mist thins over the yard (it is higher).

### 1.5 Covers, breakables, hazards, waves

| Offset | What                                                                                                                                                        | Notes                                                                                                                                                                         |
| ------ | ----------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 224    | `cover-cart`, a Lurker behind it                                                                                                                            | the stage's new trick, shown once, alone, on open ground: wave 1's walkers come from the right only, and not before the hero has seen the tuft twitch (the wave opens at 150) |
| 150    | `cover-mound` (nobody), `behind`                                                                                                                            | teaches that an empty cover shows nothing                                                                                                                                     |
| 600    | `cover-shrine`, a Lurker                                                                                                                                    | on the ruin's platform                                                                                                                                                        |
| 792    | `cover-stack`, a Lurker                                                                                                                                     | in the yard                                                                                                                                                                   |
| 836    | the tripod hoist (`kk-hoist-block`: whole, rope cut, block down), as a `timberProps` hazard re-skinned: one blow drops its block on whoever stands under it | P1 if the re-skin is trouble; P0 it stands as dressing                                                                                                                        |

```js
breakables: [[76, 'jar'], [330, 'crate'], [462, 'jar'], [570, 'crate'], [700, 'sack'],
             [656, 'jar', 'top'], [772, 'crate'], [856, 'sack']],
waves: [
  { kinds: ['knife', 'grunt'], at: 150, from: 'right' },  + hideIn(['assassin'], cover at 224)
  { kinds: ['scrapper', 'knife', 'sling'], at: 620 },     + hideIn(['assassin'], cover at 600)
  { kinds: ['shield', 'knife', 'roller'], at: 780 },      + hideIn(['assassin'], cover at 792)
],
```

- Breakables use Koh Ker's own art (`kk-breakables-crates`, `-jars`: whole and broken states) if
  the theme can carry its own; if not, the game's.
- Loot: one pick-up on the root ledge (360, +72), one in the hollow (428), one on the lintel.

### 1.6 What I will look at (send these)

`review/z1-road-01.png` the door and the first screen · `-02` the cart, tuft at rest · `-03` the
tuft's twitch and the glints · `-04` the leap · `-05` the bank, the gully, the trunk and the hollow
· `-06` the ruin's platform with the lintel · `-07` the yard and the steps down · plus one with
fighters in a fight on each run. Native 384 × 216 scaled 3×, PNG.

---

## 2. The Moat (3.5 screens, 1344 px), kit `kk-moat` — READY

The pyramid whole across the water. Bright late morning, glints on the water.

### 2.1 Water

The water is SEEN here (the game's moats lie under the screen). The waterline is row **196**.

- Behind the play plane: `moat-water` (`kk-moat-water` from its waterline down), parallax 0.6, its
  waterline on row 150, down to row 216: the moat reaching back to the far bank.
- At the play plane: the same water as a band from row 196 down, drawn after the kit's piers,
  caps and the low bridge's posts, at 0.85 alpha, so everything that stands in water stands IN it.
  White-gold glints on it (`glints` ambient) and a 1 px pale line at 196.
- A fall into a `moats` span splashes at row 196 (the splash and the rings there, not under the
  screen), costs what the game's water costs, and puts the hero back on the last ground he stood
  on. If the moat's level is one number for the whole game, give a moat span its own `level`
  (general, in `engine-files.txt`).

### 2.2 Ground

```js
ground: [
  [-300, 16], [112, 16], [112, 24], [128, 24], [128, 32],
  [352, 32],                                   // the causeway, wave 1's run, 224
  [384, 32], [464, 32],                        // a short run between two gaps
  [480, 32], [496, 32],                        // a stub, one block
  [520, 32], [552, 32],                        // the pier left standing
  [576, 0], [608, 0],                          // the islet's shore
  [608, 16], [624, 16], [624, 32],             // two jumped block steps
  [832, 32],                                   // the islet, wave 2's run, 208
  [864, 32], [880, 32], [880, 40], [896, 40], [896, 48],
  [1104, 48],                                  // the Red Gate's platform, wave 3's run, 208
  [1104, 56], [1120, 56], [1120, 64],
  [1344, 64],                                  // the inner court, wave 4's run, and the hoist
],
moats: [[352, 384], [464, 480], [496, 520], [552, 576], [832, 864]],
platforms: [
  { at: 496, width: 80, rise: 0, kind: 'kkBambooLow' },           // the bamboo bridge, low on the water
  { at: 584, width: 32, rise: 32, kind: 'tile', depth: 32 },   // a second pier, standing on the shore
  { at: 272, width: 64, rise: 64, kind: 'kkLintel' },          // a lintel across two stumps, a slinger
  { at: 688, width: 48, rise: 56, kind: 'tile', depth: 16 },   // a slab on the leaning doorway's top
],
fences: [1092],                                                // the raiders' palisade in the gate
```

- Write each moat's two sides as the engine wants them (the points above only name the runs). The
  ground between 496 and 576 is water except the pier 520–552; the low bridge spans 496–576 at
  rise 0 behind the pier (the pier stands in front of it: the bridge's deck passes behind the
  pier's shaft, or stops at it and starts again: your call, send me the picture).
- Heights: 0 (shore, bridge), +16 (bank), +32 (causeway, islet), +48 (gate), +64 (court, lintel).
  Two routes over the wide gap: up, pier to pier (gaps 24, 32, 24); down, drop onto the bamboo
  bridge, the shore, the two block steps.
- `kkBamboo`: `kk-tile-bridge-bamboo`, a deck of bamboo culms end-on under a rail, 8 px deck;
  short posts into the water every 32 px. It bobs 1 px when stepped on (P2).
- The fence at 1092 is `kk-barricade-break`'s three states (whole, half, down), 44 px tall.

### 2.3 Layers

| Order      | Art                                                                                                                                                                                                                          | Parallax | Where                                                                                                                              |
| ---------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------- | ---------------------------------------------------------------------------------------------------------------------------------- |
| plate      | `back-moat`                                                                                                                                                                                                                  | 0.03     |                                                                                                                                    |
| far        | `pyramid`: 400 × about 150 px, its tree band on rows 118–150, joined left and right with `kk-canopy-sea` hazed 0.4 so the band runs the layer's whole width; the pyramid's middle in view from offset 200 to 1100 (`shiftX`) | 0.12     | haze 0.2 toward `#f1e9c4`; its top no higher than row 12                                                                           |
| far bank   | `moat-mid`: the five ruins on their waterline on row 150, spread over 700 px; a mirrored, squashed (40 %) copy under each at 0.3 alpha is its reflection                                                                     | 0.25     | haze 0.25                                                                                                                          |
| water      | `moat-water`                                                                                                                                                                                                                 | 0.6      | rows 150–216                                                                                                                       |
| gate       | `red-gate` (`-b`), 96 × about 112 px, standing on the gate platform's walk line (rise 48), centred at offset 1000, `behind`; its doorway is dark warm brown; two fire baskets lit (the game's flame)                         | 1.0      | its two jamb colonettes cut out, darkened 0.3, drawn in FRONT of the fighters at the same place (the hero passes through the gate) |
| play plane | kit, piers, bridge, dress, props, fighters                                                                                                                                                                                   | 1.0      |                                                                                                                                    |
| water band | see 2.1                                                                                                                                                                                                                      | 1.0      |                                                                                                                                    |
| front      | `moat-front`: reeds at 40, lotus leaves with buds at 420, the mooring post at 700, the sunk carved block at 980, arrowhead leaves at 1260; all below row 150                                                                 | 1.3      | dark with a white-gold rim on the left                                                                                             |

The pyramid is the picture of the mission: nothing in the mid or near layers may stand in front of
its stair and top between offsets 300 and 800.

### 2.4 Dressing

```js
dress: [
  // the bank
  [24, 'feet-pedestal', 'behind'], [64, 'mt-mooring'], [84, 'feet-pedestal', 'behind'],
  [50, 'mt-reeds'], [104, 'mt-kerbstone'],
  // the causeway
  [150, 'mt-colonette'], [176, 'mt-candles'], [210, 'mt-fishpot'], [300, 'mt-bricks'],
  [336, 'mt-kerbstone'],
  // the broken spans
  [392, 'mt-spears'], [430, 'mt-stone'], [448, 'mt-driftwood'], [486, 'mt-lantern'],
  [504, 'mt-lotus', -8], [560, 'mt-lotus', -8], [528, 'mt-frog', 'top'],
  // the shore and the islet
  [582, 'mt-reeds'], [596, 'mt-arum'], [650, 'drum-roped'], [676, 'doorway', 'behind'],
  [730, 'mt-drum'], [760, 'mt-garland-a'], [790, 'mt-column'], [812, 'mt-incense'],
  [742, 'fig-basin', 'behind'],
  // the gap, the spout
  [838, 'mt-lotus', -8], [866, 'spout', -22],
  // the Red Gate's platform
  [910, 'mt-fragment'], [940, 'fire-basket'], [1060, 'fire-basket'], [1076, 'mt-bricks'],
  // the inner court
  [1126, 'sort-table', 'behind'], [1150, 'mt-basin'], [1196, 'drum-stack', 'behind'],
  [1216, 'mt-garland-b'], [1232, 'mt-lantern'],
  [1240, 'hoist-foot', 'behind'], [1226, 'treadwheel', 'behind'],
],
```

- `mt-lotus` at −8 floats on the water band in the gaps (its foot on row 196); P1 it bobs 1 px.
- `spout`: `kk-life-spout`, 4 frames at 8 ticks each, set in the gate platform's left wall, its
  water falling to row 196 with a white foam frame there.
- `fire-basket`: the two iron baskets on poles painted on `kk-red-gate` are part of the gate; if
  they cut cleanly, use them; else Preah Vihear's brazier bowl. Small hard-edged flames, the game's
  glow drawn additive over them.
- `hoist-foot` (`kk-hoist-foot`, about 150 × 44 px: winch, crates, lantern, the two posts): the
  two posts stand either side of the lift at 1248 and 1336. `treadwheel` (`kk-treadwheel`, 64 px
  across) stands behind the left post, turning only while the lift moves (rotate in 8 steps).
- Life: an egret (`kk-life-birds`, standing frame) on the shore at 590 that takes off (flying
  frame, up and left) when a hero comes within 60 px, P1; a monitor lizard (`kk-life-critters`) on
  the causeway at 330 that slides off into the gap at the same cue, P1; dragonflies over the water
  (the butterflies ambient with `kk-life-insects`' dragonfly, or as it is), P0.

### 2.5 Light and air

```js
grade: { multiply: ['moatWash', 0.06], sun: ['whiteGold', 0.10] },
ambient: [
  { kind: 'glints', plane: 'back', top: 152, bottom: 180, count: 18 },
  { kind: 'glints', plane: 'front', top: 198, bottom: 214, count: 12 },
  { kind: 'mist', plane: 'back', y: 146, height: 12, drift: 0.15, strength: 0.6 },  // haze on the far water
  { kind: 'butterflies', plane: 'back', count: 6, top: 150, bottom: 190, drift: 0.8 }, // dragonflies
  { kind: 'birds', plane: 'back', period: 1400, y: 40 },
  { kind: 'motes', plane: 'back', count: 8, drift: 0.3, top: 60, bottom: 170 },
],
```

### 2.6 Covers, breakables, waves

| Offset | What                                  |
| ------ | ------------------------------------- |
| 232    | `cover-lintel`, a Lurker (wave 1)     |
| 600    | `cover-blocks-b` on the shore, nobody |
| 716    | `cover-blocks`, a Lurker (wave 2)     |
| 1160   | `cover-cart`, a Lurker (wave 4)       |

```js
breakables: [[160, 'jar'], [296, 'crate', 'top'], [400, 'jar'], [660, 'crate'], [800, 'sack'],
             [920, 'jar'], [1070, 'crate'], [1140, 'sack'], [1210, 'crate']],
waves: [
  { kinds: ['knife', 'sling', 'scrapper'], at: 230 },          + hideIn(['assassin'], cover at 232)
  { kinds: ['scrapper', 'knife', 'jackal'], at: 730 },         + hideIn(['assassin'], cover at 716)
  { kinds: ['shield', 'sling', 'knife', 'roller'], at: 990 },
  { kinds: ['shield', 'juggernaut', 'knife'], at: 1190 },      + hideIn(['assassin'], cover at 1160)
],
exit: { kind: 'lift', at: 1248, width: 96, ride: 420, ease: [40, 60], arriveAt: 8, art: 'hoist' },
```

### 2.7 What I will look at

`review/z2-moat-01` the bank with the pyramid across the water · `-02` the causeway and the lintel
· `-03` the broken spans, the pier, the low bridge, a hero on each route · `-04` a fall: the
splash at the waterline · `-05` the islet · `-06` the spout and the gap · `-07` the Red Gate with
fighters passing behind its jambs · `-08` the court, the hoist's foot, the lantern lit.

---

## 3. Hoist ride — READY

Preah Vihear's scaffold ride with Koh Ker's art. About 7 seconds (`ride: 420`).

```js
hoist: {
  carrier: { name: 'hoist-deck', lit: 'hoist-deck-lit', top: <the deck's plank row>, ropes: [<the two rope tops>],
             dust: true, ropeSway: 1 },
  cue: 'light',
  openAir: true,
  shaft: { height: about 1100, layers: [
    { name: 'ride-canopy', parallax: 0.2, from: 120 },         // kk-canopy-sea: starts above the deck, sinks past it
    { name: 'shaft-low', from: 0, x: 150 },                    // kk-shaft-low, 234 px wide, the pyramid's first wall
    { name: 'shaft-low-b', from: 400, x: 150 },                // its upper half again, joined on a cornice
    { name: 'shaft-tower-left', x: 118, repeat: true },        // kk-tile-lift-frame, the far posts
    { name: 'shaft-tower-right', x: 236, repeat: true },
    { name: 'ride-parakeets', parallax: 1.3, from: 380, x: 60, front: true },
    { name: 'ride-boughs', parallax: 1.2, from: 250, front: true },   // kk-road-canopy pieces at the two edges
    { name: 'shaft-posts-near', x: 16, parallax: 1.15, repeat: true, front: true },
    { name: 'shaft-posts-near', x: 330, parallax: 1.15, repeat: true, front: true },
  ] },
},
```

- The carrier is `kk-lift-deck` (first seed), its deck 96 px wide on screen. The lit copy has its
  lantern lit (hang `tr-lantern` on the left post if the deck has none; the bell stays).
- The wall (`kk-shaft-low`) fills the right 60 % of the screen; the left 40 % is open air: sky,
  then the canopy sinking past. The sky plate cross-fades from `back-moat` to `back-tiers` while
  the boughs cover the screen's edges.
- The ride ends with `hoist-head` (`kk-hoist-head`) coming down into view: use only its timber
  frame, wheels and thatch (cut the 3/4-view grass block and plank ramp off: they are in another
  perspective and emerald). It stands on the Lower Tiers' first terrace at the lift's place.
- The treadwheel at the foot turns from the brace on; its groan is the lift's own sound.

Send: `review/ride1-01` the start · `-02` the boughs closing in, parakeets · `-03` the canopy level
with the deck · `-04` the arrival under the hoist head.

---

## 4. Lower Tiers (3 screens, 1152 px), kit `kk-tier` — READY

Level with the treetops. Hard white-gold midday, short teal shadows, a huge sky.

### 4.1 Ground

```js
ground: [
  [-300, 16], [352, 16],                       // the first terrace, wave 1's run
  [352, 8], [368, 8], [368, 0],                // two walked steps down into the torn tier
  [512, 0],                                    // the tunnel's floor
  [512, 16], [528, 16], [528, 32], [544, 32], [544, 48], [560, 48], [560, 64], // block steps up and out
  [832, 64],                                   // the higher terrace, wave 2's run, 272
  [832, 80], [896, 80],                        // the great stair's landing
  [896, 64], [1152, 64],                       // the crane yard, wave 3's run, and the derrick
],
platforms: [
  { at: 296, width: 48, rise: 48, kind: 'kkScaffold' },         // a scaffold deck, a slinger
  { at: 368, width: 48, rise: 32, kind: 'kkScaffold' },        // over the torn tier: three decks step up
  { at: 416, width: 32, rise: 48, kind: 'kkScaffoldTall' },
  { at: 448, width: 80, rise: 64, kind: 'tile', depth: 16 },   // the terrace's paving left over the tunnel
  { at: 1000, width: 48, rise: 96, kind: 'kkScaffold' },       // the high deck in the crane yard, a slinger
  { at: 664, width: 32, rise: 88, kind: 'kkHang2' },           // a block hung on the tripod's chains, loot
],
blocks: [[448, 528, 48, 40, { solid: true }]],                 // the tunnel's roof stops a rising head
backs: [
  [352, 448, 64, 0, 'back-core'],              // the torn tier: the red laterite core, open to the sky
  [448, 560, 48, 0, 'back-tunnel'],            // under the roof: the dug tunnel's wall
],
```

- Heights: 0 (tunnel), +16, +32/+48 (decks), +64, +80 (landing), +88/+96 (hung block, high deck).
- Two routes through the torn tier. Over: the three scaffold decks (+32, +48, then the paving at
  +64). Under: the two steps down, the tunnel (a supply stack with a Lurker in the dark, the zone's
  best loot), then the four block steps at its end that come up through the hole in the paving
  (528–560, open overhead) onto the higher terrace.
- `kkScaffold2`/`kkScaffold3`: `kk-tile-scaffold`'s bamboo towers, their legs standing on the
  ground under them (two or three square bays; cut the legs to the height each needs, on a
  lashing). Decks are plank tops 6 px thick.
- `kkHang2`: `kk-tile-hanging`'s two blocks on a plank on chains; the chains go up to
  `tripod-crane` standing `behind` at 660 on the terrace; it sways 1 px (P1).
- `back-core`: `kk-tile-moat-fill` (laterite blocks with holes) darkened 15 %, with
  `kk-tile-supports`' red block column and timber shoring as dressing on it. `back-tunnel`:
  `kk-tile-tunnel-back` toward teal shade, clearly blue-brown, not black.
- The kit's `back` (`kk-tile-tier-backwall`) is the pyramid's next wall behind every terrace: a
  `backs` strip from the terrace's walk line up to rise 150 along the whole zone except the torn
  tier, with `kk-tiers-above` as the layer over it (4.2).

### 4.2 Layers

| Order      | Art                                                                                                                                                                                                                                                                                                                                                                                             | Parallax | Where                                                                                                                    |
| ---------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------- | ------------------------------------------------------------------------------------------------------------------------ |
| plate      | `back-tiers`                                                                                                                                                                                                                                                                                                                                                                                    | 0.03     | its horizon near row 130                                                                                                 |
| far        | `canopy-sea` (`kk-canopy-sea`), tiled, hazed 0.25 toward `#dfe8c8`, its crowns' tops on row 138 at the zone's start, sinking 10 px by its end (`sinkY`)                                                                                                                                                                                                                                         | 0.2      | the treetops at eye level, seen only at the screen's left third and through the gaps (the pyramid's wall hides the rest) |
| wall       | `tiers-above`: the three tiers still to climb, 420 px wide, as a wall whose lowest cornice is on row 60 at the first terrace and row 20 behind the higher terrace; it starts at offset 120 (left of it is open sky and canopy: the pyramid's corner) and runs to the zone's end; where the zone is wider than the picture, its body is continued with the kit's `back` and its cornice repeated | 0.9      |                                                                                                                          |
| stair      | `grand-stair`, 100 px wide at its foot, `behind` at offset 814, standing on the landing; it runs up out of the screen's top (the pyramid goes on up)                                                                                                                                                                                                                                            | 1.0      |                                                                                                                          |
| play plane | kit, backs, dress, props, fighters                                                                                                                                                                                                                                                                                                                                                              | 1.0      |                                                                                                                          |
| front      | `tiers-front`: the bough at the top left corner at offset 0 only (the last of the forest), the bush at 300 below row 160, the white-flowered shrub at 700, the bamboo tripod at 960, the broken cornice at 1100                                                                                                                                                                                 | 1.3      | all below row 150 except the bough                                                                                       |

### 4.3 Dressing

```js
dress: [
  // the first terrace
  [-20, 'hoist-head', 'behind'], [120, 'tr-grass'], [140, 'tr-rope'], [170, 'tr-lichen'],
  [196, 'tr-sapling'], [300, 'scaffold-tower', 'behind'], [280, 'tr-chips'], [330, 'tr-prybar'],
  // the torn tier and the tunnel
  [376, 'tr-broom'], [398, 'shoring', 'behind'], [436, 'tr-lantern'], [456, 'tr-lantern', 30],
  [500, 'tr-crate'], [470, 'tr-gourd'], [420, 'tr-hangtuft', 'hang'], [460, 'tr-hangtuft', 'hang'],
  // the higher terrace
  [580, 'tr-fern'], [606, 'tr-mallet'], [660, 'tripod-crane', 'behind'], [700, 'tr-weed'],
  [730, 'fig-blocks', 'behind'], [760, 'tr-nest'], [790, 'tr-chisels'], [812, 'tr-leaves'],
  // the great stair's landing
  [846, 'rd-candles'], [862, 'rd-offering'], [878, 'mt-garland-a'],
  // the crane yard
  [906, 'tr-poles'], [960, 'tarp-shelter', 'behind'], [984, 'ob-drums'], [1020, 'block-stack', 'behind'],
  [1040, 'tr-sawhorse'], [1060, 'derrick', 'behind'], [1136, 'tr-tuft'],
],
```

- Grass and ferns on the lips are the kit's (`top` cells); `tr-hangtuft` and the kit's `hang`
  cells under every platform and overhang.
- `derrick` (`kk-derrick`, about 150 × 110 px, its painted ground strip cut off): its boom's hook
  is over the lift at 1056–1144; the pedestal hangs a hand above the paving.
- Life: a squirrel (`kk-life-critters`) running the wall at 600–760 every 400 ticks, P1; geckos
  as 2 small `dress` on the back wall at [620, 'gecko', 40] and [930, 'gecko', 56], P1; the grass
  on the lips sways 1 px every 90 ticks (the kit's live cells, if it has them), P1.

### 4.4 Light and air

```js
grade: { multiply: ['tiersWash', 0.08], sun: ['whiteGold', 0.14] },
ambient: [
  { kind: 'shimmer', plane: 'back', top: 120, bottom: 150, strength: 0.3 },   // heat over the canopy
  { kind: 'motes', plane: 'back', count: 10, drift: 0.3, top: 40, bottom: 170 },
  { kind: 'birds', plane: 'back', period: 900, y: 30 },
  { kind: 'butterflies', plane: 'back', count: 3, top: 100, bottom: 170, drift: 0.5 },
],
lights: [
  { kind: 'wash', color: 'shade', from: 448, to: 560, topRise: 48, bottomRise: 0, alpha: 0.30 },
  { kind: 'wash', color: 'amber', from: 424, to: 452, topRise: 40, bottomRise: 0, alpha: 0.14 },
  { kind: 'wash', color: 'amber', from: 486, to: 516, topRise: 40, bottomRise: 0, alpha: 0.14 },
  { kind: 'cone', at: 544, topRise: 64, floorRise: 16, topWidth: 30, floorWidth: 44, alpha: [0.3, 0.1], pool: 0.2 },
],
```

Short hard shadows: P1, a 2 px teal shadow strip under every platform's right half on the back
wall (the export can bake it into `kkScaffold` and the kit's `under`).

### 4.5 Covers, hazards, breakables, waves

| Offset   | What                                                                                                                                             |
| -------- | ------------------------------------------------------------------------------------------------------------------------------------------------ |
| 236      | `cover-blocks`, a Lurker (wave 1)                                                                                                                |
| 474      | `cover-stack` in the tunnel, a Lurker (leaps when the hero is within 70 px, or by himself after wave 1)                                          |
| 936      | `cover-stack`, a Lurker (wave 3)                                                                                                                 |
| 1030     | `cover-crate`, nobody                                                                                                                            |
| 150, 290 | `fallingBlocks: [{ at: 150, trigger: 110 }, { at: 290, trigger: 250 }]`: blocks levered off the lip above (`kk-fx-blocks`, the shadow warns), P1 |
| 700      | `timberProps: [{ at: 700 }]` skinned as the tripod hoist's block, P1                                                                             |

```js
breakables: [[130, 'crate'], [316, 'jar', 'top'], [392, 'sack'], [490, 'jar'], [620, 'crate'],
             [780, 'jar'], [920, 'sack'], [1016, 'crate', 'top'], [1044, 'jar']],
waves: [
  { kinds: ['knife', 'sling', 'roller'], at: 220 },            + hideIn(['assassin'], cover at 236)
  hideIn(['assassin'], cover at 474), at: 430                  // the tunnel's own
  { kinds: ['scrapper', 'shield', 'knife', 'macaque'], at: 700 },
  { kinds: ['shield', 'sling', 'juggernaut'], at: 990 },       + hideIn(['assassin'], cover at 936)
],
exit: { kind: 'lift', at: 1056, width: 88, ride: 420, ease: [40, 60], arriveAt: 8, art: 'pedestal' },
```

### 4.6 What I will look at

`review/z3-tiers-01` arrival under the hoist head, the canopy at eye level · `-02` wave 1's
terrace with the scaffold · `-03` the torn tier: decks over, tunnel under, a hero on each · `-04`
inside the tunnel, the tuft in the lamplight · `-05` the higher terrace · `-06` the great stair
and its offering · `-07` the crane yard and the derrick with the pedestal on its hook.

---

## 5. Pedestal ride — READY

```js
pedestal: {
  carrier: { name: 'pedestal', lit: 'pedestal', top: <its flat top's row>, ropes: [<the hook>],
             sway: { amount: 2, period: 110 }, ropeSway: 2 },
  cue: 'light',
  openAir: true,
  shaft: { height: about 1200, layers: [
    { name: 'ride-canopy', parallax: 0.15, from: -40 },        // sinks from eye level out of the bottom
    { name: 'shaft-tier-wall', from: 0, x: 130 },              // kk-tile-tier-backwall + cornices, honey
    { name: 'shaft-high', from: 420, x: 130 },                 // kk-shaft-high, bleached
    { name: 'shaft-high', from: 800, x: 130 },
    { name: 'ride-leaves', parallax: 1.3, from: 500, front: true },   // leaves crossing right to left
    { name: 'ride-swifts', parallax: 1.2, from: 700, x: 60, front: true },
  ] },
},
```

- The carrier is `kk-lift-pedestal-b`, 88 px wide on screen; a single rope from its hook up out of
  the screen. No tower: it hangs in the open and sways.
- The sky cross-fades from `back-tiers` to `back-storm` between 45 % and 70 % of the ride. In the
  last third: the far lightning flicker (6.4) begins and the leaves start crossing.
- It ends with `derrick`'s boom above (the Upper Tiers' first terrace).
- `pedestalTop` (P1, the last ride): the same with `ride: 220`, `shaft-high` only, `ride-rain`
  (the first fat drops, `kk-fx-rain`, sparse) from 50 %, one bolt on the mast above at 80 %.

Send: `review/ride2-01` the start · `-02` the stone turning from honey to bleached, canopy
sinking · `-03` the storm sky in, leaves crossing · `-04` the arrival.

---

## 6. Upper Tiers (3 screens, 1152 px), kit `kk-top` — READY

Above the trees. Hard sun from the left against a slate-blue storm wall on the right; everything
loose leans left.

### 6.1 Ground

```js
ground: [
  [-300, 32], [304, 32],                       // terrace A, wave 1's run
  [400, 32], [432, 32],                        // the one pier left standing
  [448, 32], [736, 32],                        // terrace B, wave 2's run, 288
  [736, 40], [752, 40], [752, 48], [768, 48], [768, 56], [784, 56], [784, 64],
  [800, 64], [800, 72], [816, 72], [816, 80],  // the last stair, six walked steps
  [1152, 80],                                  // the sixth tier, wave 3's run, and the derrick
],
moats: [[304, 400, 'air'], [432, 448, 'air']],
platforms: [
  { at: 304, width: 96, rise: overAir(32), kind: 'kkBambooHigh' }, // the bamboo bridge to the pier
  { at: 320, width: 32, rise: overAir(0), kind: 'tile', depth: 24 },   // two broken ledges of the tier below
  { at: 368, width: 32, rise: overAir(16), kind: 'tile', depth: 24 },
  { at: 336, width: 16, rise: overAir(56), kind: 'kkHang1' },  // a block on a rope
  { at: 368, width: 32, rise: overAir(72), kind: 'kkHang2' },  // two blocks on chains, loot
  { at: 560, width: 48, rise: 64, kind: 'kkScaffold' },        // a scaffold deck on terrace B, a slinger
],
```

- Heights: 0 and +16 (the ledges below), +32, +56/+64/+72 (hung blocks, deck), +80.
- Routes over the fallen corner: the bridge; above it the two hung blocks (loot on the higher);
  below it the two ledges, a way round for a hero knocked off the bridge (ledge, ledge, pier). A
  fall past them is the game's fall into air: health, and back on terrace A.
- The pier 400–432 is a column of the kit from the walk line down out of the screen, its left face
  lit. The corner's broken edges (at 304 and 448) are the kit's caps with `under` teeth; rubble.
- Behind the gap: nothing but the sky plate and the canopy far below, so the first look straight
  down is real. No back wall between 296 and 456.
- The chains of the hung blocks go up out of the screen (to a crane not seen), swaying 1 px.

### 6.2 Layers

| Order      | Art                                                                                                                                                                                                                                                                        | Parallax | Where                                                                                                                            |
| ---------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------- | -------------------------------------------------------------------------------------------------------------------------------- |
| plate      | `back-storm` (`kk-sky-storm-b`)                                                                                                                                                                                                                                            | 0.03     | the storm wall's edge about the screen's middle at the zone's start, so by the zone's end the sky is nearly all storm (`shiftX`) |
| far        | `canopy-sea`, hazed 0.45 toward `#c9d6c0`, scaled 0.6, its crowns' tops on row 176                                                                                                                                                                                         | 0.1      | tiny, far below: seen through the fallen corner and at the screen's foot left of the wall                                        |
| wall       | the kit's `back` (bleached) from the walk line up to rise 130 behind terraces A and B, with one cornice from `kk-tiers-above` on its top; behind the sixth tier only up to rise 112 (one low tier left above: the summit's edge), its cornice on row 56; open sky above it | 0.9–1.0  | never behind the gap                                                                                                             |
| play plane | kit, dress, props, fighters                                                                                                                                                                                                                                                | 1.0      |                                                                                                                                  |
| front      | `top-front`: the cornice piece at 40, the bent dry grass at 280, the rope bollard at 520, the tilted block at 900, the rope-wrapped pole at 1090                                                                                                                           | 1.3      | below row 150; dark with a pale gold rim on the left                                                                             |

### 6.3 Dressing

```js
dress: [
  // terrace A
  [-10, 'derrick', 'behind'], [110, 'tp-tuft'], [136, 'tp-slab'], [160, 'tarped-pedestal', 'behind'],
  [250, 'tp-chain'], [272, 'ob-barrow'], [292, 'tp-grass'],
  // the fallen corner
  [326, 'tp-twigs', 'top'], [376, 'tp-nest', 'top'], [408, 'tp-cairn'], [454, 'tp-chunk'],
  // terrace B and the mast
  [470, 'tp-lichen'], [496, 'tp-lantern-lit'], [620, 'mast', 'behind'], [640, 'tp-bowl'],
  [668, 'tool-rack', 'behind'], [700, 'tp-feather-a'], [716, 'tp-grass'],
  // the last stair
  [760, 'tp-tuft'], [808, 'tp-lump'],
  // the sixth tier
  [846, 'tp-candles'], [870, 'tp-crates'], [960, 'tp-bell'], [990, 'tp-stub'],
  [1000, 'wicker-crate', 'behind'], [1030, 'tp-jar'], [1060, 'derrick', 'behind'], [1140, 'tp-tuft'],
],
```

- Every tuft, tarp corner and rope end leans LEFT. `tp-grass` and `tp-tuft` as painted lean
  right-to-left already; check, mirror if not.
- `mast` (`kk-top-near`'s iron-tipped pole with its bell, 110 px tall): its tip near row 30.
- `lattice-crane` (`kk-top-near`, 130 px tall) `behind` at 880, P1: its jib over the sixth tier.
- Life: three vultures on the wall's cornice over the sixth tier that take off when wave 3 opens
  (the game's vultures ambient), P1; swifts (`birds` with a short period).

### 6.4 Light, storm and air

```js
grade: { multiply: ['stormWash', 0.22], sun: ['paleGold', 0.16] },
ambient: [
  // the wind: leaves and streaks from the right to the left
  ...wind({ leaves: 14, petals: 0, streaks: 10, speed: -1.6 }),
  // the storm wall flickers: sheet lightning inside the cloud, right two thirds of the sky
  { kind: 'lightning', plane: 'back', period: 380, jitter: 200, region: [140, 0, 384, 110], alpha: 0.35 },
  { kind: 'birds', plane: 'back', period: 500, y: 40 },
  { kind: 'motes', plane: 'front', count: 8, drift: 2.0, top: 60, bottom: 180 },    // grit on the wind
],
```

- If `wind()` only blows to the right, give it a sign (general). If the `lightning` ambient has
  other fields, map them: what I want is a soft flash inside the cloud bank every 3–9 seconds
  (`kk-fx-lightning-b`'s cloud flash, additive, 6 ticks, then 3 ticks dark, then 4 ticks again),
  no bolt, and a 1-tick 4 % white wash over the whole screen with it.
- The mast's bolt (P0 show): every 600 ticks while a hero is on terrace B, the mast's tip glows
  for 90 ticks (`kk-fx-boss-light`'s orb, additive, growing), then `kk-fx-lightning` bolt 1 from
  the top of the screen to the tip for 5 ticks, a 2-tick 30 % white wash, the screen shakes 6
  ticks, sparks at the tip. P1: it hurts within 24 px of the mast's foot.
- A pale gold rim: the kit's lit top course and left caps already carry it; fighters get it from
  the grade's sun on the left.

### 6.5 Covers, breakables, waves

| Offset | What                                 |
| ------ | ------------------------------------ |
| 216    | `cover-crate`, a Lurker (wave 1)     |
| 520    | `cover-blocks`, a Lurker (wave 2)    |
| 900    | `cover-windbreak`, a Lurker (wave 3) |
| 1016   | `cover-windbreak` mirrored, nobody   |

```js
breakables: [[150, 'crate'], [284, 'jar'], [480, 'sack'], [690, 'crate'], [576, 'jar', 'top'],
             [880, 'crate'], [946, 'sack'], [1034, 'crate']],
waves: [
  { kinds: ['knife', 'scrapper', 'vulture'], at: 190 },        + hideIn(['assassin'], cover at 216)
  { kinds: ['shield', 'sling', 'knife', 'vulture'], at: 590 }, + hideIn(['assassin'], cover at 520)
  { kinds: ['juggernaut', 'shield', 'roller', 'sling'], at: 950 }, + hideIn(['assassin'], cover at 900)
],
exit: { kind: 'lift', at: 1056, width: 88, ride: 220, ease: [30, 40], arriveAt: 8, art: 'pedestalTop' },
```

### 6.6 What I will look at

`review/z4-upper-01` arrival, the storm wall, the forest far below · `-02` terrace A, the tuft on
the crated pedestal leaning in the wind · `-03` the fallen corner: bridge, hung blocks, ledges,
pier, open air under · `-04` the mast: glow, then the bolt (two shots) · `-05` the last stair into
the storm · `-06` the sixth tier with the wind-break · `-07` the derrick, first drops.

---

## 7. The Summit (boss), kit `kk-top` — READY

Under the crane. The last fierce sun under the thunderstorm, then rain.

### 7.1 Ground

```js
boss: 'thmor', label: 'The Summit', scene: 'summit', tiles: 'kk-top',
ground: [
  [-300, 16], [120, 16],
  [120, 32], [168, 32],                        // the raiders' planked hatch: a step, 48 wide
  [168, 16], [560, 16],                        // the arena, 392 of level paving, to the door
],
platforms: [
  { at: 272, width: 32, rise: 72, kind: 'kkHangBlock' },       // the carved block on the crane's chains
],
```

- The arena is one and a half screens: the door stands past its right end.
- `sm-hatch` is the ground's own step at 120–168 (the prop drawn over the kit, 48 × 22 px, its
  lowest 6 rows sunk under the arena's walk line so its plank top is the step's top at rise 32):
  stand on it and the boss's ground wave passes under, if `colossus`'s wave is a ground hit-box
  (tell me how his moves read here; nothing new is built for him in P0).
- `kkHangBlock`: `sm-block` (the lotus-band block) 32 × 24 px on two chains from the crane's
  pulley; fighters can stand on it; it sways 1 px. Its chains are `kk-tile-hanging`'s.
- The left 100 px is the lift's place: `derrick` `behind` at −10 with the tier's left cap and open
  air beyond it (a `moats` air span from −300 to −8 if the ride's arrival allows, else leave the
  ground and hide the edge with the derrick).

### 7.2 Layers

| Order      | Art                                                                                                                           | Parallax | Where                                                                                                                               |
| ---------- | ----------------------------------------------------------------------------------------------------------------------------- | -------- | ----------------------------------------------------------------------------------------------------------------------------------- |
| plate      | `back-storm`, shifted so the storm fills the sky but for a hot pale band low on the left                                      | 0.03     |                                                                                                                                     |
| far        | `canopy-sea`, scaled 0.5, hazed 0.5, its tops on row 196                                                                      | 0.08     | a thin pale strip at the very bottom: there is nothing higher than here                                                             |
| crane      | `summit-crane` (`-b`), 274 × 154 px, standing on the paving, centred at offset 300, `behind`; its mast's iron tip near row 14 | 1.0      | its two near braces (the outer leg of each A-frame) cut out, darkened 0.3, drawn in front at 1.0 (fighters pass through the frames) |
| play plane | kit, dress, the door, fighters                                                                                                | 1.0      |                                                                                                                                     |
| front      | `top-front` pieces at the two ends only (below row 150): the bent grass at 20, the tilted block at 520                        | 1.15     |                                                                                                                                     |

No back wall: the fighters stand against the pale band of the sky and the far canopy haze. If they
do not read, the pale band is raised, not a wall added.

### 7.3 Dressing

```js
dress: [
  [40, 'tp-tuft'], [96, 'sm-lantern'], [120, 'sm-hatch'], [186, 'sm-rubble'], [214, 'tp-chain'],
  [250, 'tp-slab'], [336, 'sm-rack', 'behind'], [372, 'tp-lichen'], [404, 'sm-crate'],
  [440, 'sm-bell', 'behind'], [470, 'tp-grass'], [500, 'tp-feather-b'], [520, 'sm-lantern'],
],
```

`sm-pedestal` (the great empty pedestal, 44 × 30 px) stands `behind` at 220, under the crane: what
the raiders came for is already gone from it. Nobody stands on it (it is dressing, not ground).

### 7.4 Light, storm and the two phases

```js
grade: { multiply: ['summitWash', 0.28], sun: ['paleGold', 0.18],
         phaseTwo: { multiply: ['rainWash', 0.40], sun: ['paleGold', 0.06] } },
ambient: [
  ...wind({ leaves: 10, petals: 0, streaks: 16, speed: -2.2 }),
  { kind: 'lightning', plane: 'back', period: 260, jitter: 160, region: [0, 0, 384, 120], alpha: 0.4 },
  { kind: 'mist', plane: 'back', y: 170, height: 20, drift: -0.8, strength: 0.3 },   // cloud scud at the edge
],
```

- **Phase two** (the boss at half health; the engine's turn): rain. `rain` back (count 60, speed
  2.6, length 6, slanting left) and front (count 30, speed 4.2, length 9), drop splashes on the
  paving (`kk-fx-rain`'s splash and ring frames at random spots on the walk line, 6 a second), the
  paving's top course gets a wet sheen (a 2 px pale line at 35 % along the walk line), and the
  mast's bolt (6.4) every 300 ticks on the crane's mast, its light running down the chain to the
  hung block (`kk-fx-boss-light`'s crawl frame along the chain for 8 ticks).
- **When he is down**: the rain thins to nothing over 120 ticks, the grade fades from `rainWash`
  to none, and a fan of sun comes through from the upper left (`kk-fx-light`'s fan, additive,
  alpha 0 → 0.5 over 90 ticks), P1.
- The boss reads against the pale band: check `colossus` at his size there before anything else.

### 7.5 The door

`kk-door-end` at the right end, flat on the paving (0.6). Two `sm-lantern` either side of its
steps' foot (the 520 one and one at 548). Nothing else at its foot.

### 7.6 What I will look at

`review/z5-summit-01` arrival: the crane whole, the storm, the pale band · `-02` the boss and a
hero, phase one · `-03` phase two: rain, wet paving, darker grade · `-04` the bolt on the mast,
the light on the chain · `-05` he is down, the sun fan · `-06` the door, flat on the paving.

---

## 8. Order of work and checkpoints

1. `hideIn` with its tests (engine, shared). Tell the BK coder when it is in.
2. The export: the four kits first (send `review/kit-*.png`), then the two doors, then the Jungle
   Road's art. Then build the Jungle Road and send its checkpoint. One zone at a time after that,
   in the mission's order; rides with the zone before them.
3. After each zone's sign-off: its recorded run and tests, `npm run check`.
4. Mission card and summary (`kk-card`, `kk-card-boss`), version 1.24.0, last.

## Changes

- 0.8: the small things of the eight `kk-dress-*` sheets are exported 1.35× the heights in the
  table (true to the hero's size they read as specks). `out/dress/` holds every piece of 0.7 and
  0.8 at game size, cut by the designer (`scripts/kk_dress.py`, `kk_key.py`, `kk_ramps.py`).
- 0.7: the tell is `tell-tuft-0/1/2` (rest, twitch, shake; 13 × 13), `tell-glint`, `tell-flush`.
- 7.1: `sm-hatch` is 48 × 22, sunk 6 rows.
- Set pieces cut by the designer into `out/dress/` (`scripts/kk_setpieces.py`): `red-gate` (113 × 112)
  and `red-gate-jambs` (same canvas, the part drawn in front of the fighters), `summit-crane`
  (261 × 154) and `summit-crane-guys` (same canvas, in front: its two guy ropes and stone weights,
  in place of 7.2's "near braces"), `derrick` (187 × 110), `hoist-foot` (116 × 44), `treadwheel`
  (64 × 64), `hoist-head` (132 × 68), `grand-stair` (86 × 166: the stair between its balustrades
  only, the painting cut its flanks), `oxen-0/1`, `spout-0..3`.
- Decks cut by the designer into `out/decks/` (`scripts/kk_decks.py`; each one's size and walk row in
  `out/decks/walk.json`): `kkTrunk` (124 × 52, walk row 8: 6 px of it lies over each bank's edge, so the
  platform is 112 wide and the picture starts 6 px left of it), `kkLintel` (64 × 32), `kkScaffold`
  (48 × 32, the one scaffold kind wherever a deck is 32 over its ground), `kkScaffoldTall` (32 × 48,
  the deck at 416 on the Lower Tiers), `kkHang1` (16 wide), `kkHang2` (32 wide), `kkHangBlock` (32 wide,
  the Summit's), each with 120 rows of rope or chain above its walk row, `kkBambooLow` (80) and
  `kkBambooHigh` (96). `kkScaffold2`/`kkScaffold3`/`kkBamboo` in the zone tables are these.
- Tall walls (after the first in-game look): the designer built wall pieces from each kit's own cells
  (`scripts/kk_under.py`, in `out/dress/`): `moat-`/`tier-`/`top-buttress-<tall>`, `-string`, `moat-drain`,
  `tier-drain`, `tier-niche`, `top-niche`, `moat-moss-a/b`, `wall-crack-a/b`, set as dressing under the walk
  line. The Moat's water band runs in front of all masonry that stands in the moat (offsets 128-1104).
- 4.2 and 6.2, walls re-set so the sky shows (the first look was stone on stone): Lower Tiers: kit `back`
  only behind the first terrace (rows 120-168), then `tiers-wall` (one tier, parallax 0.85, rows 76-120) and
  `tiers-far` (one tier, parallax 0.7, rows 44-76, hazed blue-green), sky above row 44; the old `tiers-above`
  layer is gone. The kit's body is mid honey, the back wall pale, the far tiers paler. The torn tier's back is
  the Moat's red laterite. Upper Tiers: kit `back` is a 32 px riser only, one hazed far tier above it behind
  terraces A and B, the storm plate above; the kit's body falls to slate from its second course down.
- 7: the boss zone is one screen wide (the engine's rule): the crane is centred at offset 186, the hung
  block at 170-202; the door stands at the right edge. The arrived pedestal is drawn behind the fighters.
- The user's answers (from the main session): no ladders and no climb move; the boss's name
  "Me Thmor" is approved.

## Designer sign-off (2026-12-09)

Looked at in the game (the coder's shots in `review/` and the designer's own tour). Marks out of 10:
environment, composition, VFX, lighting, colour grading, tile map and terrain.

| Zone            | Env | Comp | VFX | Light | Grade | Terrain |
| --------------- | --- | ---- | --- | ----- | ----- | ------- |
| Jungle Road     | 8.5 | 8.5  | 8   | 8.5   | 8.5   | 8       |
| The Moat        | 9   | 9    | 8   | 8.5   | 8.5   | 8.5     |
| Lower Tiers     | 8   | 8    | 8   | 8     | 8     | 8       |
| Upper Tiers     | 8.5 | 8.5  | 8.5 | 8.5   | 8.5   | 8       |
| The Summit      | 8.5 | 8.5  | 8.5 | 8.5   | 8.5   | 8       |
| the three rides | 8   | 8    | 8   | 8     | 8     | 8       |

Left out on purpose: the hung block's sway (it is a deck the heroes stand on), the strip under an
arriving terrace on a ride (the engine's ride band), fights on the rides, a wind that pushes, a
lightning mast that hurts (it is a show).

## Round 2 (after the fresh reviewer's round 1, `quality/round-1.md`)

The designer's sign-off above did not hold: the reviewer scored terrain under 8 in every zone. What
changes, in short (the full numbers went to the coder by message and are in the mission's specs):

- New height inside a fight's run is always walked (8 px risers), so raiders cross it.
- Jungle Road: a root hump on screen 1 (112-176, rise 24), the giant tree at 372, a shaded earth back
  and hanging roots in the gully, a nose piece on every riser, insets in the big fills.
- The Moat: two broken parapets (192-224 and 416-448, rise 48), a sunken span (304-336, rise 16), the
  islet in two levels (716-790 at rise 48), an earth bank that ends in the masonry's stepped cap.
- Lower Tiers: a half tier on screen 1 (160-224, rise 32), a looters' pit with a lantern-lit niche in
  the higher terrace (640-704), a route of three scaffold decks over the crane yard, the tunnel
  rebuilt from one roof slab and one stair, treetops as the front layer, the back wall in three
  lengths with canopy between, pried-out sockets showing the red core.
- Upper Tiers: a slumped stretch (120-200, rise 16), a broken parapet (620-700, rise 48), a second
  small gap crossed on a hung block (848-896), the last stair as one stair piece.
- The Summit: the left end open to the air, torn paving (200-248), a plinth before the sanctuary
  (from 280), a second hung block.
- The offering and candles are off the stair landing's walk line (the main session's decision).
- Art cut for it (`scripts/kk_stairs.py`, `kk_wall_insets.py`, `kk_treetops.py`, `kk_breakables.py`,
  `kk_ride_art.py`): `tier-stair`, `top-stair`, `kkRoofSlab`,
  `*-nose-l/r`, `tier-socket-a/b`, `top-socket`, `tier-crowbar`, lichen streaks, fig roots,
  `rd-inset-*`, `moat-stepcap`, `gecko` (all in `out/dress` or `out/decks`); `out/sheets/`:
  `tiers-treetops.png`, `koh-ker-breakables.png` (the game's 8 frames: jar, straw crate, tied pot,
  dust sack, each whole then broken), `ride-canopy.png` (leaf ramp, trunks into haze),
  `shaft-lip-tier/top.png`, `shaft-corner-tier/top.png`.
- Later in round 2 (`scripts/kk_tell_flash_join.py`, `kk_fronts_edges.py`, `kk_life_frames.py`,
  `kk_canopy_fold.py`): the tell
  tufts re-cut (18 x 18, cape colours, outlined), `fx-cloud-flash.png`, `road-join.png` (the two giants
  that hide the Road -> Moat scene change), `upper-front.png` / `summit-front.png` (dry grass only),
  `top-edge`, `moat-bank`, ripple and foam rings, parakeet and dragonfly frames, wind frames for the
  grass tufts, a gold rim on every cover and buttress, `ride-canopy.png` (forest to its last row),
  `ride-underside-kk-tier/top.png`, and the three far canopy plates folded to the forest's greens.
- The Lower Tiers' bands tinted apart and the near wall layer's two gaps: `scripts/kk_retouch.py`,
  run after `export_game.py`.

## Round 3 art (after `quality/round-2.md`)

`scripts/kk_ride_pieces.py`, `kk_light_pieces.py` and `kk_wall_pieces.py` (sheets `review/ride-pieces.png`,
`review/light-pieces.png`, `review/wall-pieces.png`, `review/ride-moat-base.png`):

- rides: `out/sheets/ride-moat-base.png` (384 x 300, the court's masonry to scroll under it), `shaft-tower-foot`,
  `shaft-ledge`, `shaft-rope-0/1/2`, `swift-0/1/2`;
- Lower Tiers: `incense-0/1/2` (+ `incense-none`), `shade-16/32/48/64/96`, `contact-16/24/32/48`, `pool-amber`,
  `halo-amber`, `dust-0..3` (+ `dust-none`), `tier-dentils`;
- Upper Tiers and Summit: `out/sheets/kit-kk-top-fill-variants.png` (four 16 px cells: split block, cracked
  block, and both one step into shade), `top-dentils`, `top-drain`, `top-niche-nest`, deck `kkWinchDrum` (36 x 16);
- Jungle Road: `dapple-a/b/c`, `gully-back` (64 x 34).
- Also for round 3: `shaft-post-cap` (`scripts/kk_post_cap.py`), `out/sheets/back-storm.png` with its pale foot
  as a slope and no line (`scripts/kk_storm_foot.py`), `gully-back` widened to 72 and `gully-back-end` for over
  the first step, stronger `pool-amber` / `halo-amber` / `shade-*` / `contact-*`, the cracked fill cell as a jagged
  hairline (one slot in eight), stairs re-cut with no see-through pixels. In the game: the far tier tinted toward the sky
  (`scripts/kk_far_tier_tint.py`) and the shadows made stronger (`scripts/kk_shadow_strength.py`). Checkpoints:
  `review/r3/`.
