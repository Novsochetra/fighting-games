# the words of prompts.md round its tables; make_batch.py fills in the counts and the tables
HEAD = '''# Sambor Prei Kuk, round 1: the whole stage

{jobs} Krea jobs in `scripts/batch1.json` (names `sp-…`, seeds within 21001–{last}, one seed per
job), in order from the back of the picture to the front, zone by zone, to run as one batch in one
pod session: there is no test run and no later round. The {twins} riskiest prompts are in it twice,
the second time as a `-b` job on the next seed, so the better of the two is picked without going
back to the pod.

They cover every zone of `plan.md` back to front (sky, far, middle, near, play plane, foreground),
a tile kit of its own for every zone, each cut from one painting of a rounded block (see "Tile
kits: one block painting, cut 3 × 3"), with a sheet of small dressing, the things the hero topples
(a dead tree, two bare tower shells, a gate pier) each standing and fallen, the raft and the hoist
and what scrolls past them, the walked crossings (boardwalk, rope bridge, scaffold, root bridge),
the hiding obstacles, things to break, dust and light on black, things that are alive, loot, three
new raiders, the two lions' reference pictures, the end door, and one mock screen per zone. The
temple's own look (brick towers, an eight-sided tower, "flying palace" reliefs, sandstone lintels
and colonettes, seated stone lions) is painted as it is; everything the raiders built is our own
design, and no character, vehicle, logo or picture of another game is asked for.

No job uses `init`. `scripts/make_batch.py` wrote both `scripts/batch1.json` and this file from
`scripts/batch_parts/`: change a prompt there and run `python3 scripts/make_batch.py` again, so
the two never drift apart.

```bash
python3 concepts/runpod/comfy_pod.py up        # prints the pod's COMFY_URL when it is ready
cd concepts/stages/sambor-prei-kuk
export COMFY_URL=https://<pod>-8188.proxy.runpod.net
export COMFY_PASSWORD=$(cat ../../runpod/.comfy-password)
python3 scripts/gen.py scripts/batch1.json
python3 scripts/fetch.py scripts/batch1.json
python3 ../../runpod/comfy_pod.py down         # the pod bills until this runs
```

At about 13 s a painting on the pod, the batch takes about {minutes} minutes. Paintings land in
`~/ComfyUI-Shared/output/sambor-prei-kuk/`.

Always set `COMFY_URL`: without it `gen.py` queues on the local ComfyUI, which is not to be used.
`scripts/gen.py`, `scripts/fetch.py` and `scripts/template.json` are Bokor's, with the output
folder changed to `sambor-prei-kuk` and nothing else.

**Seeds.** Mission 21 has the range 21001–21999. A job's seed is its name's place in
`scripts/batch_parts/seeds.py`, which lists every name that was ever given one, so every job has a
seed of its own and no seed moves when a job leaves the batch or joins it. The first 170 names took
21001–21170 in batch order; the six block sheets and their second seeds took 21171–21182. The
{retired} seeds of the cell jobs they replaced are retired and never used again. A new job is
added at the end of that list; `make_batch.py` stops with an error for a name that is not in it,
or for a seed past 21999.

## Rules in every prompt

- **Flat from the side, no tops.** The game's camera looks straight at the side of everything.
  "Straight side view" alone lets the painter turn a crate or a raft until its top shows, so
  `make_batch.py` passes every prompt through `../flat_view.py`, which adds "flat with no
  perspective, only the front faces are visible and the top surfaces are not visible" to each prop,
  vehicle and deck, and "flat with no perspective" to each building and background piece. The doors
  and the boss stay a little turned on purpose. A painting that shows a top or a second side is
  rejected.
- **Paint it lit, and say from where.** The light comes from the **upper left** in every picture:
  the hero walks east into the morning with the sun climbing behind his left shoulder, and by the
  terrace it stands high. Every prompt has one of these, word for word, or the same light said for
  its own kind of picture (a rim on a front layer, "on each" on a sheet of small things):
  - Dry Forest: "low warm gold morning sunlight from the upper left with long cool blue-teal
    shadows on the right sides and undersides",
  - the raft ride and the Moat and Causeway: "clear bright morning sunlight from the upper left
    with cool teal shadows on the right sides and undersides",
  - the Ravine: "hard hot late-morning sunlight from the upper left with deep cool blue-teal
    shadows on the right sides and undersides",
  - Fig Ruin: "soft green-gold leaf-filtered sunlight from the upper left with cool olive-teal
    shadows on the right sides and undersides",
  - the Dig and the hoist's shaft: "soft warm daylight falling from the upper left with cool
    teal-brown shadows on the right sides and undersides",
  - Lion Terrace and the end door: "bright white-gold noon sunlight from high in the upper left
    with short crisp blue-teal shadows on the right sides and undersides",
  - things used in every zone: "clear warm sunlight from the upper left with cool blue-teal
    shadows on the right sides and undersides"; code tints them to the zone.

  The sheets that are light itself say so instead (`sp-fx-flame`, `sp-fx-light`, `sp-fx-dapple`,
  `sp-fx-motes`, `sp-fx-boss-light`); dust is "warm pale gold where the sunlight from the upper
  left touches it".
- **Warm rust-red, orange-red brick, dark laterite, grey-buff sandstone and dry gold, with cool
  blue-teal shade.** Leaves are "olive, sage and dry yellow-brown" with "no bright emerald green"
  (the Moss Shade's `#24be59` is his alone). "No pink, no purple" is in all {jobs} prompts: lotus
  is cream-white, marigolds orange, the krama red, the dove's breast buff.
- **No black areas.** Shade is "deep blue-teal and not black". The Dig is "mid-bright and not
  dark"; doorways show "warm shadowed brown and not black" (only the end door's inside is "a deep
  warm dark brown that is almost black", as every door's is).
- **No dust, smoke, mist, glow, halo or light shaft in a plate or on a sprite.** They are ten
  pictures on flat black, drawn additive (`lighter`) in code. The lit lamps on a keyed sheet "show a
  bright amber flame and no halo painted round them". Only the two cards and the six mocks may show
  dust and shafts: nothing is cut from them.
- **Body only.** The raft, the hoist, the raiders and the lions say "no dust, no smoke, no glow …
  nothing touching the edges of the picture … whole and complete … no ground, no shadow".
- **The real place, painted with respect.** Carving is "carved only with leaf scrolls, lotus
  petals and tiny tiered palace shapes, no figures, no faces, no inscriptions": the real reliefs
  hold figures, ours never do, so nothing with a face is ever struck. Towers that keep a doorway,
  a lintel or a relief stand behind the fight and never break. What topples is "plain bare brick
  with no carving on it, roofless and empty", and a dead tree. No statue but the two guardian
  lions; no image of a god or of the Buddha anywhere; no skulls, no bones, no blood.
- **The lions are stone.** "a great guardian lion statue of grey-buff sandstone come alive …
  clearly carved stone with chisel marks", "a stone animal and not a living one, no fur, no wings,
  no horns, no crown". They flake chips (`sp-fx-boss`) and are never broken; the last picture of
  them is whole, on their plinths, with a marigold garland.
- **No flags, no banners, no signs, no letters, no inscriptions.** Cloth is plain (tarps, sacks,
  hammocks); sacks, crates and jars say "no labels and no letters".
- **Nothing woven, meshed or see-through.** Baskets are "solid"; bamboo, roots and ropes are
  thick with wide gaps ("thick roots and no fine net of roots", "no net"); cart wheels have their
  gaps "filled with deep blue-teal shadow and not see-through"; the door's window is "carved in
  solid stone that is not see-through".
- **A broken or toppled thing is one thing in two or three states, left to right**, or two things
  in two rows. A toppled thing's fallen state has "its upper side one straight level line … that can be
  walked on": it is a deck.
- **Krea draws key poses, not loops.** Sheets of frames ask for three to six named poses of "the
  same" thing (`sp-life-doves`, `sp-root-burst`, `sp-fx-dust-burst`); the in-betweens and every
  fighter's animation are made later from the reference pictures.
- **A hiding obstacle is big and solid**: "as tall as a standing man's chest and wider than it is
  tall … solid with no holes to see through" (36 w tall and 30 w wide or more in the game).
- **The door stands on one flat line.** Both door prompts carry, word for word: "the steps and the
  building stand together on one flat level ground line along the very bottom, nothing under them,
  no roots, no rocks, no leaf piles, no slope, the bottom edge is a straight horizontal line", and
  "no plants at its foot".
- **A zone's ground comes from its one block sheet only.** No other job paints a piece of walkable
  ground: no top strip, cap, fill, underside, step, ledge or wall face of its own. What else is
  stood on is a thing and not ground (pier stumps, the root bridge, a toppled tower, a deck of
  planks): a set piece with a flat top. A block sheet asks for no grid, no numbers, no tile lines
  and no labels, since a picture model draws them: the cutter finds the grid.
- **One palette a zone, said word for word.** Each zone's ground has five colour words and its
  deepest shade (the table in "Tile kits: one block painting, cut 3 × 3"). The block sheet says
  them, and so does every other job that paints something of that ground: the zone's dressing
  sheet, its set pieces that join the tiles (`sp-tile-moat-piers`, `sp-ride-passing`,
  `sp-floor-break`, `sp-slab-crack`, `sp-root-burst`) and its back wall (`sp-ravine-back`,
  `sp-dig-back`). The root pieces and the plank walks (`sp-tile-fig-roots`, `sp-dig-plank-walks`)
  leave it out: on both seeds its brick and moss words turned roots and planks into blocks.
- **No ladders.** The hoist's guide posts say "no rungs"; the scaffold is "six equal low steps
  rising evenly to the right … no ladders, no rungs"; every keyed sheet says "no ladders".
- **No text anywhere.**
- `gen.py` adds the magenta sentence and the style line itself.

## Sizes

As on Bokor. **w** is a world pixel: the view is 384 × 216 w, the road's surface is row 184, every
backdrop layer is 216 rows tall. **s** is a sprite pixel, half a world pixel: fighters, props,
platforms and effects are stored twice as fine. The hero is 60 s tall, 30 w on screen. One block
of the tile kit is 16 w.

A `21:9` painting is 1568 × 672, so `key 0.3214` gives 504 × 216. A `16:9` is 1368 × 768, a `1:1`
is 1024 × 1024, and a `9:16` is 768 × 1368, which at 0.5 is 384 × 684 w: one screen wide and a
little over three screens tall. Every keyed sheet goes through `purekey.py` first (it and
`match.py` are in `../phnom-kulen/scripts/`), then `painting_layers.py key <scale>`, `pieces`
where it holds more than one thing, and the palette fold (48 colours a layer, 32 a sprite).
Sprites then go through `match.py` with `strength=0`. The `key` scales in the tables are a start.
Pictures on black are never keyed: they are scaled, cut by brightness and drawn additive.

## Tile kits: one block painting, cut 3 × 3

A zone's whole ground comes from one painting, `sp-tile-<zone>-blocks`, and its second seed
`-b`: the zone's ground painted once as a solid block, a frame, a bar and a single block, all with
the same soft rounded rim, and under them the strips that lie along a top or hang under an
overhang. Cells cut from one picture share its colours, its light and its stone size, which
separate paintings of a top strip, caps, a fill and an underside never did; the rounded rim makes
every join clean. **No engine change is needed**: the cutter writes the 128 × 128 w kit atlas that
`apps/web/games/steel-and-dust-2/src/render/tiles/tile-cells.js` reads today, eight 16 w cells to a
row, laid out as it is there, and a zone still names its kit and gives its `ground`, `platforms`
and `blocks`.

| Zone | Block sheet | Palette words | Rim | Fill | Top lip | Fringe | Back wall |
| ---- | ----------- | ------------- | --- | ---- | ------- | ------ | --------- |
| Dry Forest | `sp-tile-forest-blocks` | rust-red, warm ochre, grey-brown, dry gold and pale cream | earth clods and pebbles bound by roots | packed red earth, gravel, root ends | dry leaf litter and gold grass | hanging roots and clods | the fill, darkened |
| Moat and Causeway | `sp-tile-moat-blocks` | dark rust-red, deep red-brown, grey-buff, pale lichen grey and green-brown | worn laterite blocks with lichen | small square laterite blocks in courses | a sandstone kerb | laterite teeth, grass roots, a creeper | the fill, darkened |
| The Ravine | `sp-tile-ravine-blocks` | bright rust-orange, brick red, tan, pale sand and dry gold | rounded lumps of pitted rock | layered rock with seams of earth and sand | two: dry grass for the rims, sand and pebbles for the bed | rock teeth and long roots | `sp-ravine-back` |
| Fig Ruin | `sp-tile-fig-blocks` | orange-red, terracotta, pale root grey, moss olive and dry sage | worn bricks gripped by thick fig roots | thin-jointed brick in level courses | brick paving under flat roots | brick teeth and aerial roots | the fill, darkened |
| The Dig | `sp-tile-dig-blocks` | dark red-brown, umber, weathered grey-brown, dull orange-red and pale root cream | earth clods and worn timber ends | packed earth with footing bricks and root hairs | a plank walkway | the ceiling: beam ends, fig roots, clods | `sp-dig-back` |
| Lion Terrace | `sp-tile-terrace-blocks` | grey-buff, pale cream, sun-bleached orange, orange-red and lichen grey | sandstone edging blocks | sun-bleached brick in level courses | sandstone flagstones with a moulded lip | none: no overhang | the fill, darkened |

Each palette ends "with deep blue-teal as the deepest shade and not black". They are the `PAL_…`
constants of `scripts/batch_parts/common.py`. Neighbouring zones differ on purpose (red earth,
dark laterite, bright rock, brick under green, brown earth, pale stone), so the ground changes
from zone to zone while each zone stays one palette.

**What is on a sheet**, set apart on flat magenta:

| Piece | What it is | Resized to | What it gives |
| ----- | ---------- | ---------- | ------------- |
| A, the solid block | a square block, the rim on all four sides, the fill even inside | 48 × 48 w | 3 × 3 cells: four corners, four edge middles, the centre |
| B, the frame | a square ring a little bigger than A, its wall a third of its width, a square hole of magenta, the rim round its outside and round the hole | 80 × 80 w (64 × 64 w if its wall comes thin) | more corners and straight runs from its outside; the inside corners and more straight runs from round its hole |
| C, the bar | three times as wide as it is tall, the rim all round | 48 × 16 w | the floating ledge (left end, middle, right end) and the half block |
| D, the single block | a third as wide as A, the rim all round | 16 × 16 w | a lone floating block or a stepping stone |
| E, the top lip | a strip of what lies on a walkable top, rounded at both ends; the Ravine's sheet has two, rim and bed | 128 w long, about 8 w tall | laid by the cutter along every top and over the top corners |
| F, the fringe | a strip of what hangs under the ground, flat along its top; not on the Lion Terrace's sheet | 128 × 16 w | the eight `hang` cells the engine draws under an underside |

**How a sheet becomes the atlas.** The cutter is code for later; this is what it does, in order:

1. `purekey`, then key the magenta. Find each piece by its bounding box: of the two squares the
   one with an island of magenta inside is B; the bar is the box three times as wide as tall; D is
   the small square; the long strips are, from the top, the lip (two on the Ravine's) and the
   fringe.
2. Quantize the whole sheet to one palette of about 24 colours before anything is cut, so every
   cell shares it. The zone's dressing sheet, its set pieces and its back wall are folded to the
   same colours afterwards.
3. Resize each piece to its size in the table: a smooth downscale to twice that size, then
   nearest-neighbour down to it, so the rim stays crisp.
4. Cut every piece on a 16 w grid from its own box. B is cut on two grids: its outside on a grid
   from its outer box, and the cells round its hole on a grid from the hole's box.
5. Make the centre cell and the four edge middles tile seamlessly: wrap each by half a cell along
   the way it repeats, heal the seam that then shows in its middle, and wrap it back. Corners are
   not healed.
6. Lay E: its straight run, healed the same way, over every `top` cell and two pixels down the
   front, the walk line staying the cell's first row; its rounded left end over `capL` and its
   right end over `capR`; and where a floor stops against a wall (`innerL`, `innerR`) the lip ends
   in the same rounded end against it.
7. Write the cells into the atlas rows of `tile-cells.js`:

| Row | Cells | Cut from |
| --- | ----- | -------- |
| 0 | `top` × 8 | the top edge middles of A and B and the floor under B's hole, each under E's lip |
| 1 | `fill` × 8 | A's centre, healed, and more crops of the insides of A and B |
| 2 | `deep` × 8 | the `fill` cells again: `deep` is fill shaded by the kit's `depthShade`, which the engine lays on course by course |
| 3 | `capL`, `capR`, `faceL` × 2, `faceR` × 2, `innerL`, `innerR` | A's two top corners under E's rounded ends; the left and the right edge middles of A and B; the floor cells at the lower left and lower right corners of B's hole |
| 4 | `under` × 6, `underL`, `underR` | the bottom edge middles of A and B and the run over B's hole; A's two bottom corners |
| 5 | `hang` × 8 | F, cut into eight cells; its flat top joins the underside above it |
| 6 | `half` × 4, `ledgeL`, `ledgeM` × 2, `ledgeR` | the upper 8 w of C's cells with the lip on, set in the top half of a cell whose lower half is clear; C's left end, its middle (the second from the `-b` seed) and its right end, with the lip on |
| 7 | `back` × 8 | cells cut from the zone's back wall (`sp-ravine-back`, `sp-dig-back`); where the zone has none, the `fill` cells darkened 0.35 toward the zone's shade |

- **Variants** come from every straight run on the sheet (A has one of each, B's outside up to
  three and its hole one more) and from the `-b` seed. The better of the two seeds is the kit; the
  other is folded to its palette first and only fills variant places.
- **What the old cell jobs were is now laid, not painted.** A jumped step is a `top` beside a cap.
  A walked flight of 8 w steps is a run of `half` blocks. A sheer face is the edge middles. A free
  pillar two blocks wide (the earth pillar under the lookout, a pier, a footing pier) is A's left
  and right columns side by side, and the Ravine's rock stack is A whole. A floating shelf is C
  with the fringe under it; the slabs hung in the Fig Ruin's roots are C with `sp-fig-hang` strands
  drawn up from them.
- **D and the two corners over B's hole have no cell in the atlas today.** D is saved beside the
  kit as a piece of dressing (`dress/<kit>-block.png`) and set by hand as a stepping stone; an
  inside corner under an overhang is laid from `under`, and those two cut corners are kept as
  spares.
- **The Ravine's sheet gives two atlases.** `sp-ravine` has the rim's lip of dry grass;
  `sp-ravine-bed` is the same cells under the bed's lip of sand and pebbles, tinted 0.2 toward
  `#3c5c6c` with the back wall, for the ground 64 w under the rims.
- **The Dig's ceiling** is the Dig kit's `under` and `hang` rows over the whole zone, with gaps
  where daylight falls in: `sp-fx-light` shafts fall through the gaps and `sp-fig-hang` strands
  hang from it.
- **Water marks are code.** Where the causeway stands in the moat its lowest 12 w are tinted
  green-brown; the sheet's rim is the same all the way round, so no cell carries a stain.
- **Decks are not ground.** The Dig's plank walks over the seep pool (`sp-dig-plank-walks`), the
  boardwalk, the rope bridge, the scaffold and `sp-platforms` are timber decks with a painting of
  their own, laid as `solid` decks.

## The jobs

Parallax 1.0 is the play plane. `once` means drawn one time at its place. The second column is
the seed, or the two seeds where the job has a `-b` twin. The tables are in the batch's own
order.

'''

