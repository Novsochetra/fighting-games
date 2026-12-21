# the words of prompts.md round its tables; make_batch.py fills in the counts and the tables
HEAD = '''# Phnom Da, round 1: the whole stage

{jobs} Krea jobs in `scripts/batch1.json` (names `pd-…`, seeds between 20001 and {last}), to run as
one batch in one pod session: there is no test run and no later round. The {twins} riskiest prompts
are in it twice, the second time as a `-b` job on a seed of its own, so the better of the two is
picked without going back to the pod.

They cover every zone of `plan.md` back to front (sky, far, middle, near, play plane, foreground),
a tile kit of its own for every zone (one painting of a rounded block of its ground that is cut
3 × 3, with the lip for its tops and the fringe for its undersides; its landmarks; a sheet of
small dressing), the made things that carry the hero from one ground to the next (the rope ferry,
the rope bridge, the plank cover that breaks, the hoist, the bamboo scaffold), the flood as its
own layers so it can rise, the hiding obstacles, things to break, rain, run-off and light effects
on black, things that are alive, loot, three new raiders, the boss's reference pictures, the end
door, and one mock screen per zone. All of it is our own design: the tower is painted with the
real character of its kind and age (laterite below, old brick above, one doorway, a stepped roof)
and named in no prompt; no character, vehicle, logo or picture of another game is asked for.

No job uses `init`. `scripts/make_batch.py` wrote both `scripts/batch1.json` and this file from
`scripts/batch_parts/`: change a prompt there and run `python3 scripts/make_batch.py` again, so
the two never drift apart.

```bash
python3 concepts/runpod/comfy_pod.py up        # prints the pod's COMFY_URL when it is ready
cd concepts/stages/phnom-da
export COMFY_URL=https://<pod>-8188.proxy.runpod.net
export COMFY_PASSWORD=$(cat ../../runpod/.comfy-password)
python3 scripts/gen.py scripts/batch1.json
python3 scripts/fetch.py scripts/batch1.json
python3 ../../runpod/comfy_pod.py down         # the pod bills until this runs
```

At about 13 s a painting on the pod, the batch takes about 30 minutes. Paintings land in
`~/ComfyUI-Shared/output/phnom-da/`. Nothing has been run.

Always set `COMFY_URL`: without it `gen.py` queues on the local ComfyUI, which is not to be used.
`scripts/gen.py`, `scripts/fetch.py` and `scripts/template.json` are Bokor's, with the output
folder changed to `phnom-da` and nothing else.

**Seeds.** Mission 20 has the range 20001–20999. Every job's seed is written down by its name in
`scripts/batch_parts/seeds.py`, and no seed comes twice. The first list ran 20001–20170 in batch
order, and a job from it keeps the seed it had. The 39 seeds of the cell paintings that the block
sheets replaced are not used again. The twelve block sheets took the next free seeds, 20171–20182,
one each; a new job takes the next seed after the highest in the file.

## Rules in every prompt

- **Flat from the side, no tops.** The game's camera looks straight at the side of everything.
  "Straight side view" alone lets the painter turn a crate or a raft until its top shows, so
  `make_batch.py` passes every prompt through `../flat_view.py`, which adds "flat with no
  perspective, only the front faces are visible and the top surfaces are not visible" to each prop,
  vehicle and deck, and "flat with no perspective" to each building and background piece. The doors
  and the boss stay a little turned on purpose. A painting that shows a top or a second side is
  rejected.
- **A zone's ground comes from its one block sheet only** (`pd-tile-<zone>-blocks`); no other job
  paints a piece of walkable ground. What else is walked on is a made thing or a landmark with a
  prompt of its own (the sluice's lintel, the rock arch, the fallen trunk, the temple stair, a
  deck, a boat, a platform), never a top, an end, a face, a fill or a step of the ground. See
  "Tile kits: one block painting, cut 3 × 3".
- **One palette a zone, said word for word.** The block sheet and every other job that joins its
  zone's ground (the zone's landmarks and its dressing sheet, the plank cover's kerbs, the gate's
  brick stumps, the court's fallen blocks) name the same palette, and with it the zone's deepest
  shade:
  - Drowned Fields: "grey-brown clay, olive-brown silt, pale straw and rice-green, the deepest
    shade a deep grey-green and not black",
  - Stilt Village: "silver-brown timber, pale driftwood grey, straw tan and dark rope tan, the
    deepest shade a deep slate blue-green and not black",
  - The Laterite Cut: "dark rust-brown, deep orange-ochre, wet orange and olive moss green, the
    deepest shade a deep olive-brown and not black",
  - The Cave: "grey-brown rock, pale cream flowstone, rust-orange stain and warm umber, the
    deepest shade a deep umber and not black",
  - Brick Terraces: "burnt orange-brown brick, dark rust-brown laterite, grey-buff sandstone, pale
    grey lichen and olive moss green, the deepest shade a deep slate-green and not black",
  - The Tower's Court: "dark rust-brown laterite, grey-buff sandstone, bright gold on the left
    edges and olive moss green, the deepest shade a deep slate-blue and not black".

  Neighbours differ on purpose: clay, then timber, then red laterite, then grey rock, then orange
  brick, then laterite in a sandstone kerb under gold. Every other keyed sheet says "the deepest
  shade a deep slate-brown and not black".
- **Paint it lit, and say from where.** The light comes from the **left** in every picture: the
  storm and the flood come up behind the hero, and so does the sun when the cloud breaks. It
  starts high and flat and ends low and gold. Every prompt has one of these, word for word, or the
  same light said for its own kind of picture (a rim on a front layer, "on each" on a sheet of
  small things):
  - Drowned Fields and the canal: "flat pewter-grey monsoon daylight from the upper left under a
    low cloud ceiling with cool grey-green shadows on the right sides and undersides",
  - Stilt Village: "soft rain-grey daylight from the upper left with slate blue-green shadows on
    the right sides and undersides, mid-bright and not dark",
  - The Laterite Cut: "storm-grey daylight from the upper left on wet stone, the wet red laterite
    rich and saturated, with deep olive-brown shadows on the right sides and undersides",
  - The Cave and the hoist's shaft: "cool pale grey daylight falling in from the upper left with
    warm umber shadows on the right sides and undersides, mid-bright and not dark",
  - Brick Terraces: "clearing silver after-rain daylight from the left with a first pale gold edge
    on the left sides and cool slate-green shadows on the right sides and undersides",
  - The Tower's Court and the end door: "low warm gold sunlight from the left through a break in
    the storm clouds, a bright gold rim on the left edges and long cool slate-blue shadows on the
    right sides and undersides",
  - things used in every zone: "soft neutral grey daylight from the upper left with grey-green
    shadows on the right sides and undersides"; code tints them to the zone.

  Sheets that are light itself say so instead (`pd-fx-flame`, `pd-fx-light`, `pd-fx-caustics`,
  `pd-fx-sunrays`, `pd-fx-glints`, `pd-fx-boss-light`).
- **Paint it dry, add the flood in code.** No keyed picture has water round its foot: near layers,
  set pieces, tiles and obstacles are "standing dry with no water painted round its foot", and
  everything that floats is "cut off flat along its waterline at the bottom with no water
  painted". The flood is five pictures of its own (`pd-flood-…`, `pd-fx-flood`), laid over the
  foot of everything at its level of the moment, so it can rise. Only the far strips, the four sky
  plates, the two cards and the seven mocks show the flood painted: it is far away in the first,
  and nothing is cut from the others.
- **One water.** The flood is "opaque silty ochre-brown flood water with pale pewter-grey
  reflections" wherever a prompt names it, and "no blue" where water is the whole picture.
- **Rust-brown, never pink.** Laterite is "dark rust-brown and deep orange-ochre" and old brick
  "burnt orange-brown, never pink and never rose" in every prompt that has either: pink on a
  magenta ground is keyed away with it. "No pink, no purple" is in all {jobs} prompts; the gold
  sky adds "no red, no orange-pink".
- **No black areas.** Shade is deep slate-brown, olive-brown or umber. No prompt asks for night
  or dusk, and none calls its light dark: the rain sky and the cave are "mid-bright and not
  dark"; doorways show "warm shadowed grey-brown and not black" (the end door's alone is "almost
  black", as the door rule asks). Bats and buffalo are "not pure black".
- **No fog, mist, rain, glow, halo or light shaft in a plate or on a sprite.** They are twelve
  pictures on flat black, drawn additive (`lighter`) in code. A lit lamp on a keyed sheet shows "a
  bright amber flame and no halo painted round it"; a lit room is "a flat warm amber hearth light
  inside and no halo". Only the two cards and the seven mocks may show rain and light shafts.
- **Body only.** The ferry, the boats, the hoist, the raiders and the boss say "no water, no
  splash, no rain, no mist, no glow … nothing touching the edges of the picture". The Yeak is
  painted whole to his feet; the flood cuts him at the waist in code.
- **A real tower, and everything else our own.** The tower is "an ancient pre-Angkorian Khmer
  temple tower … lower walls big dark rust-brown laterite blocks … upper walls and stepped roof …
  thin old burnt orange-brown brick … one tall narrow doorway in a plain grey-buff sandstone
  frame". No prompt names the place. Everything the raiders built (ferry gear, hoist, scaffold,
  palisade, camps) and the quarry are our own design.
- **Nothing holy is hit or stood on.** The spirit houses, the candle niches, the cave's cell, the
  pedestals, the guardian statues and the tower stand behind the fight and never break. The
  cave's cell holds "one plain square stone pedestal … and nothing standing on it … no statue, no
  idol". Carving is "only leaf scrolls and lotus petals", with "no figures and no faces"; the one
  face in the batch is the door guardian's, a Yeak, who is a guardian and not a god.
- **No skulls, no bones, no blood. No flags, banners, signs or letters.** Cloth is plain: tarps,
  sacks, a checkered krama. Sacks, crates and jars say "no labels and no letters". Boat prows are
  "plain with no face and no eyes painted". Nobody in the village's pictures: its people left by
  boat at first light, and its animals are shown alive and safe.
- **Nothing woven, meshed or see-through.** The ferry and the hoist are open decks with "no mesh,
  no cage, no cabin"; the rope bridge has "one single thick hand rope … short thick upright ropes
  spaced far apart … no net"; bamboo is "thick poles with wide gaps and no fine lattice"; baskets
  and trays are "solid with no see-through weaving"; the jar's sling is "four thick ropes with
  wide gaps and no net".
- **No ladders.** The temple stair is "solid underneath down to one flat level foot line"; the
  scaffold and the hoist's guide posts say "no rungs".
- **A broken thing is one thing in two or three states, left to right**, or two things in two
  rows.
- **A hiding obstacle is big and solid**: "as tall as a standing man's chest and wider than it is
  tall … solid with no holes to see through" (36 w tall and 30 w wide or more in the game).
- **The door stands on one flat line.** Both door prompts carry, word for word: "the steps and the
  building stand together on one flat level ground line along the very bottom, nothing under them,
  no roots, no rocks, no leaf piles, no slope, the bottom edge is a straight horizontal line", and
  "no plants at its foot".
- **No text anywhere.**
- `gen.py` adds the magenta sentence and the style line itself.

## Sizes

As on Bokor. **w** is a world pixel: the view is 384 × 216 w, the road's surface is row 184, every
backdrop layer is 216 rows tall. **s** is a sprite pixel, half a world pixel: fighters, props,
platforms and effects are stored twice as fine. The hero is 60 s tall, 30 w on screen. One block
of the tile kit is 16 w. Boats (the ferry, the raiders' boats) are stored in w, one pixel to one
world pixel, as Tonle Sap's are.

A `21:9` painting is 1568 × 672, so `key 0.3214` gives 504 × 216. A `16:9` is 1368 × 768, a `1:1`
is 1024 × 1024, and a `9:16` is 768 × 1368, which at 0.5 is 384 × 684 w: one screen wide and a
little over three screens tall. Every keyed sheet goes through `purekey.py` first (it and
`match.py` are in `../phnom-kulen/scripts/`), then `painting_layers.py key <scale>`, `pieces`
where it holds more than one thing, and the palette fold (48 colours a layer, 32 a sprite).
Sprites then go through `match.py` with `strength=0`. The `key` scales in the tables are a start.
Pictures on black are never keyed: they are scaled, cut by brightness and drawn additive.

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

`pd-door-end-low` is a third picture of the door, as a smaller tower shrine, on a seed of its own.

## The flood: five pictures that make water rise

The flood has one number in code, its level in w over the zone's lowest floor, and it is drawn
from that number in every layer. Nothing else in the batch has water painted on it.

| Layer | Art | Parallax | Where its top row lies |
| ----- | --- | -------- | ---------------------- |
| back sheet | `pd-flood-body` under one row of `pd-flood-surface`, hazed 0.3 | 0.45 | 6 w above the level: it covers the feet of the near layer and the posts of `pd-village-houses` |
| in the play plane, behind the tiles | `pd-flood-body` under `pd-flood-surface` | 1.0 | on the level: seen in every gap, breach, sump and under every deck |
| in the play plane, in front | `pd-flood-body` at 0.9 alpha, one row of `pd-flood-surface`, `pd-fx-flood` wakes | 1.0, after the fighters | on the level: it lies over the faces of the tiles it has covered and over the legs of whoever wades |
| where it runs | `pd-flood-rush` in place of the surface | 1.0 | the torrent gully, the sluice channel, round the Yeak |
| front band | `pd-flood-front` | 1.15 | 8 w under the level, only once that is on the screen |
| what rides on it | `pd-flotsam`, `pd-life-ducks`, `pd-village-floats`, the swimming buffalo | 1.0 and 0.45 | their flat bottoms on the level, bobbing 1 w |
| light on it | `pd-fx-glints`, `pd-fx-mist-low`, rain rings of `pd-fx-rain` | with their layer | on the level |

- **Rising.** The level climbs 1 w at a time. Each step is shown by the surge crest of
  `pd-fx-flood` running along the surface from the left, and by the foam line where the water
  meets a tile face. The surface strip is shifted 1 w left and right on a slow beat so it never
  stands still.
- **What it covers stays drawn.** Tiles, obstacles and dressing under the level are still there,
  under `pd-flood-body` at 0.9 alpha: the hay rick's top, the watch platform and the sluice's
  lintel stand out of the water after the dikes are gone.
- **The summit's water is gold.** In the Tower's Court the flood's pictures are tinted toward
  `#c8a050` on their left-lit rows, and `pd-fx-glints` lies on the surface.

## The rides: what the pictures must do

| Ride | Built on | From start to end | Length | At about |
| ---- | -------- | ----------------- | ------ | -------- |
| Rope ferry | Tonle Sap's lake and boats (`lake`, `boats: ['pdFerry']`, `boatIn` waves, `drift`) | `pd-canal-banks` (the near stage), 672 w of open canal, `pd-canal-banks` (the far stage) | 2 screens | 0.65 w a tick: about 15 s |
| Hoist | the engine's `lift` exit with new art (`pdHoist`) | the cave's great chamber (216 w), the cave kit's `fill` cells (150 w), `pd-shaft-quarry` (684 w: cave rock, the well lining with its gallery, the roots, the terrace's foundation), the terrace kit's `fill` cells (130 w), the head of `pd-hoist-stations` | 1180 w: five and a half screens | 84 w a second for 14 s |

- **The ferry goes sideways.** It is a boat of the lake engine: one deck 112 w wide that crosses
  from bank to bank while the camera follows. The rope is one line in code from the near stage's
  post through the ferry's own post to the far stage's post; it dips 2 w at the ferry. The canal
  is the flood (`pd-flood-body`, `pd-flood-surface`), at the lake's own level, 12 w under the
  deck. `pd-canal-far` slides in behind at 0.2 so the village is seen coming.
- **The rain arrives on the canal.** The crossing starts dry under `pd-sky-fields` with the
  "first drops" sheet of `pd-fx-rain`. Half way over, `pd-fx-rain-curtain` drifts in from the
  left, the back plate is cross-faded to `pd-sky-rain`, and the heavy sheet starts.
- **Raiders come by boat.** `pd-raider-boats` come alongside from both sides (`boatIn`). The
  canal's drift (`drift`) is the log, the roof piece and the door of `pd-flotsam`.
- **The hoist goes up through the hill.** The four bands of `pd-shaft-quarry` pass in turn; the
  lit gallery is where raiders step onto the deck. The two guide posts (`pd-tile-hoist-rails`)
  scroll with the wall; the near one is drawn after the fighters, darkened 0.3, at 1.15.
- **The water comes up after it.** For the first three screens of the ride the flood's surface
  stands 24 w under the deck and climbs with it (`pd-flood-surface`, `pd-fx-flood`, a wide
  `pd-fx-cascade` falling past); where the roots begin it falls behind. A Reed Diver comes aboard
  out of it.
- At the top the wall is swapped for `pd-sky-break` behind the head frame.
- A plate's top and bottom rows will not match the next picture's. Hide each join behind a row of
  the foot kit's `hang` cells, a band of roots, or the gallery's floor beam.

## Terrain: each zone has its own ground

The maps with real heights are in `plan.md`. The shapes are the game's own
(`src/data/missions/ground-shapes.js`) and the tile terrain drawer of Ta Prohm, Preah Vihear and
Bokor: a zone names its kit (`tiles: 'pd-fields'` and so on), gives its `ground` as columns and
heights, its `platforms`, its `blocks` overhead and its `moats`. A fighter walks up a step of 8 w
or less and jumps a taller one, up to 32 w; he jumps a gap of 40 w.

| Zone | Kit | Ground made of | Heights used (w) | What makes it not flat |
| ---- | --- | -------------- | ---------------- | ---------------------- |
| Drowned Fields | `pd-tile-fields-blocks`; `pd-tile-fields-sluice` | banded wet rice-field clay in a rim of clods, grass and young rice on the lip | 0, +16, +32; breach and channel at −16; platforms at +48 and +64 | a breach crossed on a sunk ox-cart, two walked flights, a watch platform, the old sluice walked over and waded under, the levee |
| Stilt Village | `pd-tile-village-blocks` | plank decks on beams and round posts, open underneath; closed bays of posts before a plank wall | 0, +16, +32, +48; walkway at +48, granary deck at +64 | three decks joined by plank stairs, a broken walkway over a moored boat, a deck overhead, a yard crossed on a raft that sinks |
| The Laterite Cut | `pd-tile-foot-blocks` | small cut laterite blocks in a rim of worn laterite, wet gravel on the lip | 0, +16, +32, +48; shelves at +48 and +64, raider deck at +80 | jumped benches, a torrent gully under a fallen trunk, a cut shelf, a walked flight, a walled yard with a floor that breaks |
| The Cave | `pd-tile-cave-blocks`; `pd-tile-cave-arch` | layered water-worn rock in a rim of flowstone, under a roof of the same | −16 (sump), 0, +16, +32; arch at +32, shelf at +64; the roof's underside at +96, at +48 over the squeeze | a roof with cracks, a sump under a natural rock arch, three chambers at three heights, a low squeeze |
| Brick Terraces | `pd-tile-terrace-blocks`; `pd-tile-terrace-stairs`, `pd-tile-terrace-drain` | old brick in a rim of laterite blocks, sandstone paving on the lip | 0, +32, +48, +64; pit at 0; lintels at +64 and +80; scaffold at +80, +96, +112 | three terraces, three walked stairs, a collapsed section under a scaffold with a drain tunnel below, the scaffold up the last wall |
| The Tower's Court | `pd-tile-summit-blocks` | laterite blocks in a sandstone kerb, a kerb of lotus petals on the lip | 0, +16 | a causeway just above the flood between a stair head and the tower's plinth, two cover blocks, the Yeak's floor 24 w under the hero's |

Every fight is on a flat run of seven blocks (112 w) or more. Height is for flavour, loot, short
cuts and the raiders' perches, never a wall in the middle of a fight.

## Tile kits: one block painting, cut 3 × 3

The first list painted each zone's ground as seven to nine separate jobs (a top strip, end caps, a
fill, an underside, steps, ledges, faces). Separate paintings never agree: colour, value, stone
size and light drift from cell to cell, their ends are hard and square, and the map reads patched.
Now each zone's ground is **one painting**, `pd-tile-<zone>-blocks` (with a second seed, `-b`): a
single rounded block of the ground that is cut into a 3 × 3 grid (corner, edge, corner / edge,
centre, edge / corner, edge, corner), the way a hand-made tileset is built. Every cell then shares
one palette, one light and one stone size, and the rounded rim makes every join clean.

A block sheet is 16:9 on magenta, in its zone's light sentence and its zone's palette, and holds
these pieces, set apart, painted together:

| Piece | What it is | Scaled to | Gives |
| ----- | ---------- | --------- | ----- |
| A, the solid block | a square of the ground, as wide as tall, a soft rounded rim of the edge stuff on all four sides, the inside filled evenly | 48 × 48 w | 3 × 3 cells: the four outside corners, the four edge middles, the centre |
| B, the frame | a square ring of the same ground round a square hole of magenta, the same rim outside and round the hole | 64 × 64 w; 80 × 80 or 96 × 96 w where that puts the wall's inside rim on a 16 w line | the inside corners, and more edge middles from its straight runs |
| C, the bar | a level bar three times as wide as tall, rimmed all round | 48 × 16 w | a ledge's left end, middle and right end; the half-block tread |
| D, the single block | a small square block, rimmed all round | 16 × 16 w | a lone floating block or a stepping stone |
| E, the top lip | a long level strip of what lies on the walked top, with a rounded end at each side | 16 w tall, a whole number of cells long | what code lays along every top and over the top corners |
| F, the fringe | a long level strip of what hangs under the ground, flat along its top | 16 w tall, eight cells long | what code hangs under every underside |

The Tower's Court has no overhang and so no F. No prompt asks for a grid, numbers, tile lines or
labels: a picture model draws them. The cutter finds the grid.

**The cutter** is code for later; nothing here has been run. What it does:

1. `purekey` the magenta, then find each piece's bounding box. The solid square is A, the square
   with a hole is B, the piece three times as wide as tall is C, the smallest square is D, and of
   the long strips the upper is E and the lower is F.
2. Quantize the **whole sheet** to one palette of about 24 colours before anything is cut, so
   every cell of the kit shares it. A `-b` sheet that gives variants is mapped onto the first
   sheet's palette, not quantized on its own.
3. Scale each piece to its size in the table: a smooth downscale to twice that size, then
   nearest-neighbour to the size itself, so the pixels stay hard. Measure B's wall first and take
   the size that makes it 16 or 32 w thick.
4. Cut every piece on a 16 w grid.
5. Make the centre cell and every edge-middle cell tile: wrap each by half a cell and heal the
   seam that lands in its middle, sideways for a top or bottom edge, up and down for a side edge,
   both ways for the centre.
6. Lay E's lip over the top-row cells and the two top corners, its walk line on the cell's first
   full row. Keep E's two rounded ends: the left one closes `capL` and the right one `capR`, and
   they close the lip where it meets a rising wall at `innerL` and `innerR`.
7. Write the cells into the 128 × 128 w kit atlas, eight cells to a row, in the rows that
   `apps/web/games/steel-and-dust/src/render/tiles/tile-cells.js` names:

| Atlas row | Cells | From the block sheet |
| --------- | ----- | -------------------- |
| 0 | `top` × 8 | A's top-middle cell and B's top run, under E's lip; more from the `-b` sheet |
| 1 | `fill` × 8 | A's centre cell, the same cell wrapped by half a cell, and the `-b` sheet's |
| 2 | `deep` × 8 | the `fill` row shaded by the kit's `depthShade` |
| 3 | `capL`, `capR` | A's top-left and top-right corners under E's rounded ends |
| 3 | `faceL` × 2, `faceR` × 2 | A's left-middle and right-middle cells; B's left and right runs |
| 3 | `innerL`, `innerR` | the cells of B's bottom wall under the hole's two lower corners: a top with the rim curving up into the wall beside it |
| 4 | `under` × 6, `underL`, `underR` | A's bottom-middle cell and B's bottom run; A's bottom-left and bottom-right corners |
| 5 | `hang` × 8 | F cut in eight; clear in the Tower's Court |
| 6 | `half` × 4 | C's three cells and D, each with its middle eight rows taken out so the top rim meets the bottom rim, in the top half of the cell |
| 6 | `ledgeL`, `ledgeM` × 2, `ledgeR` | C's left end, C's middle and the `-b` sheet's middle, C's right end, under E's lip |
| 7 | `back` × 8 | no kit of Phnom Da has a back-wall job (the Cave's wall is the plate `pd-cave-back`): the `fill` row at twice the `depthShade`, for the inside of the sluice's channel, the pit and the drain tunnel |

Variants come from every straight run on the sheet (A's edge middles, B's four runs, the length
of E and F) and from the `-b` seed: when both seeds come well, the better one is the kit and the
other gives its second looks. **No engine change is needed: the atlas layout stays as
`tile-cells.js` has it**, and the terrain drawer reads a block-sheet kit as it reads any other.

What has no cell in the atlas is kept as a small piece of its own beside it, set by hand like any
dressing: D, the lone block; and B's two upper inside corners, for where the Cave's roof meets a
wall.

What the first list's cell jobs gave that the block sheets do not:

- **Steps.** A jumped step is the kit's own `capL` over `faceL`; a walked flight of 8 w steps is
  the `half` cells. Only the temple's own stair keeps a painting, of its single step
  (`pd-tile-terrace-stairs`), and its flights are built from that step in code: it is a landmark,
  and it names the terrace's palette.
- **Platforms on legs.** The fields' bamboo watch platforms and the terraces' fallen lintels on
  their stumps are the bamboo stage and the sandstone slab of `pd-platforms`. The quarry's cut
  shelves, the cave's rock shelf and the village's walkways are their kits' `ledge` cells.
- **Pillars and piers.** A free pillar is a `faceL` beside a `faceR`, tiled upward.
- **The laterite fill three zones shared** is gone: each zone's fill is its own block's centre.
- **Ends that told a story** (the washed-out dike, the snapped deck, the collapsed brick) are
  rounded ends now; the story is told by the dressing sheets and the near layers.

**The Stilt Village is the one ground that is not a solid block**: a plank deck on posts with the
flood showing under it. Its sheet is the same six pieces in timber. A is a closed bay of the
under-house (posts before a plank wall, in a rim of beams) for the few places the village is
solid. B is the **open bay**: a beam above and below and a post at each side, round an opening of
magenta. A deck is laid as a block one course tall, so it takes C's `ledge` cells under E's
planks with F's gourds and paddles hanging below; B's side runs are the posts, tiled down to the
water as dressing, and B's top run is a beam with nothing under it. The decks of the two rides
(`pd-ferry`, `pd-hoist`) and the scaffold are sprites and were never tile kits.

## The crossings: what carries the hero to the next ground

| From | To | The made thing | Kind | Art | In the engine |
| ---- | -- | -------------- | ---- | --- | ------------- |
| Drowned Fields | Stilt Village | the village's rope ferry over the old canal | a ride, sideways | `pd-ferry`, `pd-canal-banks`, `pd-canal-far`, `pd-raider-boats` | Tonle Sap's lake and boats with one new boat kind; the rope is a line |
| Stilt Village | The Laterite Cut | the long rope-and-plank bridge to the hill | walked | `pd-bridge-rope`, `pd-bridge-ends` | a run of platforms over a `pool` moat on the road between the zones; `fallingPlanks` behind the hero |
| The Laterite Cut | The Cave | the plank cover over the old shaft | a drop | `pd-floor-break` | the `fall` exit with new art |
| The Cave | Brick Terraces | the raiders' cargo hoist up the old well shaft | a ride, upward | `pd-hoist`, `pd-shaft-quarry`, `pd-tile-hoist-rails`, `pd-hoist-gear`, `pd-hoist-stations` | the `lift` exit with new art |
| Brick Terraces | The Tower's Court | the raiders' bamboo scaffold up the last wall | jumped, three stages | `pd-scaffold` | three platforms of a new kind, 16 w apart in height |

Inside the zones, smaller made things do the same work: the half-sunk ox-cart in the breach, the
sluice's lintel, the moored boat and the raft (`pd-village-floats`), the fallen trunk
(`pd-trunk-bridge`), the rock arch (`pd-tile-cave-arch`), the scaffold stage over the collapsed
terrace.

## Where each obstacle and breakable goes

| Thing | States | Zones | Hides a raider | What it does |
| ----- | ------ | ----- | -------------- | ------------ |
| hay rick, stranded boat, rice-sack stack (`pd-hide-fields`) | 1 | Drowned Fields, waves 1, 2, 3 | the hay rick and the sacks | the boat is only a boat; the hay rick's top stays above the flood after its dike is gone |
| jar cluster, upturned boat, rice bin (`pd-hide-village`) | 1 | Stilt Village | the jars and the boat | the rice bin hides loot instead |
| block stack on a sledge, root plate, loot handcart (`pd-hide-foot`) | 1 | The Laterite Cut | the blocks and the handcart | the root plate is only cover from the slinger |
| stalagmites, crate stack, cargo sledge (`pd-hide-cave`) | 1 | The Cave | the crates and the sledge | the stalagmites hide nobody |
| fallen gable, loot heap, toppled door frame (`pd-hide-terrace`) | 1 | Brick Terraces | all three | the last hiding raiders of the mission |
| two fallen laterite blocks (`pd-summit-props`) | 1 | The Tower's Court | no | the hero's cover from the club sweep; his wave is jumped |
| water jar, palm-sugar rack | 2 | every zone but the cave | no | loot; the jar spills a puddle |
| raider crate, rice sacks | 2 | every zone | no | loot or nothing |
| canoe on trestles, fish-sauce cask | 2 | Drowned Fields (the levee), Stilt Village | no | loot |
| boat barricade | 3 | Stilt Village, The Laterite Cut, Brick Terraces | no, jumped (28 w) | the raiders behind it lose their cover |
| hanging water jar (`pd-jar-drop`) | 3 | the headman's deck of the Stilt Village | no | a blow to its rope drops it on who stands below |
| sinking raft (`pd-village-floats`) | 2 | Stilt Village, the flooded yard | no | tips and sinks a moment after it is stood on (`crumble`) |
| palisade gate (`pd-gate-break`) | 2 | end of the Brick Terraces | — | closes wave 3; opens the way to the scaffold |
| plank cover (`pd-floor-break`) | 3 | end of The Laterite Cut | — | breaks by itself when the zone is clear: the fall into the Cave |

A pond heron (`pd-life-heron`) stands on every obstacle that hides a raider and flies off half a
second before he leaps: the tell. A Reed Diver has his own tell: the bubbles and the reed of
`pd-fx-flood` on the water beside the fight, and a fish that leaps away. Never broken and never
stood on: the spirit houses, the candle niches, the cave's cell, the pedestals, the guardian
statues, the tower.

## Used again from earlier missions (no new art)

- The lifts' "ready" ring (Preah Vihear's `pv-fx-lift-ready`), tinted amber, on the ferry's deck
  and the hoist's.
- Bokor's hiding ambush (`hideIn`) and its tell, with the heron in the crow's place.
- Tonle Sap's lake, boats, `boatIn` waves, drift logs and falling planks.
- The naga's rolling wave (`tide`), with `pd-fx-boss`'s four frames, for the Yeak's slam.
- The foundry's vents (`vents`), re-skinned as the water spouts of the Yeak's stamp.
- Ta Prohm's falling block and its warning shadow: the cave's loosened stalactites, and the
  block the Yeak throws, which stays as a step.
- Preah Vihear's wind (`wind`), held to the ground: the push of the torrent in the quarry's
  gully and of the run-off on the terraces' stairs.
- The powder keg, the campfire, the rolling boulder (a loose cut block, down the quarry's flight
  and the terraces' second stair).

## Left to code, not to a second run

- **The flood's level** and everything drawn from it (see "The flood" above).
- **Rain.** The sheets of `pd-fx-rain` scroll along their slant: first drops on the canal, heavy
  from the rain front to the end of the Laterite Cut, thin on the first terrace, none from the
  third. Puddles in the dressing sheets get a ripple now and then; `pd-fx-mist-low` lies on the
  flood while the rain is heavy.
- **Run-off.** `pd-fx-runoff` threads hang from the teeth of every underside fringe and run
  down
  every cut face and from every spout; `pd-fx-cascade` lies on every walked stair of the quarry
  and the terraces, and thins out as the rain does.
- **Lamps and hearths.** Each lit lamp is its sprite, a `pd-fx-flame` frame and a `pd-fx-light`
  disc that breathes a little; a hanging lantern swings by turning about its hook. The lit
  doorway and window of `pd-village-houses` get the doorway and window patches.
- **Daylight in the Cave.** Under each crack in the roof a `pd-fx-light` shaft, a thread of
  `pd-fx-runoff` and a pool on the floor. Between the cracks the zone is tinted 0.25 toward
  `#3c3428`; torches cut a warm round out of it. `pd-fx-caustics` plays on the roof, brighter as
  the flood rises.
- **Ropes.** The ferry's rope, the hoist's two ropes, the hanging jar's rope and the bridge's
  ropes beyond its ends are lines in the rope colour of the sprite.
- **Turning wheels.** The windlass, the pulley wheels and the capstan wheel of `pd-hoist-gear`
  turn while the hoist or the ferry moves.
- **The bridge goes.** Planks fall from `pd-bridge-rope` behind the hero; when he lands on the
  hill the span is drawn slack and then gone, and the hanging end of `pd-bridge-ends` swings from
  the hill's post.
- **The clouds break.** From the last screen of the terraces `pd-fx-sunrays` fades in; in the
  Tower's Court the shafts brighten each time the Yeak loses a quarter of his health, and
  `pd-fx-rain-curtain` stands far off at the right.
- **The Yeak turns back to stone.** When he is beaten his sprite is cross-faded to the third
  piece of `pd-yeak-statues` on the empty pedestal, under the gold burst of `pd-fx-boss-light`;
  the flood sinks 8 w and its glints brighten.
- **The tint of everything keyed**, from pewter in the fields to slate in the rain and gold on
  the summit.

## Code the art needs that the game does not have yet

- **The rising flood.** A water level for a zone that climbs on a clock and by the fight's
  progress, slows whoever wades in it, carries off whoever is out of his depth, and is drawn over
  every layer. Until it exists the flood stands still: `pool` moats and `shallows` (Koh Ker's
  seen water) at each zone's starting level, and the chase is told by the art alone.
- **A boss who wades.** The Yeak's floor lies 24 w under the hero's; he is drawn cut at the
  waterline with a wake. Until it exists he walks on the causeway like any boss, with `shallows`
  water over his feet.
- **A surfacing ambush.** A Reed Diver comes up out of the flood beside the fight, with his tell.
  Until it exists he is a `burrowIn` wave with a splash for the dust.
- **A ferry on a rope.** The lake's boats cross by themselves today; a rope line and landings of
  new art are all that is asked. A current that pushes the ferry, or a rope the raiders can cut,
  is not in this plan.
- **A back plate cross-faded on a boat ride** (the rain arriving on the canal). The lift rides
  swap their plate behind the shaft; a boat ride has nothing to hide the swap, so it is a fade.
- **A floating platform that rides the flood's level** (`pd-village-floats`, `pd-flotsam`).

## Risks

- Nothing in this batch has been run. The {twins} extra seeds are the only cover.
- **Red on magenta.** Laterite, old brick, the carnelian beads, the Yeak's waist cloth, the
  rooster's comb. `purekey.py` takes strong pink for background: look at every lit red edge. A
  brick wall that comes rose is folded toward `#a8582c` before it is keyed.
- **Blue water.** Krea paints water blue. Every water prompt says "ochre-brown" and "no blue"; a
  blue flood is folded toward `#8c6c3c`, and its glints toward pewter.
- **Water painted where none is asked.** Stilt houses, boats and reeds want water under them.
  Anything keyed that comes standing in water has the water cut off level at its foot.
- **Gold that goes pink or purple.** `pd-sky-gold`, `pd-sky-break`, `pd-summit-far`,
  `pd-fx-sunrays`, the door. Fold pink toward `#e0b050` and violet toward `#4c6480`.
- **A cave that comes black** (`pd-cave-back`, `pd-shaft-quarry`). Two seeds each; a dark plate
  is lifted toward `#6c5c48` before the fold.
- **Faces and figures.** `pd-tower-mid`, the door, `pd-terrace-near`, `pd-tile-terrace-drain`,
  `pd-hide-terrace`, `pd-cave-shrine`. A tower that comes with carved faces, a cell that comes
  with an image, or a lintel that comes with a figure is not used; paint out a small one.
- **The guardian's face** (`pd-yeak-statues`, the boss). It must read as a temple guardian, fierce
  and whole, never as a god and never as a monster with wounds. A statue that comes broken is
  not used.
- **Open decks.** The ferry may come with a roof or a ferryman, the hoist as a cage or a basket.
  The prompts give the deck's width against the rail's height and ask for nothing on it.
- **Ropes and bamboo as mesh.** `pd-bridge-rope`, `pd-scaffold`, `pd-gate-break`, `pd-platforms`.
  A net is redrawn by hand as a few thick lines.
- **Block sheets.** A new kind of picture, and each zone's whole ground: all six have a second
  seed. A sheet may come as a scene, with a drawn grid or labels, with the frame's hole filled,
  with pieces touching, or with a block that is a rounded hill and not a square; a rim may come
  thicker on one piece than another. A piece that fails is taken from the `-b` sheet, mapped onto
  the first sheet's palette. A strip (E or F) that fails on both is drawn by hand in the sheet's
  palette.
- **The village's open bay** must come open: beams and posts round magenta. If it comes filled,
  the posts are cut from the closed bay's rim.
- **Counts** ("twelve steps", "three times as wide") are often off by one. Each piece is scaled
  on its own.
- **Three states** (`pd-jar-drop`, `pd-floor-break`, `pd-barricade-break`, the raft) can come as
  three different things.
- **Loops** (`pd-fx-runoff`, `pd-fx-cascade`, `pd-fx-drips`, the heron, the wave) are key shapes,
  not smooth loops; expect to draw in-betweens or blend in code.
- **Tiny things** (`pd-life-small`, `pd-life-ducks`, `pd-loot`, the dressing sheets) come too big
  and too detailed; they are cut down hard and tidied by hand.
- **New kinds of picture**: `pd-flood-surface`, `pd-fx-rain-curtain`, `pd-fx-caustics`,
  `pd-village-eaves`. The first two have a second seed; the others can be drawn by hand if they
  fail.
- **The boss** may come with extra arms, flames, a halo or a second weapon. `pd-boss-weapons` is
  the club to keep.
- All of it still needs the palette fold, the haze and sizing against the 30 w hero before it sits
  beside the other roads.
'''
