# the words of prompts.md round its tables; make_batch.py fills in the counts and the tables
HEAD = '''# Beng Mealea, round 1: the whole stage

{jobs} Krea jobs in `scripts/batch1.json` (names `bm-…`, seeds between {first} and {last}), in
order from low risk to high risk inside each part of the stage, to run as one batch in one pod
session: there is no test run and no later round. The {twins} riskiest prompts are in it twice, the
second time as a `-b` job on the next seed, so the better of the two is picked without going back
to the pod.

They cover every zone of `plan.md` back to front (sky, far, middle, near, play plane, foreground),
a tile kit of its own for every ground (earth bank, causeway, boardwalk, rubble, gallery roof,
passage, the heap), each cut from one painting of a rounded block ("Tile kits: one block painting,
cut 3 × 3"), with what holds it up and a sheet of small dressing, the three things that carry the
hero on (the rope
ferry, the scaffold, the block hoist) and the plates that pass behind them, the spans and the roof
that give way, the hiding obstacles, things to break, mist, light and ghost light on black, things
that are alive, loot, three new raiders, the boss's reference pictures, the end door, and one mock
screen per zone. All of it is our own design on a real temple's stone: no character, vehicle, logo
or picture of another game is asked for.

No job uses `init`. `scripts/make_batch.py` wrote both `scripts/batch1.json` and this file from
`scripts/batch_parts/`: change a prompt there and run `python3 scripts/make_batch.py` again, so
the two never drift apart.

```bash
python3 concepts/runpod/comfy_pod.py up        # prints the pod's COMFY_URL when it is ready
cd concepts/stages/beng-mealea
export COMFY_URL=https://<pod>-8188.proxy.runpod.net
export COMFY_PASSWORD=$(cat ../../runpod/.comfy-password)
python3 scripts/gen.py scripts/batch1.json
python3 scripts/fetch.py scripts/batch1.json
python3 ../../runpod/comfy_pod.py down         # the pod bills until this runs
```

At about 13 s a painting on the pod, the batch takes about {minutes} minutes. Paintings land in
`~/ComfyUI-Shared/output/beng-mealea/`. Nothing has been run.

Always set `COMFY_URL`: without it `gen.py` queues on the local ComfyUI, which is not to be used.
`scripts/gen.py`, `scripts/fetch.py` and `scripts/template.json` are Bokor's, with the output
folder changed to `beng-mealea` and nothing else.

**Seeds.** Mission 23 has the range 23001–23999. Every job has a seed of its own and keeps the one
it was first given (`scripts/batch_parts/seeds.py`): a job taken out leaves its seed unused, and a
new job takes the next one after the highest. The fourteen block sheets came later than the rest
and have 23161–23174; the 35 seeds of the cell paintings they replaced are not used again. A `-b`
twin has the seed after its first job's.

## Rules in every prompt

- **Flat from the side, no tops.** The game's camera looks straight at the side of everything.
  "Straight side view" alone lets the painter turn a crate or a raft until its top shows, so
  `make_batch.py` passes every prompt through `../flat_view.py`, which adds "flat with no
  perspective, only the front faces are visible and the top surfaces are not visible" to each prop,
  vehicle and deck, and "flat with no perspective" to each building and background piece. The doors
  and the boss stay a little turned on purpose. A painting that shows a top or a second side is
  rejected.
- **Paint it lit, and say from where.** The light comes from the **upper left** in every picture,
  so the hero, the raiders and every prop sit in every zone without being painted again. What
  changes from zone to zone is the light's colour and what it falls through. Every prompt has one
  of these, word for word, or the same light said for its own kind of picture (a rim on a front
  layer, "on each" on a sheet of small things):
  - Naga Causeway and the raft crossing: "clear rain-washed green-gold morning sunlight from the
    upper left with cool jade-green shadows on the right sides and undersides",
  - the Rubble Field: "soft leaf-filtered green-gold forest daylight from the upper left with deep
    moss-green shadows on the right sides and undersides",
  - Gallery Roofs: "warm gold late-afternoon sunlight from the upper left with cool blue-green
    shadows on the right sides and undersides",
  - the Passages and the hoist's shaft: "cool pale blue-white daylight falling from the upper left
    through gaps overhead with slate-blue shadows on the right sides and undersides, mid-bright
    and not dark",
  - the Fallen Sanctuary: "pale blue-jade blue-hour light from the upper left with a thin pale
    silver-aqua rim on the left edges and deep blue-green shadows on the right sides and
    undersides, mid-bright and not dark",
  - things used in every zone, and the end door: "soft green-gold daylight from the upper left
    with cool jade-green shadows on the right sides and undersides"; code tints them to the zone.

  Seven sheets are light itself and say so instead (`bm-fx-dapple`, `bm-fx-light`, `bm-fx-flame`,
  `bm-fx-fireflies` and the three `bm-fx-ap-…` sheets).

- **Blue-grey sandstone, deep green moss, and two timbers.** Stone is "weathered blue-grey
  sandstone … pale cream and sage lichen patches and deep green moss". Warm things are few:
  amber where a raider's lamp burns, orange marigolds, the red of a krama. "No pink, no purple" is
  in all {jobs} prompts; the blue-hour sky adds "no violet".
- **Old timber is silver-grey and gives way; new timber is honey-gold and holds.** Every prompt
  that shows timber says which, in the same words: "old silver-grey weathered timber, cracked and
  furred with pale lichen and green moss" or "new honey-gold sawn timber and thick yellow-green
  bamboo poles lashed with tan rattan rope". The player learns it on the causeway and is tested on
  it to the end.
- **A zone's ground comes from its one block sheet only.** `bm-tile-<ground>-blocks`, painted
  twice, is the one picture every cell of that ground's kit is cut from ("Tile kits: one block
  painting, cut 3 × 3"); no other job paints a piece of walkable ground. What is not ground stays
  a picture of its own: what holds the ground up (`bm-tile-cause-cols`, `bm-tile-roof-wall`), the
  dressing sheets, a platform on legs, the pontoon, the trunk bridge, the lintel of the court, the
  raft, the hoist, and the things that give way.
- **One palette a ground.** Each ground's colours are named once (`ZONES` in
  `scripts/batch_parts/common.py`) and stand word for word in its block sheet and in every kit job
  laid on that ground (its dressing sheet, its colonnade or wall, the roof's two pieces that give
  way, the back wall of the Passages). Neighbours differ clearly; each ground stays one palette:
  - the earth bank: "rust-red, red-brown, warm tan and grass-green, with deep umber-brown as its
    deepest shade, not black",
  - the causeway: "pale blue-grey, mid blue-grey, cream, sage and moss-green, with deep blue-green
    as its deepest shade, not black",
  - the boardwalk: "honey-gold, pale straw, amber-brown, yellow-green and tan, with deep
    olive-brown as its deepest shade, not black",
  - the rubble: "grey-green, moss-green, olive, ochre and earth-brown, with deep moss-green as its
    deepest shade, not black",
  - the gallery roofs: "pale gold-grey, warm grey, cream, olive and umber, with deep blue-green as
    its deepest shade, not black",
  - the Passages: "pale blue-white, blue-grey, slate-blue, grey-green and dull teal, with deep
    slate-blue as its deepest shade, not black",
  - the heap: "pale silver-aqua, blue-jade, grey-teal, sea-green and straw, with deep blue-green
    as its deepest shade, not black".
- **No black areas.** Shade is deep blue-green; in the Passages it is slate-blue; each ground's
  palette names its own deepest shade and says "not black". No prompt sets its scene at "night" or
  "dusk" or calls a place "dark": the Passages are "mid-bright and not dark", the court is the
  "blue hour … mid-bright and not dark". Doorways and windows show "solid
  deep slate-blue shadow, not see-through and not black" or "warm shadowed grey-brown and not
  black". Bats and the buffalo are "not pure black".
- **Wet, after rain.** Puddles on every floor, moss in every joint, and drops from every underside
  (`bm-fx-drips`, in code).
  Leaves are "deep green, olive and yellow-green" with "no bright emerald green" (the Moss Shade's
  `#24be59` is his alone).
- **No mist, glow, halo, sun shaft or leaf dapple in a plate or on a sprite.** They are fourteen
  pictures on flat black, drawn additive (`lighter`) in code. A lit lamp on a keyed sheet shows "a
  small bright amber flame and no halo painted round" it. Only the two cards and the six mocks may
  show mist and light: nothing is cut from them.
- **Body only.** The raft, the hoist, the raiders and the boss say "no fog, no mist trails, no
  rain, no glow … nothing touching the edges of the picture".
- **A real temple: leaves and petals only.** Every prompt that shows carved stone says "the only
  carving is leaf scrolls and lotus petals, no figures, no faces". No Buddha image and no deity is
  asked for anywhere. A looted statue is "one empty moulded stone pedestal and nothing on it". The
  naga balustrade and the stone lion are guardian figures: they stand behind the fight, whole, and
  are never hit or stood on; the hoods are "calm and still, the mouths closed". Offerings and the
  spirit house stand behind the fight and never break.
- **Everything the raiders built is our own.** Their boardwalk, scaffold, raft, hoist, derrick and
  thorn fences are invented; no real walkway or building of the site is copied. No flags, no
  banners, no signs, no labels, no letters. No guns, no coins, no crystals, no warning stripes:
  the loot is food, a bell, a bracelet, beads and a jar of fireflies.
- **The Ap is a light, and clean.** She is "shown only as the floating head of a woman and her
  hair with nothing below it … no neck and no body show at all", her face "solid and not
  see-through", with "no crown, no jewellery" (she is a ghost of folk tales, not a figure off a
  temple wall) and "no red anywhere". Her glow and the ribbon of light under her chin are never
  painted on her: they are `bm-fx-ap-glow`, on black, "a ribbon of pure light … nothing solid in
  it".
- **Nothing woven, meshed or see-through.** The scaffold is "thick upright yellow-green bamboo
  poles … with wide open gaps … no netting, no fine lattice"; the thorn fence is "a solid mass with
  no holes to see through" and the Thorn Bearer's hurdle "a dense solid mass … no holes to see
  through"; balusters stand "in front of solid …
  shadow"; the counterweight is "a box of solid planks and not a woven basket"; the cart has
  "solid wooden disc wheels"; roots are "thick roots with wide gaps and no fine mesh".
- **A thing that gives way is one thing in three states, left to right**, each state named as its
  own picture; the spans and the roof keep the same width and the same top line in all three.
- **A hiding obstacle is big and solid**: "as tall as the chest of a standing man and wider than
  it is tall … solid with no holes to see through" (36 w tall and 30 w wide or more in the game).
- **The door stands on one flat line.** Both door prompts carry, word for word: "the steps and the
  building stand together on one flat level ground line along the very bottom, nothing under them,
  no roots, no rocks, no leaf piles, no slope, the bottom edge is a straight horizontal line", and
  "no plants at its foot".
- **No ladders.** Every way up is walked or jumped: the scaffold's ramp is "four honey-gold wooden
  plank steps … every step exactly the same height and depth … no rungs, no ladders"; the boardwalk's
  posts and the hoist's masts say "no rungs, no pegs".
- **Nothing keyed may be pink.** Lotus flowers are cream-white, jasmine white, marigolds orange,
  the krama red, the egret "cream-white and not pure white". Check the pale things (lotus, egret,
  her face) for a pink fringe after keying.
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

## Tile kits: one block painting, cut 3 × 3

Each ground has one painting, `bm-tile-<ground>-blocks` (and its `-b` seed), and every cell of
that ground's kit is cut from it, the way a hand-made tileset is built from one rounded block cut
3 × 3 (corner, edge, corner / edge, centre, edge / corner, edge, corner). Every cell then shares
one palette, one light and one stone size, and the rounded rim makes every join clean. Nothing has
been cut: this is what the cutter, code for later, has to do. **No engine change is needed.** The
atlas stays as `apps/web/games/steel-and-dust-2/src/render/tiles/tile-cells.js` has it: 128 × 128 w,
eight rows of eight 16 w cells, one atlas a kit (`kit-bm-bank.png`, `-cause`, `-deck`, `-rubble`,
`-roof`, `-pass`, `-heap`).

**What is on a sheet.** Pieces set apart on flat magenta, all in one style:

| Piece | On the sheet | Sized to | What is cut from it |
| --- | --- | --- | --- |
| A, the solid block | a square block of the ground with a soft rounded rim on all four sides and an even fill | 48 × 48 w | 3 × 3 cells: four corners, four edge middles, the centre |
| B, the frame | a square ring of the same ground, a third wider, rimmed outside and round its magenta hole | 64 × 64 w (80 × 80 if it came wider: its wall is always 16 w) | 4 × 4 cells: the inside corners, more straight runs |
| C, the bar | a level bar three times as wide as it is tall, rimmed all round | 48 × 16 w | the floating ledge and the half block |
| D, the small block | one block a third of A's width, rimmed all round | 16 × 16 w | a lone block, a stepping stone |
| E, the top lip | a long thin strip of what lies on the walkable top, a rounded end at each side | 112 w long (A and B together), as tall as that makes it, about 8 w | laid along every top edge |
| F, the underside fringe | a long strip of what hangs under the ground; not on the bank's sheet or the heap's, which have no overhang | 112 w long, 16 w tall or less | hung under every underside |

**How a sheet becomes an atlas.**

1. `purekey` the magenta. Quantize the whole sheet at once to one palette of about 24 colours,
   before anything is cut, so every cell shares it. Where cells are taken from the `-b` seed too,
   fold it to the first sheet's palette.
2. Find each piece's bounding box. A piece is told by its shape, not by where the model put it:
   two big squares (B is the one with the hole), one 3 to 1 bar, one small square, and the long
   strips (E is the thinner and lies above F).
3. Resize each piece to its size in the table: a smooth downscale to twice that size, then
   nearest-neighbour to the size itself, so the rim stays crisp.
4. Cut every piece on a 16 w grid.
5. Make the centre cell and the edge-middle cells tile seamlessly: wrap each one and heal its seam
   (the centre both ways, an edge middle along its run only).
6. Lay E's lip over every top-row cell and over the two top corners; keep its two rounded ends for
   `capL` and `capR` and for the inner corners.
7. Put the cells in the atlas:

| Atlas row of `tile-cells.js` | Cut from |
| --- | --- |
| 0: `top`, eight | A's top-middle cell, B's top run and B's inside floor, each with a different stretch of E laid over it; more from `-b` |
| 1: `fill`, eight (`fill1`, `fill2`) | A's centre cell, healed; its variants from `-b`'s centre |
| 2: `deep`, eight | the `fill` cells a step darker toward the palette's deepest shade; the kit's `depthShade` darkens the courses under them in code |
| 3: `capL`, `capR` | A's top-left and top-right corners under E's rounded ends |
| 3: `faceL` two, `faceR` two | A's left and right edge middles and B's outer left and right runs, healed to tile up and down |
| 3: `innerL`, `innerR` | the two ends of B's inside floor, where the floor's rim turns up into the wall, with E laid over and its end turned into the corner |
| 4: `under` six, `underL`, `underR` | A's bottom-middle cell, B's bottom run and the roof of B's hole; A's bottom-left and bottom-right corners |
| 5: `hang`, eight | F cut into 16 w lengths; left clear on a sheet with no F |
| 6: `half` four | C's cells pressed to 8 w and set in the top half of the cell: the tread of a walked stair |
| 6: `ledgeL`, `ledgeM` two, `ledgeR` | C's left end, its middle (and `-b`'s middle), its right end, with E laid over |
| 7: `back`, eight | the plain courses of the ground's own wall where it has one (`bm-tile-cause-cols`, `bm-tile-roof-wall`, `bm-pass-back`), folded to the kit's palette; elsewhere the `fill` cells, darker. The wall paintings themselves go over these cells as the road's `backTextures` |

D has no cell of its own in the atlas: it is kept as a dressing piece (`dress/`), set by hand where
the map wants a lone block. Variants come from every straight run on the sheet and from the `-b`
seed; a cell is never turned over left to right, because the light comes from the upper left.

**The grounds that are not a block.**

- **The boardwalk** is timber on posts with air under it. Its sheet (`bm-tile-deck-blocks`) is the
  same six pieces in new timber: A is a solid crib of stacked baulks, B an open trestle bay (a
  deck, two braced posts, a sill, magenta between), C a length of deck, D two stacked baulks, E
  the row of plank ends, F the joist ends, rope ends and braces that hang under a deck. Its atlas
  is cut the same way, but from B: `top` and the caps are B's deck, `faceL` and `faceR` its two
  posts, `fill` and `deep` are left clear so the rubble shows under the boards, `under` is B's
  sill, the ledges and `half` are C (a ramp is a flight of `half` cells), `hang` is F. The crib's
  cells are for where the timber stands solid (a block step, the foot of a ramp): they are a
  second small atlas, `kit-bm-crib.png`, cut from A as any block. A post under the middle of a
  long run is B's post kept as a strip that tiles upward and set every two blocks as dressing,
  since the atlas has no cell for air with a post in it.
- **Old boards are not in any kit.** Every span of old grey timber is the thing that gives way,
  `bm-deck-break` (painted twice), and the old deck of `bm-platforms`.
- **The causeway and the roofs stand on something.** Their kits are cut as any block; the
  colonnade (`bm-tile-cause-cols`) and the gallery wall (`bm-tile-roof-wall`) are drawn over the
  kit's fill, under its top row.
- **The raft and the hoist** are decks of their own (`bm-raft`, `bm-hoist`) over water and a
  shaft: no kit, no block sheet.

## The jobs

Parallax 1.0 is the play plane. `once` means drawn one time at its place. The second column is
the seed, or the two seeds where the job has a `-b` twin. The tables are in the batch's own
order.

'''

