# Sambor Prei Kuk: build spec (the lead's decisions)

Read with: `../plan.md` (story, respect rules, enemies, boss) and the `engine-*.md`, `art-*.md`,
`tests-and-tools.md` notes beside this file. Where this file and the plan differ, this file wins.

## 1. The bar

Target picture: `concepts/stages/tile-reference/5-user-terrain.webp`.
Open it before you draw or place anything. What we take from it:

- stacked terraces at many heights, two or three walk lines on a screen, caves and arches under them;
- thick ground whose underside is ragged and hangs in broken points, roots and creepers;
- every stone a lit solid mass: pale upper left, cool blue-teal shade lower right; warm light, cool shade;
- a lit pocket in every dark place (torch, candle, lamp, water glow), and no empty wall or empty sky;
- small things on every surface; something moving on every screen.

The user rejects: flat ground, visible tile grid or repeats, square patches of shade, pieces drawn from
above or in three-quarter view (doors excepted), pictures cut off, flat black holes, things hanging from
empty air, blurry or mixed pixel sizes. Our mood is our own: dry forest, orange brick, gold dust, white
noon. Leaves are olive, sage and dry gold, never emerald. Shade is blue-teal, never black. No ladders.
No faces or figures in carving, nothing holy breaks, no letters. Lions end whole.

## 2. Names (fixed)

- Theme and backdrop id `samborPreiKuk`; art folder `assets/backdrops/sambor-prei-kuk/`; mission constant
  `SAMBOR_PREI_KUK`; spec files `src/data/missions/specs/22-sambor-prei-kuk*.js`.
- Tile kits: `sp-forest`, `sp-moat`, `sp-ravine`, `sp-fig`, `sp-dig`, `sp-terrace`.
- Zones, in order (index on this branch, so `col(n)` offset): 0 `forest` (4), 1 `raft` (8), 2 `moat` (12),
  3 `ravine` (0), 4 `fig` (4), 5 `dig` (8), 6 `gallery` (12), 7 `terrace` (0).
- One spec file per zone, `22-sambor-prei-kuk-<zone>.js` (ground, platforms, blocks, backs, covers, waves,
  hazards) and `22-sambor-prei-kuk-<zone>-dress.js`; tells and covers in `22-sambor-prei-kuk-tells.js`;
  `22-sambor-prei-kuk-kit.js` for `colsFrom(offset)` and shared helpers.
- One scenery file per zone, `src/data/backdrops/sambor-prei-kuk-<zone>.js`, exporting `<ZONE>_SCENE`
  (plate, layers, fronts, ambient, grade, tints). `sambor-prei-kuk.js` puts them together;
  `sambor-prei-kuk-dress.js` (+ `-dress-pieces.js`) lists pieces, `-decks.js` decks, `-rides.js` rides,
  `-topples.js` topple pictures, `-fx.js` the fx names.
- Raiders `hodman`, `shorer`, `hauler`; bosses `singha` (Roarer) and `singhaMoss` (Watcher); display name
  "Singha". End door `samborPreiKukDoor`. Entry: `phnomDaDoorOut`. Asset scripts: `concepts/stages/sambor-prei-kuk/scripts/sp_*.py`.

## 3. Engine work and who owns it

| Piece       | What                                                                                                                                                                                                                                                      |
| ----------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| strip kits  | **Phnom Da's drawer** (`strip: true, fringe: true` on an autotile kit, zone field `hollows: [[from, to, bottomRise]]`). No `painted: true` drawer: any `painted-*` file in `src/render/tiles/` is dropped. See section 3b                                 |
| topple      | `topples` as designed in `engine-hazards.md` section 4 (push the deck, `afloat`, `roof`, baked frames, dust along its length, `sinceFlush`)                                                                                                               |
| the pair    | `engine-enemies.md` section 5                                                                                                                                                                                                                             |
| canoes      | **Phnom Da's** `raiderBoat: '<kind>'` on a lake zone, two raiders on one boat, egrets only near a lake; we only add our boat kinds                                                                                                                        |
| `carriesOn` | the hoist that stops at the Gallery and goes on                                                                                                                                                                                                           |
| small ones  | `fallingPlanks: [[at, raise, width]]`; `rootStrikes` with `wave` and `turned`; block `wall: true` only if a zone needs it; front layers that `hang` and sway; an additive `blend` on layers; painted birds flying (`seaTrails` with `frames` and `blend`) |

Every one is opt-in: recorded runs of older missions must not move. Each has a unit test.

### 3b. Parts that come from Phnom Da

The strip drawer, `hollows`, `raiderBoat`, the ferry and its posts, roof decks, ambient `loops` and `swimmers` are Phnom
Da's (mission 21), and this mission stands on them. Where both had built the same thing, theirs is kept and ours is an
option on it.

## 4. Two truths that shape the map

1. **No bridge is a wall.** Every gap has a low way through that a player, a raider and the test
   bot can walk: harder, darker, with loot. The toppled thing is the high way: quicker, it crushes the
   wave, and it is the picture everybody remembers. So nobody is ever stuck.