TAIL = '''
## The second seeds

| Job | Why it has a twin |
| --- | ----------------- |
{twin_rows}

`sp-door-end-tall` is a third picture of the door, under a brick tower roof, on a seed of its own.

## The rides: what scrolls past them

| Ride | What passes | Length | At about |
| ---- | ----------- | ------ | -------- |
| Rope ferry raft (sideways) | `sp-sky-moat` (0.03), `sp-moat-far` (0.12), `sp-moat-mid` (0.25), `sp-moat-surface` (0.6), the things of `sp-ride-passing` each once (0.8–1.0), `sp-moat-water` under the raft, lotus and reeds of `sp-moat-front` (1.3) | 1024 w of water between the two stages of `sp-raft-landings` | 64 w a second for 16 s |
| Brick hoist (upward) | the Dig's hoist bay (216 w), the Dig kit's fill (108 w), `sp-shaft-dig` (684 w: shored earth, laterite footing under roots, brick with a niche, the flagstones edge-on), the fig kit's fill (180 w), the head frame of `sp-hoist-gear` on the terrace | 1188 w: five and a half screens | 85 w a second for 14 s |

- **The raft is a boat of the game's lake zones**, not a new kind of ride: the ride is a zone of
  open water with one `ferry` boat that is the play floor, and the raiders come alongside in
  `sp-canoe` and board. The ferry rope is one line in code through the rings of the raft's two
  posts, from the mooring post of one landing to the other's. The raft's lowest 6 s rows are drawn
  under the first row of `sp-moat-water`.
- The clapper bell on the landing rings and the raft leaves when the heroes are on it. Half way it
  passes the pier stumps of an older crossing and the half-sunk pinnacle; an egret lifts off the
  snag. The eight-sided tower (`sp-moat-mid`) grows at the right the whole way: the landmark he is
  riding to.
- **The hoist goes up through the temple's platform.** The four bands of `sp-shaft-dig` are 171 w
  apart, so one passes every two seconds: he sees what the temple stands on. The two guide posts
  (`sp-tile-hoist-frame`) scroll with the wall; the near one is drawn after the fighters, darkened
  0.3, at 1.15. The brick-basket counterweight of `sp-hoist-gear` passes going down half way, and
  the deck jolts. Raiders drop onto the deck from the gallery opening and the niche.
- At the top the wall is swapped for `sp-sky-noon` behind the head frame: out of the brown dark
  into white-gold noon, the terrace floor level with the deck, the two lions still stone on their
  plinths.
- A plate's top and bottom rows will not match the next picture's. Hide each join behind a beam of
  the Dig's ceiling fringe (the lowest strip of `sp-tile-dig-blocks`), a root of `sp-fig-hang`, or
  a band of `sp-fx-dust-low`.

## Terrain: each zone has its own ground

The maps with real heights are in `plan.md`. The shapes are the game's own
(`src/data/missions/ground-shapes.js`) and the tile terrain drawer of Ta Prohm and Preah Vihear:
a zone names its kit (`tiles: 'sp-forest'` and so on), gives its `ground` as columns and heights,
its `platforms` with `kind: 'tile'`, its `blocks` overhead and its `moats`. Each kit is cut from
the zone's one block sheet ("Tile kits: one block painting, cut 3 × 3"). A fighter walks up a step
of 8 w or less and jumps a taller one, up to 32 w; he jumps a gap of 40 w.

| Zone | Kit | Heights used (w) | What makes it not flat |
| ---- | --- | ---------------- | ---------------------- |
| Dry Forest | `sp-forest`, from `sp-tile-forest-blocks` | −16 (gully), 0, +16, +32; shelves and the lookout at +48 and +64 | a root ramp, a bank, a gully 112 w wide with a cave under its overhang, crossed on a felled dead tree, a lookout deck, steps down to the landing |
| Moat and Causeway | `sp-moat`, from `sp-tile-moat-blocks` | water, +8 (jetties), +16, +32; wall tops at +48 and +64 | a causeway in water, a broken span on two pier stumps, the gate platform, the inner arm 112 w wide crossed on a toppled tower shell with a low jetty under it, wall-top ledges |
| The Ravine | `sp-ravine` and `sp-ravine-bed`, both from `sp-tile-ravine-blocks` (two top lips: rim and bed) | −16 (bed), +16 (ledges), +48 (rims and the rock stack); shelves at +80 | two rims 64 w over a sand bed, ledges down, the tower bridge and the rope bridge 64 w over the bed, a rock stack, a cave and a seep pool under the east rim |
| Fig Ruin | `sp-fig`, from `sp-tile-fig-blocks` | 0 (the split), +32, +48, +64; slabs at +80 and +96; the enclosure wall at +96 | a heaved floor at three heights, a rubble pit under a root bridge, a split 64 w wide crossed on a toppled pier, slabs hung in aerial roots, a floor that breaks |
| The Dig | `sp-dig`, from `sp-tile-dig-blocks` | −16 (pool), 0, +16; shelf at +64; the ceiling's underside at +96, at +48 over the squeeze | a ceiling with holes, a seep pool under a broken plank walk, galleries at two heights, a low squeeze |
| Lion Terrace | `sp-terrace`, from `sp-tile-terrace-blocks` (its own fill and faces; no underside) | 0, +16 (the two plinths and the porch); the gateway's lintel at +64 | two plinths, two leaning piers, a lintel out of the hero's reach (the lions' perch), the door's porch |

Every fight is on a flat run of seven blocks (112 w) or more. Height is for flavour, loot, short
cuts and the raiders' perches, never a wall in the middle of a fight.

## Where each obstacle and breakable goes

| Thing | States | Zones | Hides a raider | What it does |
| ----- | ------ | ----- | -------------- | ------------ |
| ox-cart of bricks (`sp-hide-cart`) | 1 | Dry Forest, wave 1 | yes | a raider vaults over the load when the hero is two blocks away |
| termite mound, fallen log, tarped brick stack (`sp-hide-forest`) | 1 | Dry Forest, waves 2 and 3 | the mound and the brick stack | the log is only a log: not every obstacle hides one, so the player keeps guessing |
| fallen door frame, upturned canoe, laterite stack (`sp-hide-moat`) | 1 | Moat and Causeway | the door frame and the canoe | the laterite stack is cover from the Brick Hod on the wall top |
| brick-sorting stack, boulders, sledge (`sp-hide-ravine`) | 1 | The Ravine | all three | the boulders hide the raider who guards the shores in the bed |
| root-bound brick mass, fallen pinnacle, spoil heap (`sp-hide-fig`) | 1 | Fig Ruin | the pinnacle and the spoil heap | the brick mass is cover from the root strikes' side of the floor |
| earth baskets, lintel stack, barrel cart (`sp-hide-dig`) | 1 | The Dig | the baskets and the lintels | the barrel cart hides loot instead |
| dead tree (`sp-tree-fall`) | 3 | Dry Forest, the gully's lip | no | a blow fells it the way it is struck: across the gully it is a bridge, and it crushes who stands under it |
| bare tower shell (`sp-tower-topple-moat`) | 2 | Moat and Causeway, the gate platform's edge | no | knock out its two shores and it falls across the inner arm: the only way over |
| leaning tower (`sp-tower-topple`, `sp-tower-bridge`) | 2 | The Ravine, the west rim's lip | no | its two shores stand in the bed; when both are out it falls onto the rock stack: the bridge |
| gate pier (`sp-pier-topple`) | 2 | Fig Ruin, the split; two more on the Lion Terrace (`sp-terrace-props`) | no | one shore; it falls across the split; on the terrace it falls on a lion and stuns it |
| timber shore (`sp-tower-shores`) | 3 | under every leaning thing | no | one blow knocks one out |
| roof prop and loose block (`sp-dig-props`) | 3 | The Dig, wave 1 | no | one blow knocks the prop out; the block falls on who stands by it and stays as a step |
| loose brickwork (`sp-fx-bricks`) | — | Moat and Causeway, the court's wall | no | falls on its shadow mark when the wall is struck or a hook pulls it |
| cracked slab (`sp-slab-crack`) | 3 | Fig Ruin, wave 1 | no | gives way under a dive or a thrown raider |
| root strike (`sp-root-burst`) | 4 frames | Fig Ruin, the last wave; Lion Terrace, phase two | no | a fig root bursts through the floor where a crack showed |
| loose bridge section (`sp-bridge-rope`) | 3 | The Ravine, the rope bridge | no | drops a moment after it is stood on, into the seep pool |
| hollow floor (`sp-floor-break`) | 3 | end of the Fig Ruin | — | breaks by itself when the zone is clear: the fall into the Dig |
| palisade (`sp-palisade-break`) | 2 | end of the Moat and Causeway's wave 3 | — | closes the wave; opens the way to the boardwalk |
| barricade (`sp-barricade-break`) | 3 | Dry Forest's landing, the Ravine's east rim, the Fig Ruin's camp | no, jumped (28 w) | the raiders behind it lose their cover |
| bee comb (`sp-life-bees`) | 3 | Dry Forest, Fig Ruin | no | struck, its swarm chases whoever is nearest; drops honeycomb |
| crate, brick basket | 2 | every zone | no | loot or nothing |
| water jar, resin pot | 2 | every zone but the terrace | no | loot; the jar spills a puddle, the resin pot a pool of amber resin |
| gourd rack, rice sacks | 2 | the raider camps | no | loot |

A dove (`sp-life-doves`) sits on every obstacle that hides a raider and flies off half a second
before he leaps: the tell. Never broken and never stood on: the eight-sided tower, the palace
wall, the fig tower, the sanctuary, the spirit house, the offerings, the lions' plinths.

## Left to code, not to a second run

- **Toppling.** A leaning thing is its standing sprite, turned about its foot through the fall
  (a quarter turn in about 0.9 s, easing in), then swapped for its fallen sprite, which is laid as
  a `solid` deck. `sp-fx-dust-burst` plays along its whole length, `sp-fx-bricks` chunks fly from
  its far end, the screen shakes, `sp-fx-leaves` come down, doves go up, the oxen startle. Who
  stands under it is crushed, raiders too. Until that is in the game the thing lies fallen from
  the start (see "Not decided" in `plan.md`).
- **Shores.** A shore is the engine's timber prop with this mission's art (`sp-tower-shores`); a
  thing with two shores creaks and leans further when the first goes.
- **Hiding.** A wave marked as hiding waits behind its obstacle, drawn under it; the dove is the
  tell.
- **Dust.** `sp-fx-dust-low` lies over the ground of every outdoor zone, one copy behind the
  fighters and one in front of their feet, and is drawn at twice its strength for four seconds
  after anything falls. `sp-fx-motes` drift everywhere the sun is; `sp-fx-dust-puffs` go under
  every landing.
- **Shafts and dapple.** `sp-fx-dust-shafts` slide slowly over the Dry Forest and the Fig Ruin;
  `sp-fx-dapple` is clipped to the tiles and the fighters and sways two pixels with the canopy.
  Both fade out toward the Ravine and are gone on the terrace, where `sp-fx-light`'s glare disc
  sits high at the left and the shadows are short.
- **Daylight in the Dig.** Under each hole in the ceiling one shaft cut from `sp-fx-dust-shafts`,
  a pool of `sp-fx-light` on the floor and a trickle of dust. Between the holes the zone is tinted
  0.25 toward `#4a2e24`; torches and lamps cut a warm round out of it.
- **Lamps.** Each lit lamp is its sprite, a `sp-fx-flame` frame and a `sp-fx-light` disc that
  breathes a little; the hanging lantern swings through its three positions.
- **Water.** `sp-moat-water` scrolls a pixel a second; lotus pads bob one pixel; `sp-fx-water`
  glints run along the surface, ripples ring the stumps, and a wake follows the raft and each
  canoe. A fighter knocked into the moat wades back to the nearest bank (the engine's `pool`).
- **Ropes.** The ferry rope, the hoist's two ropes, the rope bridge's hand rope past its anchors
  and the lookout's guy ropes are lines in the colour of the sprite.
- **Turning wheels.** The capstan and the sheave wheels of `sp-hoist-gear` turn while the hoist
  moves.
- **The two lions.** One body's frames serve both: the Watcher is the Roarer's frames with its
  own head and its moss laid over, as `sp-boss-watch` shows. A lion that turns to stone
  mid-fight is swapped for `sp-boss-stone` on its plinth in a flash of `sp-fx-boss-light`.
- **The gate.** When both lions sit, the end door's lamp lights (a `sp-fx-light` disc) and a
  doorway patch of light falls on its steps.
- **The tint of everything keyed**, from gold in the forest to green-gold under the figs and
  white-gold on the terrace.
'''