TAIL = '''
## The second seeds

| Job | Why it has a twin |
| --- | --- |
{twin_rows}

`bm-door-end-tall` is a third picture of the door, with a stepped roof tower, on a seed of its own.

## The crossings: what carries the hero from one ground to the next

| From            | To              | What carries him                                             | Kind                | In the engine today                                                        |
| --------------- | --------------- | ------------------------------------------------------------ | ------------------- | -------------------------------------------------------------------------- |
| Naga Causeway   | the Rubble Field | the rope ferry: `bm-raft` between the two `bm-ferry-stages` | a ride, level       | a lake zone crossed on one boat; needs the raft and the dugout as new boat kinds |
| the Rubble Field | Gallery Roofs  | the scaffold: `bm-scaffold` over a ramp of the boardwalk kit | walked              | ground: a flight of four 8 w steps, +32 to +64                             |
| Gallery Roofs   | the Passages    | the roof gives way: `bm-roof-break`, past `bm-fall-vault`    | a drop              | `exit: fall`, as Ta Prohm's yard and Bokor's ballroom                      |
| the Passages    | the Fallen Sanctuary | the block hoist: `bm-hoist` up `bm-shaft-heap`          | a ride, up          | `exit: lift`, as every lift since Ta Prohm                                 |

- **The rope ferry** (about 13 seconds of water, two screens). The raft's deck is 144 w wide and
  level with both landing stages. The rope is one line in code from the near stage's pulley,
  through the raft's pulley, to the far stage's drum; it dips where the raft hangs on it.
  `bm-moat-surface` lies behind the raft from bank to bank and its lowest rows lie in front of the
  raft at half strength; `bm-fx-water` gives the wake and the glints; `bm-moat-far` and
  `bm-moat-mid` slide by at their own speeds, so the temple grows as he crosses. Raiders come
  alongside in `bm-dugout` and leap from a lone standing length of causeway (a ledge of the
  causeway kit on a column of `bm-tile-cause-cols`).
- **The scaffold** is not a ride: the hero walks up it. Its frame (`bm-scaffold`) is drawn behind
  him; what he walks on is a ramp of the boardwalk kit's `half` cells laid on the map's ground
  line.
- **The fall.** The last five blocks of roof are `bm-roof-break`. When the zone is clear it
  cracks and gives way; `bm-fx-collapse` pieces and `bm-fx-dust` go with the heroes past
  `bm-fall-vault`, and they land on a heap of vault stones in a shaft of cool light.
- **The block hoist** (about 9 seconds, three screens up). A `9:16` plate at 0.5 is 384 × 684 w.
  From the bottom up: the hoist hall (216 w), `bm-shaft-heap` (684 w), a band of the heap
  kit's fill (120 w), then the rim of `bm-heap-skyline` against `bm-sky-heap`: 1020 w
  at about 110 w a second. The two masts (`bm-tile-hoist-frame`) scroll with the wall; the near
  one is drawn after the fighters, darkened 0.3, at 1.15. Half way up the counterweight of
  `bm-hoist-gear` passes going down at twice the speed and the deck jolts. In the top third the
  wall is tinted toward the blue hour, the raiders' lamps are gone, and `bm-fx-fireflies` and one
  `bm-fx-ap-lure` light drift across the shaft's mouth.
- A plate's top and bottom rows will not match the next picture's. Hide each join behind a cross
  beam of the shoring (a row of the boardwalk kit's `under` cells), a ledge, or a band of
  `bm-fx-dust`.

## Terrain: each zone has its own ground

The maps with real heights are in `plan.md`. The shapes are the game's own
(`src/data/missions/ground-shapes.js`) and the tile terrain drawer of Ta Prohm, Preah Vihear and
Bokor: a zone names its kit (`tiles: 'bm-cause'` and so on), every kit cut from its one block
sheet ("Tile kits: one block painting, cut 3 × 3"), gives its `ground` as columns and heights, its
`platforms`, its `blocks` overhead and its `moats`. A fighter walks up a step of 8 w or less and
jumps a taller one, up to 32 w; he jumps a gap of 40 w.

| Zone                 | Ground                                                        | Kit                                                                      | Heights used (w)                                                                    | What makes it not flat                                                                                                                         |
| -------------------- | ------------------------------------------------------------- | ------------------------------------------------------------------------ | ----------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------- |
| Naga Causeway        | earth bank, then sandstone paving on columns over water       | `bm-bank` and `bm-cause` (`bm-tile-bank-blocks`, `bm-tile-cause-blocks`), `bm-tile-cause-cols`, `bm-moat-water` | 0 (bank, stage), +16 (causeway), +32 (terrace); column tops at +16, ledges at +48 and +64 | a walked stair, a breach crossed on column tops or on a pontoon low on the water, a cross-shaped terrace, an old span over a second breach with one bare column under it, a timber stage |
| raft crossing        | the raft's bamboo deck on open water                          | `bm-raft`, `bm-moat-surface`                                             | 0                                                                                   | the deck moves; raiders board from dugouts and from a standing length of causeway                                                              |
| the Rubble Field     | new and old boardwalk on posts over a field of fallen blocks  | `bm-deck` and `bm-rubble` (`bm-tile-deck-blocks`, `bm-tile-rubble-blocks`) | 0 (pits, the court), +16, +32 (boardwalk, terrace), +48 (the high deck), +64 (scaffold head); shelf at +64 | a plank ramp, an old span over a pit, a deck with a court to fight in under it, block steps, a terrace, a run of old boards, the scaffold |
| Gallery Roofs        | the ridges of stone vault roofs, with the gallery open below  | `bm-roof` (`bm-tile-roof-blocks`), `bm-tile-roof-wall`, `bm-pass-back` in the bays | 0 (gallery floor in the bays), +32 (side roof), +48, +64; pieces at +80 and +96     | three roofs at three heights, two roofless bays (a trunk over one, an old span over the other), weak roof stones, a roof that breaks           |
| the Passages         | gallery paving under the vault, choked with fallen stone      | `bm-pass` (`bm-tile-pass-blocks`), `bm-pass-water` | −16 (water), 0, +16, +32; plank walk at +16, shelf at +64; the vault's underside at +96, at +48 over the squeeze | a ceiling with gaps, a flooded stretch under a broken plank walk, three halls at three heights, a low squeeze, a hoist shaft |
| the Fallen Sanctuary | the hollow of the heap: great fallen blocks                   | `bm-heap` (`bm-tile-heap-blocks`) | 0 (the court), +16 (two shoulders); two lintel ledges at +48                        | two shoulders, two ledges reached from them, thorn thickets and leaning pillars on the floor                                                   |

Every fight is on a flat run of seven blocks (112 w) or more. Height is for flavour, loot, short
cuts and the raiders' perches, never a wall in the middle of a fight.

## Where each obstacle, breakable and thing that gives way goes

| Thing                                                              | States | Zones                                             | Hides a raider        | What it does                                                                                  |
| ------------------------------------------------------------------ | ------ | ------------------------------------------------- | --------------------- | --------------------------------------------------------------------------------------------- |
| sledge with a roped block, carved lintel, bamboo stack (`bm-hide-moat`) | 1  | Naga Causeway, waves 1, 2 and 3                   | the sledge, the stack | the lintel is only a lintel: not every obstacle hides one                                     |
| plank stack, gable stone, block cart, sacks (`bm-hide-field`)      | 1      | the Rubble Field                                  | planks, gable, cart   | the gable stone stands in the court under the deck; the raider behind it comes as others drop from above |
| tarp lean-to, roof stones, water jars (`bm-hide-roofs`)            | 1      | Gallery Roofs                                     | lean-to, jars         | the lean-to's raider throws the tarp off as he comes                                          |
| fallen gable, timber crib, tarped crates (`bm-hide-pass`)          | 1      | the Passages                                      | gable, crates         | the crib hides loot instead                                                                   |
| two leaning pillars (`bm-heap-props`)                              | 1      | the Fallen Sanctuary                              | no                    | cover from the Ap's hair lash                                                                 |
| crate, rice sacks; water jar, sugar pots; bamboo bundle, jar rack  | 2      | every zone                                        | no                    | loot or nothing; the jar spills a puddle, the oil a slick                                     |
| barricade of blocks and planks (`bm-barricade-break`)              | 3      | the library terrace, the inner gallery            | no, jumped (28 w)     | the raiders behind it lose their cover                                                        |
| thorn fence (`bm-thorn-fence`)                                     | 3      | the causeway's camp, the roof camp, the inner gallery, the court | no     | closes a camp until three blows break it; in the court it is what snags the Ap                |
| old span (`bm-deck-break`)                                         | 3      | the causeway's second breach, the field (twice), the roofs' second bay | no | shakes, then drops a moment after the hero stands on it: 64 w wide, the engine's falling planks |
| weak roof stones (`bm-roof-weak`)                                  | 3      | the second roof                                   | no                    | a dive or a thrown raider cracks them, and they give way into the gallery below               |
| the roof (`bm-roof-break`)                                         | 3      | end of the Gallery Roofs                          | —                     | breaks by itself when the zone is clear: the fall into the Passages                           |
| timber prop (`bm-timber-prop`)                                     | 2      | the cloister hall of the Passages                 | no                    | one blow knocks it out and its block comes down on whoever is under it                        |
| falling vault stones (`bm-falling-blocks`)                         | 2      | the Passages (the squeeze, the landing)           | no                    | dust trickles, a shadow gathers, the stone drops; the first one stays as a step               |
| the swinging block (`bm-derrick`)                                  | 1      | the library terrace                               | no                    | swings across the terrace on its rope on a beat and knocks down whoever it meets              |

A dove (`bm-life-dove`) sits on every obstacle that hides a raider and flies off half a second
before he leaps: the tell. Never broken and never stood on: the naga balustrade and its hoods, the
stone lion, the library, the spirit house and the offerings, the carved stones of `bm-dress-carved`.

## Left to code, not to a second run

- **Old spans.** An old span is the engine's falling planks with `bm-deck-break`'s three
  states, `bm-fx-collapse` pieces and a `bm-fx-dust` puff; no kit holds old boards. The run at the
  end of the Rubble Field is the same thing three times in a row, each span dropping a beat after
  the hero leaves it (new: today one span drops under him and that is all).
- **The Sawyer.** He kneels at a post of an old span and saws; a bar fills over him; when it is
  full the span drops with whoever stands on it. Until that is in the game he is a `scrapper` and
  the span drops the usual way.
- **The ferry.** One boat in a lake zone, the raft; the rope as a line through three pulleys; the
  raiders' boat drawn as `bm-dugout` and poled, not raced (the engine's raider boat is one fixed
  kind today).
- **Over and under.** In each roofless bay of the Gallery Roofs the inside of the gallery is
  `bm-pass-back` tinted cool, with one `bm-fx-shaft-cool` shaft and, far inside, a `bm-fx-ap-lure`
  light that drifts away to the right. In the Passages the gaps of the ceiling show `bm-sky-roofs`
  and hanging roots.
- **Daylight in the Passages.** Under each gap in the ceiling a `bm-fx-shaft-cool` shaft, a pool
  on the floor, motes and drips. Between the gaps the zone is tinted 0.25 toward `#243848`;
  raiders' lamps cut a warm round out of it, and the Ap's light a pale one.
- **The lure.** One `bm-fx-ap-lure` light goes ahead of the heroes in the Passages, a screen
  away. It waits over the loot in the flooded stretch, and it waits in the squeeze, where the
  stones fall. Lamps near it gutter. Raiders in its light turn and run past the heroes.
- **Lamps.** Each lit lamp is its sprite, a `bm-fx-flame` frame and a `bm-fx-light` disc that
  breathes a little; a hanging lamp swings through its three positions. The lamps of the court go
  out one by one when the Ap comes.
- **Sun and leaves.** `bm-fx-shaft-gold` shafts lean across the first three zones;
  `bm-fx-dapple` clusters lie on the boardwalk and the roofs and shift a little; its stripes lie
  on the court under the high deck.
- **Wet.** Puddles in the dressing sheets get a `bm-fx-water` ripple now and then; every underside
  fringe (`hang`) gets `bm-fx-drips` at random teeth; `bm-fx-mist-low` lies on the moat and among
  the blocks and is gone by the roofs.
- **Water.** `bm-moat-water` in each breach with `bm-moat-lotus` on its surface and
  `bm-fx-water` glints; `bm-pass-water` one block deep over the flooded stretch.
- **Ropes.** The ferry rope, the hoist's ropes, the derrick's rope and the ropes of the plank
  shelves run on to the screen's edge or to their pulley as lines in the colour of the sprite.
- **Turning wheels.** The pulley wheels of `bm-hoist-gear` turn while the hoist moves.
- **The Ap.** Her head and hair are the sprite; `bm-fx-ap-glow`'s disc is drawn behind her and
  its ribbon under her chin, three frames, swaying. Her hair lash, swoop and wisps are
  `bm-fx-ap-moves`. When she puts her light out the disc and the ribbon go and only
  `bm-boss-parts`' unlit face is drawn. When her ribbon crosses a thorn fence it catches: the stub
  frame, sparks, and she hangs there for three seconds.
- **The tint of everything keyed**, from green-gold on the moat to gold on the roofs, cool blue
  in the Passages and blue-jade in the court.
'''