2. **Levels.** Rises are multiples of 8, ground -16..+80, decks to +112, jumps of 48 or less, 40 or more
   clear over a low path, `roof: true` on every upper deck so raiders leap up. A zone's last wave stands
   on 112 w of level ground. The first 300 w of the mission (offsets -300..0 of zone 0) are level at 0.

## 5. The zones

Columns are 16 w. "Deck" = `tile` platform with ragged blocks under it. Builders may move things to make a
better picture, but keep the idea, the focal point, and at least two walk levels on every screen (the
terrace excepted). Neighbouring screens never share the same outline.

**Colour script:** forest rust-red and gold with long teal shadow -> raft and moat dark red stone, cream
lotus, teal water, open blue sky -> ravine bright orange rock, white-hot sky -> fig ruin green-gold light,
brick under pale roots -> dig umber dark with lamp amber and one blue-white day shaft -> gallery brick in
torchlight with the day coming down -> terrace pale stone, white noon, amber eyes.

### 5.1 Dry Forest (3 screens, 72 columns)

| Cols  | Ground and decks                                                                                                     | Picture                                                                                                                                                           |
| ----- | -------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 0-4   | 0                                                                                                                    | entry door; long shadows; dove; first dust shaft                                                                                                                  |
| 4-11  | steps 8, 16 (knoll), root shelf deck +64 at 7-10                                                                     | **focal: spirit house with candles on the knoll**, shaft of sun on it                                                                                             |
| 12-21 | hollow at -16 (dry creek bed); over it deck +48, 24 thick, ragged, roots hanging; little deck +96 at 15-18 with loot | ox-cart cover on the upper path, oxen behind; under it a cool cave of roots with a lamp; wave 1                                                                   |
| 22-27 | bank 0, 16, 32                                                                                                       | dead tree at the lip, leaning; termite mounds                                                                                                                     |
| 27-36 | gully -16 (144 w), steps out on the right 0, 16, 32                                                                  | **focal: the tree; topple `tree` length 144 at +32**; candle in the bank's side; raider waits below                                                               |
| 37-50 | tunnel ground 0; deck +48 thick over it on earth pillars; lookout +96 at 41-44; shelf +80 at 46-48                   | mound cover and wave 2 above, raiders' lamps and brick loads in the tunnel below; bee comb                                                                        |
| 50-72 | 16, 8, 0; level 0 from 53; watch platform +48 at 60-64                                                               | raiders' landing camp, tarped brick stack cover, torch, barricade, wave 3; **the moat glints between the last trunks and the eight-sided tower stands across it** |

### 5.2 The Old Moat (raft, 2.875 screens)

As `engine-rides.md` 3.3 and 8: two rafts on one rope (`spBrickRaft`, `spRaft`), canoes, no logs, no
engines. Rope layer, passing pier stumps, half-sunk pinnacle, snag with nest, lotus islands; the
eight-sided tower grows in the mid layer. Banks at 0.

### 5.3 Moat and Causeway (3 screens)

| Cols  | Ground and decks                                                                                                          | Picture                                                                                                                                                 |
| ----- | ------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 0-4   | 0 jetty, steps 8, 16                                                                                                      | bell, torch, lotus left and right                                                                                                                       |
| 4-11  | 24                                                                                                                        | fallen door frame cover; kerb; egret                                                                                                                    |
| 11-19 | ground -16 under `shallows` (wade); deck +24 on laterite arches                                                           | **arches over blue water, as in the target**; wave 1 above and in the water                                                                             |
| 19-25 | -16 water; stumps +24 and +40; loot on the second                                                                         | broken span                                                                                                                                             |
| 25-36 | steps 0, 16; then ground 0 culvert under a deck +48 (gate platform) with arched blocks; the raiders' stage on bamboos +96 | **focal: the flying palace wall**; Brick Hod on the stage over it (nobody stands on the wall, it is holy); canoe cover; lamp-blue culvert below; wave 2 |
| 36-45 | pool, low stumps at 0 and +8                                                                                              | shell on the platform's edge; topple `shell` 144 at +48; splash                                                                                         |
| 45-62 | +48, 32, 16; level 16 from 49 to 61; ledges +64 at 51-54, +104 at 54-57                                                   | **focal: eight-sided tower**, candles on its steps, brick stacks cover, wave 3                                                                          |
| 62-72 | palisade; marsh 0 with shallows; boardwalk treads 8 to 48                                                                 | north gate behind; reeds; the light turns hot                                                                                                           |

### 5.4 The Ravine (3 screens)

