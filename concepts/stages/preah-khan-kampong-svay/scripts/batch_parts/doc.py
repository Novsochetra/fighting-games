# the words of prompts.md round its tables; make_batch.py fills in the counts and the tables
HEAD = '''# Preah Khan of Kampong Svay, round 1: the whole stage

{jobs} Krea jobs in `scripts/batch1.json` (names `pk-…`, seeds 22001–{last}), in the order of the
tables below, to run as one batch in one pod session: there is no test run and no later round.
The {twins} riskiest prompts are in it twice, the second time as a `-b` job on the next seed, so the
better of the two is picked without going back to the pod.

They cover every zone of `plan.md` back to front (sky, far, middle, near, play plane, foreground),
a tile kit of its own for every zone (one painting of a rounded block, cut 3 × 3 into every cell
of the kit, and a sheet of small dressing), the crossings between the zones (the war
elephant and the raiders' ox-carts, the loading stage and the landing terrace, the roof that
falls and the shaft it falls through, the rope ferry), the hiding obstacles, things to break, dust,
light and water effects on black, things that are alive, loot, three new raiders, the boss's
reference pictures, the end door, and one mock screen per zone. All of it is our own design: no
character, vehicle, logo or picture of another game is asked for.

No job uses `init`. `scripts/make_batch.py` wrote both `scripts/batch1.json` and this file from
`scripts/batch_parts/`: change a prompt there and run `python3 scripts/make_batch.py` again, so
the two never drift apart.

```bash
python3 concepts/runpod/comfy_pod.py up        # prints the pod's COMFY_URL when it is ready
cd concepts/stages/preah-khan-kampong-svay
export COMFY_URL=https://<pod>-8188.proxy.runpod.net
export COMFY_PASSWORD=$(cat ../../runpod/.comfy-password)
python3 scripts/gen.py scripts/batch1.json
python3 scripts/fetch.py scripts/batch1.json
python3 ../../runpod/comfy_pod.py down         # the pod bills until this runs
```

At about 13 s a painting on the pod, the batch takes about {minutes} minutes. Paintings land in
`~/ComfyUI-Shared/output/preah-khan-kampong-svay/`. Nothing has been run.

Always set `COMFY_URL`: without it `gen.py` queues on the local ComfyUI, which is not to be used.
`scripts/gen.py`, `scripts/fetch.py` and `scripts/template.json` are Bokor's, with the output
folder changed to `preah-khan-kampong-svay` and nothing else.

**Seeds.** Mission 22 owns the seeds 22001–22999. A job keeps the seed it was first given
(`scripts/seeds.json`, which `make_batch.py` reads and adds to), and a new job takes the seed after
the highest ever given, a `-b` twin the one after its first job. So taking a job out moves no other
job's seed, and the seed of a job that was taken out is never given again: no seed comes twice.
The five block sheets and their twins came after the first 161 jobs and hold 22162–22171; the 33
ground jobs they replace keep their old seeds in `seeds.json`, unused. The batch's seeds lie in
22001–{last}, and the tables are in batch order, not seed order.

## Rules in every prompt

- **Flat from the side, no tops.** The game's camera looks straight at the side of everything.
  "Straight side view" alone lets the painter turn a crate or a raft until its top shows, so
  `make_batch.py` passes every prompt through `../flat_view.py`, which adds "flat with no
  perspective, only the front faces are visible and the top surfaces are not visible" to each prop,
  vehicle and deck, and "flat with no perspective" to each building and background piece. The doors
  and the boss stay a little turned on purpose. A painting that shows a top or a second side is
  rejected.
- **Paint it lit, and say from where.** One sun, on the **right**, ahead of the hero: he walks
  west into the late afternoon, and the sun sinks as he goes. Light falls on right sides and top
  edges; shadows lie on left sides and undersides and reach to the left. Every prompt has one of
  these, word for word, or the same light said for its own kind of picture (a rim on a front
  layer, "on each" on a sheet of small things):
  - Laterite Road: "hot white-gold dry-season afternoon sunlight from the upper right with dusty
    teal-blue shadows on the left sides and undersides",
  - the Dry Baray and the three open skies: "low amber-gold late afternoon sunlight from the right
    with long dusty teal shadows on the left sides and undersides",
  - the Outer Wall, the landing terrace and the lily moat: "low orange late afternoon sunlight from
    the right with a hot gold rim on the right edges and deep dusty teal shadows on the left sides
    and undersides",
  - the Fallen Galleries and the fall's shaft: "warm amber sunlight slanting in low from the upper
    right with cool dusty teal-green shade on the left sides and undersides, mid-bright and not
    dark",
  - the Garuda Court: "dull copper-orange dust-storm sunlight from the right with a thin hot
    orange rim on the right edges and deep umber-teal shadows on the left sides and undersides,
    mid-bright and not dark",
  - things used in every zone, the elephant, the carts, the raft and the end door: "warm gold
    afternoon sunlight from the upper right with dusty teal shadows on the left sides and
    undersides"; code tints them to the zone.

  Raiders and the boss face right, so the sun is on their fronts: "rim light … on his front" and
  shade "on his back". Five sheets are light itself and say so instead (`pk-fx-light`, `pk-fx-flame`,
  `pk-fx-water`, `pk-fx-sparks`, `pk-fx-boss-light`).
- **Rust-red, straw-gold, ochre and grey-buff, with dusty teal shade.** Laterite is rust-red,
  sandstone grey-buff, dry mud pale grey-tan, grass and bamboo straw-gold. "No pink, no purple" is
  in all {jobs} prompts; every plate that is not keyed adds "no violet", and two of the skies "no
  red": an orange sky drifts to pink and to blood red.
- **One ground, one painting.** A zone's ground comes from its one block sheet only
  (`pk-tile-<zone>-blocks`, see "Tile kits: one block painting, cut 3 × 3"); no other job paints a
  piece of walkable ground. What else is walked on is a built thing with a name and a shape of its
  own (the bridge, the landing terrace and its stair, the scaffold, the rope bridge, the roof that
  breaks, the decks, the raft), never a tile. Each zone has one palette, said word for word in its
  block sheet and, after "in the same colours as the ground tiles of its zone", in every stone job
  that joins its tiles (its back wall, its built set pieces, its dressing sheet):
  - Laterite Road: "rust-red laterite, red-brown earth, ochre dust, straw-gold dry grass and deep
    dusty teal-blue shade, not black",
  - the Dry Baray: "pale grey-tan dry mud, chalk-white cracked crust, clay-brown bands, bleached
    straw and deep dusty teal shade, not black",
  - the Outer Wall: "rust-red laterite, grey-buff sandstone, ochre sand, hot orange-gold highlights
    and deep dusty teal shade, not black",
  - the Fallen Galleries: "grey-buff sandstone, ochre stains, charcoal-grey lichen, warm amber
    highlights and cool dusty teal-green shade, not black",
  - the Garuda Court: "ochre wind-blown sand, grey-buff sandstone, rust-red laterite kerbs,
    copper-orange highlights and deep umber-teal shade, not black".

  A block sheet says "one single painting", "every piece in the same colours … and in the same
  light", "the same border thickness and rounding on every piece", the stones "the same size on
  every piece", "the fill evenly patterned so it repeats", "straight sides and level tops between
  the rounded corners" and "nothing standing on the pieces". It never asks for a grid, a number, a
  tile line or a label: a model draws them, and the cutter finds the grid itself.
- **No black areas.** Shade is deep dusty teal. No prompt says "night" or "dusk": the galleries
  and the court are "mid-bright and not dark". Doorways show "warm brown shadow and not
  black"; cracks are "teal-brown and not black"; kites, mynas and buffalo are "not pure black".
- **Dry.** Nothing is wet but the baray's last pool and the moat. Leaves are "dusty olive, sage
  and straw-gold dry leaves" with "no bright emerald green" (the Moss Shade's `#24be59` is his
  alone); only the lily pads are fresh green, "sage and olive".
- **No dust, haze, smoke, glow or light shaft in a plate or on a sprite.** They are twelve
  pictures on flat black, drawn additive (`lighter`) in code. A lit torch on a keyed sheet shows
  "a small bright flame and no halo painted round it". Only the two cards and the six mocks may
  show dust: nothing is cut from them. The elephant and the carts say "no dust, no dust trails".
- **Body only.** The elephant, the carts, the raft, raiders and the boss say "no dust, no dust
  trails, no motion lines, no glow … nothing touching the edges of the picture … whole and
  complete".
- **The temple is real; what the raiders built is ours.** Laterite ramparts and bridges of narrow
  corbel arches, sandstone galleries with curved roofs carved like tiles, false windows of turned
  balusters, colonettes, lintels and flame-shaped pediments, lotus-bud towers: the temple's own
  era and shapes. The scaffold, the carts, the stages, the barricades, the crane and the ferry are
  the raiders' and the villagers' and our own design.
- **Carving is leaf scrolls and lotus petals.** Every carved stone says "carved only with leaf
  scrolls and lotus petals, no figures, no faces". Niches hold "an empty lotus pedestal". Three
  things are the exception, each on purpose and each whole, calm and never near a blow: the Garudas
  of the court's wall (`pk-court-wall`, `pk-garuda-figure`, and as "simple pale shapes" in
  `pk-moat-far`), the stone elephants (`pk-damrei`) and the frieze of geese (`pk-landing-west`),
  and the face tower far off (`pk-stung`, see "Not decided" in `plan.md`). The Garuda prompts say
  "whole, calm … serene and dignified … no damage to the figures, no ropes".
- **Nothing holy is hit or stood on.** The spirit house, the stone elephants, the island temple,
  the face tower, the shrine niche, the Garuda wall and the court's last doorway stand behind the
  fight and never break. What breaks is the raiders' own. No skulls, no bones, no blood: the dry
  bed has shells and dead reeds, and its dressing sheet says "no bones, no skulls".
- **Animals are never hurt.** The elephant, the oxen and the buffalo say "calm and unhurt, no
  wounds, no chains, no goad marks". The elephant was tied with a rope, and the rope is broken.
- **No flags, no signs, no marks.** Crates, sacks and iron bars say "no marks and no letters";
  hides and cloth are plain; the krama strip on a spear is "a plain strip of cloth and not a
  flag"; the road post is "plain … no letters on it". The loot has "no coins, no gems".
- **Nothing woven, meshed or see-through.** Decks are open, with "no roof, no canopy, no nets";
  hides are "stretched tight and solid … no holes"; tubs are "solid wooden"; windows are "turned
  stone balusters carved solid on the wall and not see-through"; ropes are "drawn as solid bands";
  the scaffold's bays and the wheels' spokes are thick, with flat magenta between them.
- **A broken thing is one thing in two or three states, left to right**, or two things in two
  rows.
- **A hiding obstacle is big and solid**: "as tall as a standing man's chest and wider than it is
  tall … solid with no holes to see through" (36 w tall and 30 w wide or more in the game).
- **The door stands on one flat line.** Both door prompts carry, word for word: "the steps and the
  building stand together on one flat level ground line along the very bottom, nothing under them,
  no roots, no rocks, no leaf piles, no slope, the bottom edge is a straight horizontal line", and
  "no plants at its foot".
- **No ladders.** The scaffold and the loading stage say "every bay … square and as tall as a
  standing fighter so it reads as a scaffold and not as a ladder" and "no rungs"; the tile sheets
  all say "no ladders".
- **Krea draws key poses, not loops.** The elephant's walk and the oxen's trot are four key poses
  each, for another tool to animate from. The four loops in the batch (`pk-fx-dust-part`,
  `pk-fx-dust-devil`, `pk-life-leaves`, and the flames) are each "the same thing in N frames".
- **No text anywhere.**
- `gen.py` adds the magenta sentence and the style line itself.

## Sizes

As on Bokor. **w** is a world pixel: the view is 384 × 216 w, the road's surface is row 184,
every backdrop layer is 216 rows tall. **s** is a sprite pixel, half a world pixel: fighters,
props, platforms and effects are stored twice as fine. The hero is 60 s tall, 30 w on screen. One
block of the tile kit is 16 w.

A `21:9` painting is 1568 × 672, so `key 0.3214` gives 504 × 216. A `16:9` is 1368 × 768, a `1:1`
is 1024 × 1024, and a `9:16` is 768 × 1368, which at 0.5 is 384 × 684 w: one screen wide and a
little over three screens tall. Every keyed sheet goes through `purekey.py` first (it and
`match.py` are in `../phnom-kulen/scripts/`), then `painting_layers.py key <scale>`, `pieces`
where it holds more than one thing, and the palette fold (48 colours a layer, 32 a sprite).
Sprites then go through `match.py` with `strength=0`. The `key` scales in the tables are a start.
Pictures on black are never keyed: they are scaled, cut by brightness and drawn additive.

Look at every painting before it is used, for a letter, a flag, a ladder, a figure or a face
where none was asked, pink, black shade, or a Garuda that is not whole and calm.

## Tile kits: one block painting, cut 3 × 3

Each zone's ground is one painting, `pk-tile-<zone>-blocks`, with a second seed `-b`: a rounded
block of that ground and its companions, painted together. Every cell of the zone's kit is cut
from it, so every cell has the same palette, the same light and the same stone size, and the
rounded rim makes every join clean. The cutter is code for later; this is what it has to do.

**What is on a sheet.** The pieces stand apart on flat magenta. The prompts call the rim a
"border", because two of the light sentences already say "rim" for a line of light.

| Piece             | What is painted                                                                                           | What is cut from it                                                                         |
| ----------------- | --------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------- |
| A the block       | one square block with a soft rounded rim on all four sides and an even fill                               | 3 × 3 cells: the four corners, the four edge middles, the centre                            |
| B the ring        | a square ring a little bigger than A, its wall one third of its width, a magenta hole, rimmed in and out  | the inner corners, at the corners of its hole; every straight run is more edge variants     |
| C the bar         | a level bar three times as wide as it is tall, rimmed all round                                           | the floating ledge: `ledgeL`, `ledgeM`, `ledgeR`, and `half`                                |
| D the small block | one block a third of A's size, rimmed all round                                                           | a lone floating block, a stepping stone, one block of a fallen heap                         |
| E the top lip     | a long level strip of what lies on the zone's walkable top, with a rounded end at each side               | laid along every top edge and over the top corners                                          |
| F the fringe      | a long strip of what hangs under the ground, from one level line (the road, the wall, the galleries only) | `hang`, under every underside                                                               |

**From a sheet to the 128 × 128 w atlas:**

1. Run `purekey.py` and key the magenta, the hole of B with it.
2. Quantize the whole sheet to one palette of about 24 colours before anything is cut, so every
   cell shares it. The second seed is folded to the palette of the seed that is picked.
3. Find each piece's bounding box. A is the solid square, B the square with a hole, C the bar, D
   the small square; E is the strip with the level underside, F the strip with the level top.
4. Resize each piece, a smooth downscale first and nearest-neighbour onto whole world pixels after
   it: A to 48 × 48 w, B to 64 × 64 w (or 80 × 80 w), C to 48 × 16 w, D to 16 × 16 w, E and F to
   16 w tall. Scale B's wall and its hole apart if they must be, so the sides of the hole land on
   cell lines. (Painted with a wall one third of its width, B falls on the lines by itself at
   96 × 96 w; which size to keep is under "Not decided" in `plan.md`.)
5. Cut every piece on a 16 w grid.
6. Make the centre cell and the edge-middle cells tile without a seam: wrap each and heal the
   seam, the centre on all four sides, an edge middle along its own run. E and F are cut into
   16 w lengths that wrap the same way.
7. Lay E's lip over the top-row cells and over the top corners. Keep its two rounded ends for
   `capL` and `capR` and for the inner corners.
8. Put the cells in the atlas rows of
   `apps/web/games/steel-and-dust/src/render/tiles/tile-cells.js`:

| Atlas row | Cells                                         | Cut from                                                                                                                                     |
| --------- | --------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------- |
| 0         | `top` × 8                                     | A's top middle, the middles of B's top run and the floor of B's hole, each under a different 16 w length of E                               |
| 1         | `fill` × 8 (`fill1`, `fill2`)                 | A's centre; its other looks are the same cell wrapped and shifted by half a cell, never mirrored (the light would turn)                      |
| 2         | `deep` × 8                                    | the fill again, shaded toward the palette's deepest shade by the kit's `depthShade`                                                          |
| 3         | `capL`, `capR`                                | A's top-left and top-right corners under E's rounded ends                                                                                    |
| 3         | `faceL` × 2, `faceR` × 2                      | A's left and right edge middles; the middles of B's outer left and right runs                                                                |
| 3         | `innerL`, `innerR`                            | the two ends of the floor of B's hole, where its wall rises beside the floor, with E's lip run into the corner                               |
| 4         | `under` × 6, `underL`, `underR`               | A's bottom middle, the middles of B's bottom run and the roof of B's hole; A's two bottom corners                                            |
| 5         | `hang` × 8                                    | F in 16 w lengths that hang from the cell's top row; left empty in a kit with no F                                                           |
| 6         | `half` × 4                                    | the top half of C's cells under E's lip, drawn in the top half of the cell: one tread of a walked stair                                      |
| 6         | `ledgeL`, `ledgeM` × 2, `ledgeR`              | C's left end, its middle, its right end                                                                                                      |
| 7         | `back` × 8                                    | plain courses of the zone's back-wall job, folded to the kit's palette and darkened a step; a zone with no cave leaves the fill there        |

Variants come from every straight run on the sheet and from the `-b` seed: the better painting
gives the first cells of a row, the other, folded to its palette, the rest. D is no cell of the
atlas: it is kept as a 16 × 16 w sprite beside it (`kit-<name>-block.png`) and set like any
platform sprite. **No engine change is needed**: the atlas stays eight cells by eight as
`tile-cells.js` has it, a zone still names its kit, and the terrain drawer lays the same cells.

**The five sheets:**

| Kit          | Sheet                    | Rim and fill                                                    | E, the top lip                                         | F, the fringe                       | `back` from                    |
| ------------ | ------------------------ | --------------------------------------------------------------- | ------------------------------------------------------ | ----------------------------------- | ------------------------------ |
| `pk-road`    | `pk-tile-road-blocks`    | worn laterite cobbles round packed red earth and gravel         | earth and gravel, dry grass tufts, big dry leaves      | dry roots, laterite teeth           | a pier of `pk-bridge-laterite` |
| `pk-bed`     | `pk-tile-bed-blocks`     | curled plates of cracked crust round layered dry mud            | cracked mud plates, reed stubs, bleached grass         | —                                   | no cave                        |
| `pk-wall`    | `pk-tile-wall-blocks`    | worn laterite edge stones round square pitted laterite blocks   | the rounded sandstone coping, sand, dry grass          | corbel stones, teeth, dry roots     | `pk-wall-back`                 |
| `pk-gallery` | `pk-tile-gallery-blocks` | worn sandstone edge stones round small coursed sandstone blocks | paving slabs on a band of lotus petals, sand, leaves   | a row of corbel stones, a fig root  | `pk-gallery-back`              |
| `pk-court`   | `pk-tile-court-blocks`   | worn laterite kerb stones round sandstone paving blocks         | ridges of blown sand over paving slabs                 | —                                   | no cave                        |

Their palettes are in "Rules in every prompt". These jobs say their zone's palette too, so they
sit on the tiles in the same colours: `pk-bridge-laterite`, `pk-tile-road-dress`;
`pk-tile-bed-dress`, `pk-wallow`; `pk-wall-back`, `pk-landing-west`, `pk-gate-east`,
`pk-roof-break`, `pk-tile-wall-dress`; `pk-gallery-back`, `pk-gallery-doors`, `pk-slab-break`,
`pk-tile-gallery-dress`; `pk-court-wall`, `pk-garuda-figure`, `pk-court-perches`,
`pk-tile-court-dress`. Timber is the raiders' and keeps its own colours.

**Where a zone does not fit a block:**

- **The bed is never stood on.** It is one level line under the ride for four screens, so nearly
  all of it is E's lip over one course: E must give eight different 16 w lengths that wrap. Its bar
  and its small block stand on the bed as hummocks and sand bars, behind the elephant's legs.
- **The galleries' roof is the bar.** Their C is a fallen length of stone roof with a front of
  tile ends. A long run of its cells at +64 is the roof the fight goes under and the roof walk on
  top of it, F under it is the halls' ceiling, and `pk-slab-break` is set into it.
- **A walked stair is `half` cells**, one tread of 8 w each: the road's flight of six, the
  cloister court's two steps up and two down. The landing terrace keeps its own carved stair
  (`pk-landing-west`).
- **A heap of fallen blocks is D**, stacked: the heap in the bridge's gap is the bridge's own, the
  breach's rubble and the galleries' block heaps are small blocks.
- **The moat's two quays are the galleries' ground** ending at the water in its rounded corner and
  its face. The wet band and the green waterline stain are a tint in code; the mooring is
  `pk-ferry-posts`.
- **The court has a fill of its own now.** It used the galleries' sandstone fill; its ground is
  now paving blocks in a laterite kerb under blown sand, so the two neighbours cannot be mistaken
  for each other.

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

`pk-door-end-tall` is a third picture of the door, with a taller tower, on a seed of its own.

## The crossings: what their pictures must do

| Crossing | Kind | The floor | Length | At about |
| -------- | ---- | --------- | ------ | -------- |
| the war elephant, Laterite Road to Outer Wall | a ride that goes sideways (the lake convoy of Tonle Sap, on dry land) | `pk-howdah-deck`, 104 w wide, 64 w over the bed | the Dry Baray, four screens (1536 w) | a walk (0.65 w a tick): about 35 s |
| the fall, Outer Wall to Fallen Galleries | the engine's `fall` exit | `pk-roof-break`, 80 w wide | 430 w of `pk-fall-shaft` | 2.5 s |
| the rope ferry, Fallen Galleries to Garuda Court | the lake convoy again, one raft, no raiders | `pk-ferry-raft`, 96 w wide, level with the banks | the lily moat, one screen (384 w) | a walk: about 7 s |

**The elephant ride, back to front:**

| Layer | Art | How it moves |
| ----- | --- | ------------ |
| sky | `pk-sky-baray`; the sun's glow from `pk-fx-light` | still |
| the far bank | `pk-baray-far` | 0.08 |
| dust devils, kites | `pk-fx-dust-devil`, `pk-life-birds` | 0.12–0.25, drifting left |
| the bed's middle | `pk-baray-mid`, then `pk-thkol` (`once`, half way) | 0.25; the island 0.35 |
| the bed's near things | `pk-baray-near`, `pk-life-herd` | 0.6 |
| dust behind | `pk-fx-dust-low` | 0.5 |
| the bed | the `pk-bed` kit (`pk-tile-bed-blocks`: its lip along the whole bed, its bar and small block as hummocks), `pk-tile-bed-dress`, `pk-wallow` | 1.0 |
| the carts in their lane | `pk-oxcart`, wheels and oxen from `pk-oxcart-parts` and the trot frames | race in, hold, fall back |
| the elephant | the walk frames (from `pk-elephant`, `pk-elephant-walk`, `pk-elephant-parts`) | walks at the ride's speed |
| the deck | `pk-howdah-deck` | bobs 1 w with each step |
| fighters | | |
| dust in front | `pk-fx-dust-low` over a band of the bed's haze colour, `pk-fx-dust-puffs` | 1.15 |
| foreground | `pk-baray-front` | 1.4 |

- **The deck is level and the body walks under it.** `pk-howdah-deck`'s top row is the walk line,
  64 w over the bed. The elephant's back is at the same height in all four key poses, so the deck
  only bobs.
- **Until the walk frames exist** the elephant is `pk-elephant` standing, drawn with its legs
  from the knee down inside the knee-deep dust band, and bobbing; the carts' wheels turn in code
  (`pk-oxcart-parts`) and their oxen stand in the same dust. This is the stand-in the plan names.
- **A cart** comes in from behind on the left or drops back from ahead on the right, in the lane
  beyond the elephant, slows beside the deck's end with its stage 6 w higher than the deck, and
  its raiders step down. With nobody left on it, it falls behind and tips (`pk-oxcart-parts`).
- **The wallow** (`pk-wallow`) lies across blocks 44–53 of the bed. There the dust band stops,
  `pk-fx-water`'s big splash plays under each foot, the egrets go up (`pk-life-egret`), the
  buffalo do not move, and `pk-thkol` stands behind at 0.35.
- **The banks.** `pk-stage-east` at the start and `pk-landing-west` at the end are both 64 w
  tall: the deck is level with them, and the hero walks on and off.

**The fall.** `pk-roof-break` cracks, sags and goes; the screen scrolls down the lowest 430 w of
`pk-fall-shaft` behind the falling heroes, with `pk-fx-dust-puffs`' tall burst and a gold shaft
of `pk-fx-light`; they land on the heap of roof stones in the first screen of the galleries.

**The ferry.** `pk-ferry-raft` lies against the near quay (the galleries' own ground, ending at
the water), its deck level with the bank. The rope is a line in code from `pk-ferry-posts`' near post through the raft's two
guides to the far post's pulley. Water is `pk-moat-water` from the surface down, `pk-moat-lilies`
behind and in front of the raft, `pk-fx-water`'s wake behind it. `pk-moat-far` and the storm
(`pk-sky-wall`, then `pk-fx-dust-wall` rising at 0.06) fill the sky ahead.

## Terrain: each zone has its own ground

The maps with real heights are in `plan.md`. The shapes are the game's own
(`src/data/missions/ground-shapes.js`) and the tile terrain drawer of Ta Prohm, Preah Vihear and
Bokor: a zone names its kit (`tiles: 'pk-road'` and so on), gives its `ground` as columns and
heights, its `platforms` with `kind: 'tile'`, its `blocks` overhead and its `lake`. A fighter
walks up a step of 8 w or less and jumps a taller one, up to 32 w; he jumps a gap of 40 w.

| Zone | Kit | Ground material | Heights used (w) | What makes it not flat |
| ---- | --- | --------------- | ---------------- | ---------------------- |
| Laterite Road | `pk-road` from `pk-tile-road-blocks`; `pk-bridge-laterite` | packed red earth in a rim of laterite cobbles | 0, +48, +64; the stream bed at −16; shelves at +32 and +80 | a walked flight of six, the corbel-arched bridge with a cave under its deck, its broken end with a heap in the gap, a jumped block up onto the dike |
| The Dry Baray | `pk-bed` from `pk-tile-bed-blocks`; `pk-howdah-deck` | cracked dry mud below; the fight is on the elephant's plank deck | bed 0; deck and both banks +64; carts' stages +70 | the deck is the only floor; the bed is hummocks, a pool and sand bars under it |
| The Outer Wall | `pk-wall` from `pk-tile-wall-blocks`; `pk-landing-west`, `pk-scaffold`, `pk-bridge-rope` | sandstone landing, then the rampart's laterite with a sandstone coping | 0, +32, +64; the breach at +16; shelf at +96 | a walked flight of eight down, the wall's foot, a bamboo scaffold stair and deck up, the wall walk, a breach under a rope bridge, a roof that falls |
| The Fallen Galleries | `pk-gallery` from `pk-tile-gallery-blocks`; `pk-gallery-doors` | sandstone paving on a lotus-petal band; the stone roof above is the kit's bar | 0, +16, +48; the roof walk at +80; ceiling undersides at +64, +48 over the squeeze | halls under a roof with holes, block heaps up to a roof walk with slabs that give way, a low doorway, a raised cloister court, steps down to the quay |
| the lily moat | `pk-gallery` for both quays; `pk-moat-water`, `pk-ferry-raft` | water; the raft's planks on bamboo | banks and deck 0; water −12 | open water a screen wide between two quays |
| The Garuda Court | `pk-court` from `pk-tile-court-blocks`; `pk-court-perches` | sandstone paving in a laterite kerb, sand blown over it | 0, +16; perches at +48 and +80 | two raised bases, two covers, a low pillar, two perches out of reach |

Every fight is on a flat run of seven blocks (112 w) or more; the elephant's deck is 104 w, as
Bokor's lift decks were 96 and 100. Height is for flavour, loot, short cuts and the raiders'
perches, never a wall in the middle of a fight.

## Where each obstacle and breakable goes

| Thing | States | Zones | Hides a raider | What it does |
| ----- | ------ | ----- | -------------- | ------------ |
| loaded ox-cart, termite mound, firewood stack (`pk-hide-road`) | 1 | Laterite Road | the cart (wave 1), the firewood (wave 3) | the termite mound hides nobody: not every cover does |
| crated block on a sledge, pried block stack, hide wind-break (`pk-hide-wall`) | 1 | The Outer Wall | the crate (wave 1), the wind-break (wave 3) | the block stack stands in the breach, over the loot |
| storage jars, roof-stone heap, leaning pediment (`pk-hide-gallery`) | 1 | The Fallen Galleries | the jars (wave 1), the pediment (wave 3) | the roof stones hide nobody |
| pediment block, column drums (`pk-court-props`) | 1 | The Garuda Court | no | the hero's cover from Krut's gale |
| crate, palm-sugar tub (`pk-breakables-crates`) | 2 | every zone | no | loot or nothing |
| water jar, pot stand (`pk-breakables-jars`) | 2 | Laterite Road, The Outer Wall, The Fallen Galleries | no | loot; the jar leaves a wet patch |
| charcoal handcart, hide rack (`pk-breakables-camp`) | 2 | the raider camps: the dike, the wall top, the cloister court | no | loot |
| barricade (`pk-barricade-break`) | 3 | The Outer Wall (closes wave 3), The Fallen Galleries | no, jumped (28 w) | the raiders behind it lose their cover |
| picket gate (`pk-gate-picket`) | 2 | end of the Laterite Road | — | closes wave 3; opens the way to the loading stage |
| rope bridge's middle planks (`pk-bridge-rope`) | 2 | The Outer Wall, over the breach | no | they fall a moment after they are stood on |
| roof slab (`pk-slab-break`) | 3 | The Fallen Galleries, on the roof walk | no | gives way a moment after it is stood on: the way from over to under |
| gate's gallery roof (`pk-roof-break`) | 3 | end of The Outer Wall | — | breaks by itself when the zone is clear: the fall |

A spear tip, a hat crown or a goad hook (`pk-fx-tell`) shows over every cover with a raider
behind it and twitches. Never broken and never stood on: the spirit house, the stone elephants,
the island temple, the face tower, the shrine niche, the Garuda wall, the court's doorway, and
every animal.

## Left to code, not to a second run

- **The land convoy.** The elephant and the carts are the lake convoy and its raider boats on dry
  ground (`plan.md`, "Not decided"): a deck raised 64 w over the zone's floor, a body that walks
  under it, wheels that turn, a dust burst in place of a splash when a body goes over the side.
- **Dust.** `pk-fx-dust-low` lies on the ground of every outdoor zone, one copy behind the
  fighters and one in front of their feet; `pk-fx-dust-veil` drifts over the whole screen, thicker
  zone by zone (0.15 on the road, 0.25 on the baray, 0.3 on the wall, 0.4 in the court).
  Everything a dust layer covers is also faded toward the zone's haze colour (`#e4d2a4`,
  `#e8c48c`, `#e0a868`, `#b0804c`), so far layers go pale before they vanish.
- **The storm front.** `pk-fx-dust-wall` stands far off behind the Outer Wall at 0.06, is closer
  over the moat, and in the court slides in over one end or both when Krut beats his wings. He goes
  into it and comes out of it with `pk-fx-dust-part`; `pk-fx-boss-light`'s pair of gold glints
  shows in it a moment before.
- **Wind.** From the wall top on, `pk-fx-sand`'s streaks scroll to the left, light on the wall
  and heavy in the court; grass tufts, rope ends, torch flames and falling leaves lean left.
- **The sun.** A `pk-fx-light` sun glow and flare streak sit on the sun disc of `pk-sky-baray`
  and `pk-sky-wall` and breathe a little; in the court the glow is dimmed to 0.3.
- **Long shadows.** Every fighter, the elephant and the carts throw a flat shadow that leans to
  the left, longer zone by zone (the boss's own is `pk-fx-boss`'s oval, straight under him).
- **Light in the galleries.** Under each hole in the roof a `pk-fx-light` shaft with
  `pk-fx-sand`'s motes drifting in it and a pool on the floor. Between the holes the zone is
  tinted 0.2 toward `#3c4c48`; torches and candles cut a warm round out of it.
- **Fires.** Each lit torch, fire bowl, candle and oil lamp is its sprite, a `pk-fx-flame` frame
  and a `pk-fx-light` disc; the smelting furnaces get `pk-fx-sparks`.
- **Ropes.** The ferry's rope, the crane's rope, the elephant's bell rope and the rope bridge's
  ends run on as lines in the colour of the sprite.
- **Water.** The moat's lilies bob a pixel; `pk-fx-water` ripples open round them, glints run
  along the surface band, the raft leaves its wake. A mirrored, squashed copy of `pk-moat-far` at
  0.3 alpha lies on the water.
- **The elephant's life.** Ears, tail and trunk from `pk-elephant-parts` move on their own
  clocks; it trumpets when the ride starts and when the far bank is in sight; at the wallow it
  blows a jet (`pk-fx-water`).
- **The end.** When Krut is beaten the dust walls draw back, the sky plate is cross-faded from
  `pk-sky-storm` to `pk-sky-wall`, he stands in the empty niche of `pk-court-wall` and
  `pk-garuda-figure`'s panel is drawn over it: the wall is whole. One feather lies on the paving.
- **The tile cutter.** A block sheet becomes its kit's atlas in code ("Tile kits: one block
  painting, cut 3 × 3"). Nothing in the engine changes for it.
- **The quays' wet band.** The galleries' cells that stand in the moat are darkened from the
  water line down and get a 1 w sage line at it.
- **The tint of everything keyed**, from white-gold on the road to amber on the baray, orange on
  the wall and copper in the court.
'''