| Cols  | Ground and decks                                                                                           | Picture                                                                     |
| ----- | ---------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------- |
| 0-9   | 48                                                                                                         | rim, brick yard, sorting stack cover; hornbill                              |
| 9-18  | bed -16, cavern under an overhang deck +48 (ragged, 24 thick at the root, 8 at the lip); ledge +16 at 9-10 | **focal: the leaning tower on the lip**; cavern pool with a candle under it |
| 18-26 | bed -16, boulders cover, two shores                                                                        | topple `tower` 128 at +48; wave 2 under it                                  |
| 26-30 | rock stack: a pillar of blocks, deck +48                                                                   | the bridge's far end                                                        |
| 30-37 | bed -16, pool; rope bridge +48 with a loose section; steps 0, 16, 32 at 34-37                              | cave with loot under the east rim                                           |
| 37-50 | 48; rock shelves +96 at 40-43, +80 at 46-48                                                                | sledge cover, wave 3; heat shimmer; two amber dots far off                  |
| 50-58 | hollow 0 under an overhang deck +48, natural arch                                                          | wind-cut arch, view through it                                              |
| 58-72 | 32, 16, 0; scaffold ramp up to +64                                                                         | **fig tower fills the sky**; bamboo scaffold; green light begins            |

### 5.5 Fig Ruin (3 screens)

| Cols  | Ground and decks                                                                                                                | Picture                                                                        |
| ----- | ------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------ |
| 0-6   | 64                                                                                                                              | paving heaved by roots, lamp                                                   |
| 6-18  | brick undercroft at 0, arches, niches with candles; deck +64 thick over it with a broken gap at 11-12; root bough +104 at 13-16 | palace wall behind; wave 1; root strikes                                       |
| 18-24 | rubble pit 0; great root bridge deck +64                                                                                        | loot; daylight shaft into the pit                                              |
| 24-34 | 48; root ledges +88, +104 beside the tower                                                                                      | **focal: the fig tower**, candles at its foot; pinnacle cover; macaque; wave 2 |
| 34-42 | split -16, ledges 8, 24; topple `pier` 128 at +48                                                                               | roots hanging into it, blue-green water at the bottom                          |
| 42-54 | 48; hung slab +96 at 45-48                                                                                                      | dig camp: spoil heap cover, tripod, torches, bee comb, wave 3                  |
| 54-72 | 32, 16; hollow floor 16 at 60-66; enclosure wall behind and at the end                                                          | cracks, dust, the fall                                                         |

### 5.6 The Dig (2.5 screens)

Under the platform: ceiling of roots, brick footings and beams at many heights with holes of daylight.
Three levels: seep pool and lower drift at -16, main floor 0..16, plank walks on ropes +48 / +64, a store at
+32 with the looted lintels. Falling blocks on props become steps. Focal points: the landing heap in the day
shaft; the lintel store by lamplight; the hoist bay with ropes going up into light.

### 5.7 The Gallery (1 screen)

The hoist's stop: a brick-lined shaft hall, floor 0, shelves +48 and +96 left and right, laterite footing with
fig roots through it, a niche with a leaf-carved stone, torches; daylight from the top. Two waves, then up.

### 5.8 Lion Terrace (boss, 1 screen)

Level flags 0 with a low moulded step at both ends, two plinths, two bare piers, a stone gateway whose lintel
(+72) is the Watcher's perch, the sanctuary and its stair behind, treetops at eye level, noon. Raiders' tools
lie dropped. After the fight the lions sit whole with marigolds, the door's lamp lights.

## 6. Working rules for every builder

- One worktree, many hands. Own only your files; in a shared file make the smallest edit, re-read it just before.
  Never revert someone else's change. No commits, no stash, no installs, no git checkout of files.
- Node 22: `unset -f node npm npx 2>/dev/null; export PATH=/opt/homebrew/opt/node@22/bin:$PATH`. Run only the tests you
  need, one file at a time, `VITEST_MAX_WORKERS=2`. Never the whole suite: the lead runs it.
- Python with Pillow and numpy: `~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3`. A ComfyUI server on 8188 may be painting:
  leave it alone. Raw paintings are read only.
- Every new picture goes through Pixelize or the kit cutter: 32 colours for backdrops, 16 for sprites, props
  and doors, one palette per tile kit. Magenta is cleared first; look for a purple rim at 4x.
- The dev server for this worktree is on port 8985 (the lead keeps it up). Never touch 8765 or 8975.
- Look at your work in the real game (`scripts/shots.mjs`) at 1x and 3x beside the target picture, more than once,
  and fix what you see before you report. Say honestly what is still weak.
- Coding style is the repo's: small files (150 lines), functions of 40 lines, complexity 10, no comments but short
  whys, no hex outside `src/art/`.

## 7. Tests every zone must pass (added 2026-12-22 morning)

Besides the route test and the tile and terrain rules: `test/unit/data/hollow-rules.test.js` (no roof a head goes through, no
stone at body height) and `tile-road-rules` (no deck more than 48 over the ground beside it).

## 8. Promised to other sessions (2026-12-22)

- Beng Mealea (slot 24) copies our `posts.js`, `rubble*.js`, `layer-laying.js`, sea-trails frames and `leap.js` at our commit.
