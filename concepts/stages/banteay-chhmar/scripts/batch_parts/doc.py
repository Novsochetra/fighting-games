

# a table as the repo's formatter leaves it, every column padded to its widest cell, so a fresh run
# of make_batch.py and `npm run format` agree
def table(head, rows):
    widths = [max(len(row[i]) for row in [head, *rows]) for i in range(len(head))]

    def line(cells):
        return '| ' + ' | '.join(cell.ljust(width) for cell, width in zip(cells, widths)) + ' |'

    return '\n'.join([line(head), line(['-' * width for width in widths]), *map(line, rows)])


HEAD = '''# Banteay Chhmar, round 1: the whole stage

{jobs} Krea jobs in `scripts/batch1.json` (names `bc-…`, seeds between 27001 and {last}, one seed a
job), in order from low risk to high risk inside each section, to run as one batch in one pod
session: there is no test run and no later round. The {twins} riskiest prompts are in it twice,
the second time as a `-b` job on a seed of its own, so the better of the two is picked without
going back to the pod.

They cover every zone of `plan.md` back to front (sky, far, middle, near, play plane, foreground),
the five skies of one morning's eclipse, a tile kit of its own for every zone (one painting of a
rounded block that is cut 3 × 3, the zone's landmarks, a sheet of small dressing), the carved wall
that stands behind the fight and the panels a soldier steps out of, the made things that carry
the hero from ground to ground (the cart train, the stone war boat, the rope-way, the incline, the
bridge of shields) and the tall pictures that scroll past the two rides, the hiding obstacles,
things to break, the eclipse, light, dust and water on black, things that are alive, loot, two new
raiders and three soldiers of the wall, the boss's reference pictures, the end door, and one mock
screen per zone. The temple is the real one's character (a wide moat, a long causeway with serpent
rails, a long gallery wall carved with armies, boats and daily life, face towers, a many-armed
panel, a fallen heart under scaffolds); everything the raiders built is our own design, and no
character, vehicle, logo or picture of another game is asked for.

No job uses `init`. `scripts/make_batch.py` wrote both `scripts/batch1.json` and this file from
`scripts/batch_parts/`: change a prompt there and run `python3 scripts/make_batch.py` again, so
the two never drift apart.

```bash
python3 concepts/runpod/comfy_pod.py up        # prints the pod's COMFY_URL when it is ready
cd concepts/stages/banteay-chhmar
export COMFY_URL=https://<pod>-8188.proxy.runpod.net
export COMFY_PASSWORD=$(cat ../../runpod/.comfy-password)
python3 scripts/gen.py scripts/batch1.json
python3 scripts/fetch.py scripts/batch1.json
python3 ../../runpod/comfy_pod.py down         # the pod bills until this runs
```

At about 13 s a painting on the pod, the batch takes about {minutes} minutes. Paintings land in
`~/ComfyUI-Shared/output/banteay-chhmar/`.

Always set `COMFY_URL`: without it `gen.py` queues on the local ComfyUI, which is not to be used.
`scripts/gen.py`, `scripts/fetch.py` and `scripts/template.json` are Bokor's, with the output
folder changed to `banteay-chhmar` and nothing else.

**Seeds.** Mission 27 has 27001–27999. Every job's seed is written down by its name in
`scripts/batch_parts/seeds.py`, and no seed comes twice: `make_batch.py` stops on a job with no
seed, on a seed used twice and on one outside the range. The first list ran 27001–27200 in batch
order, and a job from it keeps the seed it had. The 40 seeds of the cell paintings that the block
sheets replaced are not used again. The twelve block sheets took the next free seeds,
27201–27212, one each; a new job takes the next seed after the highest in the file. One name comes
back with a new meaning: the first list's `bc-tile-yard-blocks` (27078 and 27079) was the top
strip of the sorted rows, and the name is now the yard's block sheet, on 27207 and 27208.

## Rules in every prompt

- **Flat from the side, no tops.** The game's camera looks straight at the side of everything.
  "Straight side view" alone lets the painter turn a crate or a raft until its top shows, so
  `make_batch.py` passes every prompt through `../flat_view.py`, which adds "flat with no
  perspective, only the front faces are visible and the top surfaces are not visible" to each prop,
  vehicle and deck, and "flat with no perspective" to each building and background piece. The doors
  and the boss stay a little turned on purpose. A painting that shows a top or a second side is
  rejected.
- **A zone's ground comes from its one block sheet only** (`bc-tile-<zone>-blocks`); no other job
  paints a piece of walkable ground. What else is walked on is a made thing or a landmark with a
  prompt of its own (a boat, a cart, a span, a deck on legs, a bridge, a pillar's capital, a
  pedestal), never a top, an end, a face, a fill or a step of the ground. See "Tile kits: one
  block painting, cut 3 × 3".
- **One palette a zone, said word for word.** The block sheet and every other job that joins its
  zone's ground (the zone's landmarks, its back wall and its dressing sheet, the clay under the
  stranded boats, the serpent rail, the basin's pillars, the gong pedestals) name the same
  palette, and with it the zone's deepest shade:
  - the Dry Baray: "pale grey-buff clay, rust-red laterite, red-brown earth and straw-gold dry
    grass, the deepest shade a deep blue-teal and not black",
  - the Long Causeway: "grey-buff sandstone, dark water-stain green, olive-brown mud, pale silt
    grey and dull lotus green, the deepest shade a deep slate-blue and not black",
  - the Carved Gallery: "grey-buff sandstone, pale pewter-silver, pale grey-green lichen and
    rust-orange lichen, the deepest shade a deep slate-teal and not black",
  - the Numbering Yard: "pale cream fresh-cut sandstone, pale sand, sawdust yellow and weathered
    grey-brown timber, the deepest shade a deep slate-blue and not black",
  - the Fallen Heart: "mossy grey-buff sandstone, dark moss green, pale fig-root grey, dry-leaf
    brown and pale bronze, the deepest shade a deep slate-teal and not black",
  - the Sanctuary of the Sun: "pale honey-grey sandstone, warm cream, soft gold and grey-green
    lichen, the deepest shade a deep teal and not black".

  Neighbours differ on purpose: clay and red laterite, then wet stone over olive mud, then dry
  stone in pewter light with orange lichen, then cream stone, sand and timber, then mossy stone in
  fig roots, then honey-pale stone in gold. The causeway, the gallery and the heap are the temple's
  one grey-buff sandstone, as the carved wall behind the fight is, so those three differ in what
  the stone carries.

- **The edge of a block is its "border".** Two of the light sentences below say "rim" for a line
  of light, so no block sheet uses that word for the edge of a piece, and the light sentences stay
  word for word.
- **Paint it lit, and say from where.** The light comes from **the upper left** in every picture:
  the sun stands over the hero's left shoulder all morning while it is eaten. Every prompt has one
  of these, word for word, or the same light said for its own kind of picture (a rim light on a
  figure, "on each" on a sheet of small things):
  - the Dry Baray: "clear bright warm-gold morning sunlight from the upper left with crisp cool
    blue-teal shadows on the right sides and undersides",
  - the Long Causeway and the Moat: "thin pale silver-gold morning sunlight from the upper left, a
    little weak, with cool slate-blue shadows on the right sides and undersides",
  - the Carved Gallery: "thin cool pewter-silver sunlight from the upper left, weak and sharp, with
    hard-edged slate-teal shadows on the right sides and undersides",
  - the Numbering Yard: "weak cool steel-grey half-sunlight from the upper left with long sharp
    deep slate-blue shadows on the right sides and undersides, mid-bright and not dark",
  - the Fallen Heart: "dim cool blue-pewter eclipse light from the upper left with a thin pale
    bronze rim on the left edges and deep slate-teal shadows on the right sides and undersides,
    mid-bright and not dark",
  - the Sanctuary of the Sun and the end door: "clear full warm white-gold sunlight from the upper
    left with clean cool teal shadows on the right sides and undersides". The arena is painted in
    the sun that comes back, and code lays the eclipse over it; nothing is painted dark,
  - the boss himself, the two eclipse pictures and the last mock: "low bronze-amber eclipse
    half-light from the upper left with a thin pale gold rim on the left edges and deep umber-teal
    shadows on the right sides and undersides, mid-bright and not dark",
  - things used in every zone: "soft clear warm white-gold daylight from the upper left with cool
    teal shadows on the right sides and undersides"; code tints them to the zone.

  The sheets that are light itself say so instead (the seventeen pictures of "The eclipse, light,
  dust and water").

- **The eclipse is light, never darkness.** Each zone is a step cooler and thinner; the Yard's
  light, the Fallen Heart's and the bronze half-light each say "mid-bright and not dark". "No
  pink, no purple" is in all {jobs} prompts. Lotus is cream-white: nothing keyed may be pink.
- **No black areas.** Shade is "deep slate-teal and not black"; a sheet that names its zone's
  palette says that palette's deepest shade in its place, the shadow colour of its own light.
  Doorways show "warm shadowed
  grey-brown and not black"; the hollow a carving leaves is "a little darker slate-buff and not
  black"; Reahu is "dark slate-teal living stone", "clearly a colour and not black"; his shadow is
  "solid deep slate-teal … not see-through and not black"; the myna's head and the bats are dark
  brown. Only the pictures drawn additive stand on black, and the bite out of `bc-fx-sun` is that
  black.
- **Leaves are "olive, dusty sage and deep green" with "no bright emerald green"** (the Moss
  Shade's `#24be59` is his alone).
- **No sun, corona, star, glint, dapple, ray, halo, dust, splash or firefly in a plate or on a
  sprite.** They are seventeen pictures on flat black, drawn additive (`lighter`) in code: the sky
  plates say "no sun disc", and the one sun of the mission is `bc-fx-sun`. A lit lamp on a keyed
  sheet shows "a small bright amber flame and no halo painted round" it. Only the three cards and
  the six mocks may show them: nothing is cut from them.
- **A carving is old stone, whole.** Every relief is "carved in shallow low relief as one flat
  plane of weathered grey-buff sandstone, the figures small and simple with worn smooth faces, old
  carving and not living people, whole and undamaged with no broken faces and no missing heads".
  The pictures of a carving that wakes (`bc-relief-step`, `bc-warboat-relief`, `bc-reahu-lintel`)
  say "no cracks, no rubble, no broken stone": the stone is left with a smooth hollow and takes
  its carving back.
- **Those who wake are soldiers, never gods.** A soldier of the wall is "a foot soldier of an old
  Khmer army carved from grey-buff sandstone and come alive … a calm worn face with blank smooth
  stone eyes", "calm and stern and not a monster". The face towers and the many-armed panel are
  never woken, hit, stood on or broken; they stand "whole and undamaged" behind the fight.
- **Nothing a fighter stands on has a face.** The block sheets say "no carving, no human figures,
  no faces" (the terrace's: "no carving but the one row of lotus petals"), and the kits'
  landmarks are "carved only with plain lotus petals and leaf scrolls, no human figures, no
  faces". The causeway's rail is a serpent "on short
  plain square stone posts". The one exception is the bridge of shields, and there he stands on
  the shields.
- **Reahu is a head and two hands.** "Only a head and two arms and no body", with "no body, no
  neck, no chest, no legs, no wings, no weapon, no flames": he is "a carved demon and not a rotting
  one". No picture shows him hurt.
- **A numbering yard with no numbers.** Every block carries "one small plain white paint dot and a
  blank cloth tag, no numbers, no letters, no writing": a painted digit comes out as scribble.
- **Body only.** The war boat, the cradle, the truck, the raiders, the soldiers and the boss say
  "no dust, no mist, no water, no splash, no glow … nothing touching the edges of the picture".
- **Water is one plane.** Things that stand in water are "cut off flat on one level water line at
  the bottom with no water painted", and `bc-moat-plane`, `bc-water-section` and `bc-water-front`
  are laid under, between and over them in code, with their reflections mirrored.
- **Nothing woven, meshed or see-through.** Scaffolds are "thick square timber posts and beams
  lashed with rope, wide gaps between them and no fine lattice", with "no tubes, no mesh"; the
  cradle and the truck say "no mesh, no net, no cage"; barricades are "thick sharpened bamboo
  stakes … with wide gaps"; baluster windows are "solid … not see-through".
- **A broken thing is one thing in two or three states, left to right**, or two things in two
  rows. Only the raiders' own things break: the debris sheet has "no stone pieces, no carved
  pieces".
- **A hiding obstacle is big and solid**: "as tall as a standing man's chest and wider than it is
  tall … solid with no holes to see through" (36 w tall and 30 w wide or more in the game).
- **The door stands on one flat line.** Both door prompts carry, word for word: "the steps and the
  building stand together on one flat level ground line along the very bottom, nothing under them,
  no roots, no rocks, no leaf piles, no slope, the bottom edge is a straight horizontal line", and
  "no plants at its foot".
- **No ladders.** Every scaffold, stage and station says "no ladder, no rungs, no steps"; the tile
  sheets all say "no ladders".
- **No flags, no signs, no text anywhere.** Cloth is plain tan tarp ("plain and not a flag"). The
  gongs are "plain with no letters and no symbols"; crates have "no labels and no letters".
- `gen.py` adds the magenta sentence and the style line itself.

## Sizes

As on Bokor. **w** is a world pixel: the view is 384 × 216 w, the road's surface is row 184, every
backdrop layer is 216 rows tall. **s** is a sprite pixel, half a world pixel: fighters, props,
platforms and effects are stored twice as fine. The hero is 60 s tall, 30 w on screen. One block
of the tile kit is 16 w. The water's surface, where it is seen, lies 12 w under the base line
(row 196), as the engine's lake does.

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

CROSSINGS = table(
    ['Crossing', 'Between', 'Kind', 'Engine today', 'Art'],
    [
        ['boat bridge', 'inside the Dry Baray', 'walked over the dried channel, or under it to a culvert cave', 'a `tile` platform over a pit in the ground', '`bc-stranded-boats`'],
        ['cart train', 'the Dry Baray → the Long Causeway', 'walked from deck to deck over a ford; the middle cart tips', "`moats` with `'pool'` and three platforms; the tip is `fallingPlanks` until a platform can tilt", '`bc-cart-train`, `bc-life-oxen`'],
        ['plank spans', 'inside the Long Causeway', 'walked; one plank falls', 'a `tile` platform, `fallingPlanks`', '`bc-spans`'],
        ['the war boat', 'the Long Causeway → the Carved Gallery (the Moat)', 'a ride that is stood on and fought on, sideways', "Tonle Sap's `lake` with one boat (a new `BOAT_KINDS` entry) and a `boatIn` wave", '`bc-warboat`, `bc-warboat-relief`, `bc-warboat-oars`, `bc-boat-landing`'],
        ['fallen lintel', 'inside the Carved Gallery', 'walked over the sunken bay, one end on a pillar stump; loot under it', 'a `tile` platform', '`bc-bridges`'],
        ['the rope-way', 'the Carved Gallery → the Numbering Yard', 'a ride down a slanted rope', '**new work**: a ride goes straight up or down today, and `exit: lift` climbs only; until then `exit: fall` with the cradle as its art', '`bc-ropeway-cradle`, `bc-ropeway-stations`, `bc-shaft-wall`, `bc-ride-gear`'],
        ['plank walk', 'inside the Numbering Yard', 'walked over the sieve pit; loot in the pit', 'a `tile` platform', '`bc-bridges`'],
        ['the incline', 'the Numbering Yard → the Fallen Heart', 'a ride up a slanted ramp', 'the slant is the same **new work**; until then a plain `exit: lift`, new art `inclineTruck`', '`bc-incline-truck`, `bc-incline-ramp`, `bc-shaft-heap`, `bc-ride-gear`'],
        ['the bridge of shields', 'the Fallen Heart → the Sanctuary of the Sun', 'walked: stone soldiers kneel in the basin and hold their shields up', '**small new work**: platforms that appear when the zone is clear; until then they are there from the start', '`bc-shield-bridge`, `bc-shield-kneel`, `bc-basin-pillars`'],
        ['the west gate', 'the Sanctuary of the Sun → the road home', 'the end door', 'as every end door', '`bc-door-end`, `bc-card-end`'],
    ],
)

RIDES = table(
    ['Ride', 'In the order it passes', 'Distance', 'At about'],
    [
        ['War boat (sideways)', "the quay of `bc-boat-landing`, two screens of `bc-moat-plane` with `bc-cause-far` sliding nearer, the water gate of `bc-boat-landing` under `bc-wall-boats`", '768 w: two screens', "the boats' own pace, 0.65 w a tick: about 20 s"],
        ['Rope-way (down)', "the top station of `bc-ropeway-stations` on `bc-wall-top`, a band of the fill cells of `kit-bc-gallery` (108 w), `bc-shaft-wall` (684 w) from its top to its foot, a band of the fill cells of `kit-bc-yard` (72 w), the yard's floor and the anchor", '864 w: four screens', '96 w a second for 9 s'],
        ['Incline (up)', "the yard's floor and the foot of `bc-incline-ramp`, `bc-shaft-heap` (684 w) from its foot to its top, a band of the fill cells of `kit-bc-heap` (108 w), the top 288 w of `bc-shaft-heap` again, the winding drum", '1080 w: five screens', '90 w a second for 12 s'],
    ],
)

TERRAIN = table(
    ['Zone', 'Ground', 'Kit', 'Heights used (w)', 'What makes it not flat'],
    [
        ['the Dry Baray', 'laterite banks and a dike under a packed-earth road; the bed, a crust of sun-cracked clay', '`bc-tile-baray-blocks` (its second lip is the bed); `bc-tile-bank-arches`', '+48, +32, +16, 0, −16 (the dried channel); the boat bridge at +32, the prow shelf at +48, the barn floor at +80, the cart decks at +8', 'a bank to come down, a channel 80 w wide under a boat that lies across it, a culvert cave, the dike to climb, a walked flight down to the ford, three decks over water'],
        ['the Long Causeway', 'sandstone paving on corbel-arched piers; a mud-and-lotus flat under it', '`bc-tile-cause-blocks` (its second lip is the mud flat); `bc-tile-cause-piers`, `bc-cause-rail`', '0, +16, +32, +48; the deck at +48 over the flat at 0; a pier top at +80', 'a walked flight up, a deck with a floor under it, a break under a plank that falls, a second break to jump, a water stair down to the boat'],
        ['the Moat', "the war boat's stone deck", 'no kit: `bc-warboat`, `bc-moat-plane`', '0', 'nothing stands still: one long deck with water at both ends, and a second boat alongside'],
        ['the Carved Gallery', 'a sandstone plinth in a rounded moulding; a timber cutting stage', '`bc-tile-gallery-blocks`; `bc-tile-gallery-pillars`, `bc-cutting-stage`', '0, +16, +32, +48, +64, −16 (the sunken bay); the lintel at +32, the stage at +64 over the plinth at +16', 'a fallen bay to climb, a second floor along the wall, a sunken bay under a lintel, a pillar perch, the fallen vault as a stair to the wall top'],
        ['the Numbering Yard', 'rows of sorted, dotted blocks; a floor of sand and duckboards', '`bc-tile-yard-blocks` (its second lip is the sand floor); `bc-gantry`', '0, +16, +32; the hung slab at +64', 'block rows walked as terraces, a hung slab, a sieve pit under a plank walk, a block that swings across the lane'],
        ['the Fallen Heart', 'tumbled blocks bound by fig roots; timber scaffold decks', '`bc-tile-heap-blocks`; `bc-tile-heap-arches`, `bc-scaffold`', '0, +16, +32; decks at +32, +64 and +96', 'scaffold decks at three heights, a propped passage under the upper shelf, a propped doorway, a still basin crossed on shields'],
        ['the Sanctuary of the Sun', 'pale sandstone terrace paving', '`bc-tile-sanct-blocks`; the pedestals of `bc-sanct-props`', '0; two gong pedestals at +16', 'two pedestals to stand on when a hand sweeps the floor; the basin behind and the gate ahead'],
    ],
)

KIT_PIECES = table(
    ['Piece', 'What it is', 'Scaled to', 'Gives'],
    [
        ['A, the solid block', 'a square of the ground, as wide as tall, a soft rounded border of the edge stuff on all four sides, the inside filled evenly', '48 × 48 w', '3 × 3 cells: the four outside corners, the four edge middles, the centre'],
        ['B, the frame', 'a square ring of the same ground, twice as wide as A, its wall one third of its width thick, round a square hole of magenta; the same border outside and round the hole', '96 × 96 w', 'the inside corners, and more edge middles from its straight runs'],
        ['C, the bar', 'a level bar as wide as A and three times as wide as tall, bordered all round', '48 × 16 w', "a ledge's left end, middle and right end; the half-block tread"],
        ['D, the single block', "a small square block a third of A's width, bordered all round", '16 × 16 w', 'a lone floating block or a stepping stone'],
        ['E, the top lip', 'a long level strip of what lies on the walked top, with a rounded end at each side', '16 w tall, a whole number of cells long', 'what the cutter lays along every top and over the top corners'],
        ['E2, the second lip', "a second strip like E, of what lies on the zone's low floor, where that is another ground", '16 w tall, a whole number of cells long', "the zone's second ground, set as dressing along the tops of its stretch"],
        ['F, the fringe', 'a long level strip of what hangs under the ground, flat along its top', '16 w tall, eight cells long', 'what hangs under every underside'],
    ],
)

KIT_SHEETS = table(
    ['Zone', 'Block sheet', 'Atlas', 'Inside the block', 'Its border, all round', 'E, the lip on every top', 'E2, the second lip', 'F, the fringe'],
    [
        ['the Dry Baray', '`bc-tile-baray-blocks`', '`kit-bc-baray`', 'small laterite blocks, earth in the joints', 'baked clay clods bound with grass roots', 'a red earth cart road, wheel ruts, a dry grass edge', "the bed: a crust of cracked clay plates, dry grass, lotus stalks, snail shells", 'none'],
        ['the Long Causeway', '`bc-tile-cause-blocks`', '`kit-bc-cause`', 'square sandstone blocks, a few water-stained', 'big worn edge stones', 'worn paving with a moulded kerb, dry grass, lichen rings', 'the mud flat: olive mud and silt, lotus leaves and buds, reed shoots', 'corbel stone ends, stone teeth, dry weed, a wasp nest'],
        ['the Carved Gallery', '`bc-tile-gallery-blocks`', '`kit-bc-gallery`', 'long thin sandstone courses', 'one plain rounded moulding, lichen', 'paving slabs with a rounded front, stone dust, fresh chips', 'none', 'none'],
        ['the Numbering Yard', '`bc-tile-yard-blocks`', '`kit-bc-yard`', 'sorted dressed blocks, one white dot each', 'bigger fresh-cut blocks dusted with sand', 'the dusty tops of the sorted blocks, shavings, chips', 'the floor: raked sand and sawdust, a duckboard walk', 'none'],
        ['the Fallen Heart', '`bc-tile-heap-blocks`', '`kit-bc-heap`', 'small tumbled blocks packed tight, earth, leaves', 'big mossy blocks gripped by a fig root', 'worn level block tops, dry leaves, moss, small ferns', 'none', 'block corners, fig roots, root threads, moss beards, a creeper'],
        ['the Sanctuary of the Sun', '`bc-tile-sanct-blocks`', '`kit-bc-sanct`', 'pale honey-grey blocks', 'two plain stepped mouldings', 'pale paving slabs over a row of lotus petals, cream petals', 'none', 'none'],
    ],
)

KIT_ATLAS = table(
    ['Atlas row', 'Cells', 'From the block sheet'],
    [
        ['0', '`top` × 8', "A's top-middle cell and the four top middles of B, under E's lip; more from the `-b` sheet"],
        ['1', '`fill` × 8', "A's centre cell, the same cell wrapped by half a cell each way, and the `-b` sheet's"],
        ['2', '`deep` × 8', "the `fill` row shaded by the kit's `depthShade`"],
        ['3', '`capL`, `capR`', "A's top-left and top-right corners under E's rounded ends"],
        ['3', '`faceL` × 2, `faceR` × 2', "A's left-middle and right-middle cells; the middles of B's outer left and right sides"],
        ['3', '`innerL`, `innerR`', "the two cells of B's bottom wall under its hole: a top with the border curving up into the wall beside it, at the left and at the right"],
        ['4', '`under` × 6, `underL`, `underR`', "A's bottom-middle cell, the four bottom middles of B and the two cells of B's top wall over its hole; A's bottom-left and bottom-right corners"],
        ['5', '`hang` × 8', 'F cut in eight (the Long Causeway, the Fallen Heart); clear in the other four kits'],
        ['6', '`half` × 4', "C's three cells and D, each with its middle eight rows taken out so the top border meets the bottom border, in the top half of the cell"],
        ['6', '`ledgeL`, `ledgeM` × 2, `ledgeR`', "C's left end, C's middle and the `-b` sheet's middle, C's right end, under E's lip"],
        ['7', '`back` × 8', "no kit of Banteay Chhmar has a back-wall job of cells: the `fill` row at twice the `depthShade`, for the inside of the culvert cave, the dried channel, the sunken bay, the sieve pit and the propped passage. The gallery's back wall is not cells: it is the plates `bc-wall-army`, `bc-wall-boats` and `bc-wall-daily`, laid behind the plinth as the zone's back textures"],
    ],
)

KITS = (
    '''
## Tile kits: one block painting, cut 3 × 3

The first list painted each zone's ground as up to ten separate jobs (a top strip, end caps, a
fill, an underside, steps, ledges, faces). Separate paintings never agree: colour, value, stone
size and light drift from cell to cell, their ends are hard and square, and the map reads patched.
Now each zone's ground is **one painting**, `bc-tile-<zone>-blocks` (with a second seed, `-b`): a
single rounded block of the ground that is cut into a 3 × 3 grid (corner, edge, corner / edge,
centre, edge / corner, edge, corner), the way a hand-made tileset is built. Every cell then shares
one palette, one light and one stone size, and the rounded border makes every join clean.

A block sheet is 16:9 on magenta, in its zone's light sentence and its zone's palette, and holds
these pieces, set apart, painted together:
'''
    + '\n' + KIT_PIECES + '\n' +
    '''
**The frame's wall lands on the 16 w grid only at 96 × 96 w.** A wall one third of the frame's
width is 21⅓ w thick at 64 w and 26⅔ w at 80 w; only at 96 w is it 32 w, two cells, round a hole
of two cells by two. (At 48 w the wall is one cell, but so is the hole, and both of its lower
corners fall in one cell, which gives no inside corner.) So the prompts ask for the frame **twice
as wide as the block**: scaled to 96 w it is then at the block's own scale, with A's size of stone
and A's thickness of border. A frame that comes at the block's own size is still cut at 96 w, but
its stones are then twice A's: take the other seed's frame, or build the two inside-corner cells
from A (its top-middle cell with the border of its left-middle or right-middle cell laid up one
side).

What each zone's sheet holds:
'''
    + '\n' + KIT_SHEETS + '\n' +
    '''
No prompt asks for a grid, numbers, tile lines or labels: a picture model draws them. The cutter
finds the grid. No block sheet calls the edge of a piece its rim: that word is the light's.

**The cutter** is code for later; nothing here has been run. What it does:

1. `purekey` the magenta, the hole of B with it, then find each piece's bounding box. The square
   with a hole is B, the solid square is A, the piece three times as wide as tall is C and the
   smallest square is D. Of the long strips, the ones with a level underside and rounded ends are
   E and, under it, E2; the one with a level top and a ragged underside is F.
2. Quantize the **whole sheet** to one palette of about 24 colours before anything is cut, so
   every cell of the kit shares it. A `-b` sheet that gives variants is mapped onto the first
   sheet's palette, not quantized on its own.
3. Scale each piece to its size in the table: a smooth downscale to twice that size, then
   nearest-neighbour to the size itself, so the pixels stay hard. Measure B against A first: if it
   is not about twice as wide, see the note on the frame above.
4. Cut every piece on a 16 w grid: nine cells of A, thirty-two of B round its four empty ones,
   three of C, one of D.
5. Make the centre cell and every edge-middle cell tile: wrap each by half a cell and heal the
   seam that lands in its middle, sideways for a top or bottom edge, up and down for a side edge,
   both ways for the centre. E, E2 and F are cut into 16 w lengths that wrap sideways the same
   way.
6. Lay E's lip over the top-row cells and the two top corners, its walk line on the cell's first
   full row. Keep E's two rounded ends: the left one closes `capL` and the right one `capR`, and
   they close the lip where it meets a rising wall at `innerL` and `innerR`.
7. Write the cells into the 128 × 128 w kit atlas, eight cells to a row, in the rows that
   `apps/web/games/steel-and-dust/src/render/tiles/tile-cells.js` names:
'''
    + '\n' + KIT_ATLAS + '\n' +
    '''
Variants come from every straight run on the sheet (A's edge middles, B's four outer runs and the
four sides of its hole, the length of E and F) and from the `-b` seed: when both seeds come well,
the better one is the kit and the other gives its second looks. **No engine change is needed: the
atlas layout stays as `tile-cells.js` has it**, and the terrain drawer reads a block-sheet kit as
it reads any other.

**The second lips.** A zone names one kit, and an atlas has one `top` row. Three zones have
another ground on their low floor: the baray's bed, the causeway's mud flat, the yard's sand.
Each is E2 on its zone's own sheet, so it shares that sheet's palette, light and stone. The
cutter lays E2 over a copy of A's top-middle cell exactly as it lays E, and writes the result
beside the atlas as dressing: runs of 48 and 96 w and the two rounded ends
(`dress/bc-baray-bed-96.png` and so on). The zone sets them by hand along its low floor with
`anchor: 'left'` and a `sink` of 16, so each lies in the top course and covers the kit's own top
cells whole. That is the `dress` list every tile zone has, so this needs no engine change either.
Under a second lip the kit's own border and fill show: the bed is a clay crust on the bank's
laterite, the mud lies on the causeway's footing stones, the sand on stored blocks.

What has no cell in the atlas is kept as a small piece of its own beside it, set by hand like any
dressing: D, the lone block; and the two cells of B's top wall over its hole with their corners,
for where the roof of the culvert cave or of the propped passage meets a wall.

What the first list's cell jobs gave that the block sheets do not:

- **Steps.** A jumped step is the kit's own `capL` over `faceL`; a walked flight of 8 w steps
  (down to the bed, off the dike, up onto the causeway, the water stair) is the `half` cells. The
  gallery's fallen bay and fallen vault were heaps of roof blocks: they are plain jumped steps of
  the plinth now, and the fallen blocks are told by `bc-tile-gallery-dress` and
  `bc-gallery-front`. The yard's plank ramp is gone; it was on no map.
- **Floating pieces.** The slab hung from the gantry and the heap's loot shelves are their kits'
  `ledge` cells; the slab's ropes are lines in code, and the heap's fringe hangs under its shelf.
- **Faces and piers.** A free pier is a `faceL` beside a `faceR`, tiled upward. The causeway's
  piers and corbel arches (`bc-tile-cause-piers`), the outlet's posts and culvert
  (`bc-tile-bank-arches`), the gallery's pillars (`bc-tile-gallery-pillars`) and the heap's
  propped doorway (`bc-tile-heap-arches`) keep their paintings: they are landmarks, and each names
  its zone's palette.
- **The five fills** (clay, laterite, sandstone, earth, rubble), of which the sandstone served
  three zones, are gone: each kit's fill is its own block's centre. The bands that hide the joins
  of the two rides are fill cells of the kit at each end.
- **Ends that told a story** (the crumbling side of the channel, the stepped laterite lining, the
  broken span with its corbel stones in the air, the torn plinth, the stepped end of a sorted
  row, the root-held overhang) are rounded corners now; the story is told by the dressing sheets,
  the near layers and the landmarks.
- **The undercut of the east bank** has no fringe: the Dry Baray's sheet already holds two lips,
  and its one overhang, the roof of the culvert cave, shows the block's own rounded underside.
- **The causeway's water-stain line** ran along its lowest course. A fill that repeats cannot hold
  one line, so the stain is a few stained blocks in the fill, and stays a line on the piers.

**What does not fit a block.** The Moat has no ground: it is the war boat's deck on
`bc-moat-plane`, and has no kit. The causeway's deck over the mud flat is a `tile` platform: C's
`ledge` cells under E's paving with F hanging below, and `bc-tile-cause-piers` behind it. The
cutting stage, the scaffold, the spans and every boat and cart are sprites and were never tile
kits. The yard's blank cloth tags are in its dressing sheet only: a tag on every block of a fill
that repeats would not read at 16 w.
'''
)

THINGS = table(
    ['Thing', 'States', 'Zones', 'Hides a raider', 'What it does'],
    [
        ['upturned fishing boat, straw rick, loaded cart (`bc-hide-baray`)', '1', 'the Dry Baray, one a wave', 'the boat and the cart', 'the rick is only a rick: not every obstacle hides one'],
        ['fallen serpent rail, stone sledge, plank stack (`bc-hide-cause`)', '1', 'the Long Causeway', 'the rail and the sledge on the flat', 'the plank stack is cover from the slinger on the pier'],
        ['great crate, fallen pediment, sawing trestle (`bc-hide-gallery`)', '1', 'the Carved Gallery', 'the pediment and the crate', 'the trestle narrows the lane in front of the winch'],
        ['block stack, sand heap, tarped store (`bc-hide-yard`)', '1', 'the Numbering Yard', 'the sand heap and the store', 'the block stack is cover from the slinger on the hung slab'],
        ['root-bound block, fallen lintel, tool chest (`bc-hide-heap`)', '1', 'the Fallen Heart', 'the block and the chest', 'the lintel is low cover in the last fight'],
        ['a carved panel (`bc-relief-step`)', '4', 'the Carved Gallery, the Fallen Heart', 'a stone soldier', 'he steps out and leaves a hollow; beaten, he goes back in and the panel is whole'],
        ['gong pedestals (`bc-sanct-props`)', '1', 'the Sanctuary of the Sun', 'no', "high ground against the floor sweep; the gong on each is struck to make Reahu let go of the sun"],
        ['crate, water jar (`bc-breakables-crates`)', '2', 'every zone', 'no', 'loot or nothing'],
        ['sawhorse, tool chest (`bc-breakables-tools`)', '2', 'the Long Causeway, the Carved Gallery, the Numbering Yard', 'no', 'food or treasure'],
        ['tarp shelter, lamp tripod (`bc-breakables-camp`)', '2', 'the raider camps', 'no', 'a lit lamp that is broken leaves a patch of fire for three seconds'],
        ['bamboo barricade (`bc-barricade-break`)', '3', 'the ford of the Dry Baray, the water stair of the Long Causeway', '—', 'closes wave 3; broken to reach the crossing'],
        ['rope winch (`bc-winch-break`)', '3', 'the Carved Gallery', '—', "closes wave 3; broken, the raiders' frame falls from the many-armed panel"],
        ['the plank of the spans (`bc-spans`)', '3', 'the Long Causeway, over the first break', 'no', 'sags and falls a moment after it is stood on'],
        ['the middle cart (`bc-cart-train`)', '2', 'the ford', 'no', 'tips back under a fighter who stands on its tail'],
        ['the swinging block (`bc-gantry`)', '1', 'the Numbering Yard, wave 3', 'no', 'crosses the lane on a beat; it knocks down raiders too'],
    ],
)

TAIL = (
    '''
## The second seeds

{twin_table}

`bc-door-end-sun` is a third picture of the door, with daylight in its doorway, on a seed of its
own.

## The rides and crossings: what each must do
'''
    + '\n' + CROSSINGS + '\n' +
    '''
### The war boat

The Moat is a `lake` of the Tonle Sap kind, two screens of water, crossed on one boat whose deck
is 128 w long and level with the quay.

- The boat is the carving of `bc-warboat-relief`, set in the middle register of `bc-wall-boats`
  across the water. When the barricade at the water stair is broken its panel plays its three
  states, and the boat rows over to the quay with `bc-warboat-oars` dipping in front of its hull.
- Half way over, a second boat of the same fleet (the same sprite turned round, as the raiders'
  boat from the right is) comes alongside with a wave of stone soldiers, who step down onto the
  deck: the engine's `boatIn`. Beaten, each of them walks back onto his own boat and is the flat
  carving of a rower along its side again.
- Nobody falls through the deck and nothing of the boat breaks. A fighter knocked off it goes
  into the moat with a `bc-fx-splash` column, as off any boat.
- At the water gate the heroes step off, the boat backs away and goes into its panel: the three
  states played backward, and the wall is whole.

### The two rides

Both are one screen wide. A `9:16` plate at 0.5 is 384 × 684 w.
'''
    + '\n' + RIDES + '\n' +
    '''
- **Today both go straight.** The engine's rides scroll up or down. Until a ride can run on a
  slant, the rope-way is `exit: fall` with `bc-ropeway-cradle` drawn under the heroes and
  `bc-shaft-wall` scrolling up past it, and the incline is a plain `exit: lift` with
  `bc-incline-truck` as its art and `bc-shaft-heap` scrolling down.
- **Built as meant, both slant.** The rope-way comes down 216 w while it crosses 432 w: the screen
  scrolls right and down at once, the cradle hangs from a rope that is a line in code through its
  two wheels, and the yard's own layers are the view. The incline climbs 216 w over 432 w along
  joined lengths of `bc-incline-ramp`, its counterweight coming down beside it.
- **The light changes on the way.** Down the rope-way the tint goes from the gallery's pewter to
  the yard's steel-grey, the sun (`bc-fx-sun`) goes from its half frame to its three-quarter
  frame, and the first lamps are lit below. Up the incline it goes to blue-pewter with a bronze
  rim, the planets of `bc-fx-stars` come out and the first fireflies rise.
- A plate's top and bottom rows will not match the next picture's. Hide each join behind a band
  of the fill cells of the kit it meets there.
- Both rides are show only, as every lift of the game is: they start at their lever
  (`bc-ride-gear`) when the zone is clear and every hero stands on them, and nobody is hurt on
  them.

## Terrain: each zone has its own ground

The maps with real heights are in `plan.md`. The shapes are the game's own
(`src/data/missions/ground-shapes.js`) and the tile terrain drawer of Ta Prohm, Preah Vihear and
Bokor: a zone names its kit (`tiles: 'bc-baray'` and so on), gives its `ground` as columns and
heights, its `platforms` with `kind: 'tile'`, its `blocks` overhead and its `moats` (here always
`'pool'`: the water is seen). A fighter walks up a step of 8 w or less and jumps a taller one, up
to 32 w; a gap he must jump is 32 w.
'''
    + '\n' + TERRAIN + '\n' +
    '''
Every fight is on a flat run of seven blocks (112 w) or more. Height is for flavour, loot, short
cuts and the raiders' perches, never a wall in the middle of a fight. Nothing stood on is higher
than +96, and no floor is lower than −16.
'''
    + KITS +
    '''
## Where each obstacle and breakable goes
'''
    + '\n' + THINGS + '\n' +
    '''
A myna (`bc-life-myna`) stands on every obstacle that hides a raider, and on the top of every
panel that is about to wake, and flies off half a second before: the tell. Never broken, never
stood on and never woken: the face towers, the many-armed panel, every length of the relief wall,
the serpent rails, the sanctuary and its lintel, the spirit houses, the offerings, the village and
everything in it.

## Left to code, not to a second run

- **The eclipse.** One sun, `bc-fx-sun`, drawn additive in the upper left of every sky: frame 1
  at the start of the Dry Baray, frame 2 from its village on, frame 3 on the Long Causeway and the
  Moat, frame 4 in the Carved Gallery, frame 5 in the Numbering Yard, frame 6 on the Fallen Heart,
  frames 7 and 8 in the boss fight, then `bc-fx-corona` at the swallow. The five sky plates
  cross-fade under it. Everything keyed is tinted to its zone's light, never below half
  brightness: the tint cools and thins, it does not darken.
- **What the falling light does.** `bc-fx-crescents` fades from its round sheet to its crescent
  sheet through the Carved Gallery. Lamps (`bc-lamps`) go from their dark state to their lit one
  as the hero passes them from the Numbering Yard on, each with a disc of `bc-fx-light`. The
  planets of `bc-fx-stars` show from the Yard, the stars on the Fallen Heart. Egrets fly home, the
  sleeping row of `bc-life-birds` sits on the scaffold, bats and `bc-fx-fireflies` come out.
  `bc-fx-shadow-bands` crosses the ground before totality. `bc-fx-reahu-far` grows round the sun
  from the Yard on.
- **The wall that wakes.** A wave marked for it names its panels: at each, `bc-fx-wake` runs its
  seam and a trickle of dust falls, the myna flies, `bc-relief-step` plays frames 1 to 3 and the
  soldier is in the fight, with frame 4 left on the wall. Beaten, he walks to his panel and the
  frames play backward. This is the `wakeIn` ambush proposed for Banteay Srei's guardians. Until
  it is in the game it is Bokor's `hideIn`, with the panel as the cover and the dust as the tell.
- **The Stone Drummer.** While he beats (`bc-fx-ring` arcs from his drum), one more soldier wakes
  every few seconds, up to the wave's count. One blow sends him back into the wall.
- **The cart that tips.** The middle cart of `bc-cart-train` swaps to its tipped state under a
  fighter who stands on its tail, and rights itself when he steps off. Until a platform can tilt
  it is a plank that falls and comes back.
- **The war boat, the two rides and the bridge of shields** (see above). The shields rise one
  after another, left to right, each soldier playing `bc-shield-kneel`; each stands on a stump of
  `bc-basin-pillars` with `bc-water-front` at his waist.
- **The moat.** `bc-moat-plane` is cut into three bands that scroll at 0.12, 0.25 and 0.45; every
  far, middle and near piece that stands in it is mirrored under its own foot at 0.35 and broken
  by a 1 w sideways ripple. `bc-fx-glints` lies on each band and is turned down zone by zone.
- **The swinging block.** `bc-gantry`'s block on a rope that is a line in code: the engine's
  `hammers`, on a beat.
- **The raiders' frame.** `bc-cut-frame` stands over `bc-wall-lokesvara` until `bc-winch-break`
  reaches its last state; then its fallen state lies at the wall's foot and the panel is free.
- **Hiding.** Bokor's `hideIn`, with the myna as the tell.
- **Reahu.** Three parts with their own health (the head and two hands), his moves, the gongs
  that make him let go, the light that drops a step at each bite and rises a step at each gong,
  totality at the swallow (`bc-sky-totality`, `bc-fx-corona`, `bc-fx-horizon`, all of
  `bc-fx-stars`), and the sun coming out (`bc-fx-sun` played backward, `bc-fx-rays`,
  `bc-sky-sun`). See `plan.md`. Until that is built he is a floating boss body (`djinn` or
  `khleng`) with the `pharaoh`'s Curse of the Sun, the two gongs in place of its jars, and the
  dimming is two fixed zone washes that clear when he falls.
- **The end.** When he is beaten the tint of the arena comes off (it was painted in full sun),
  the lamps go pale, the fireflies go out, `bc-life-birds` fly up, every stone soldier still out
  walks home to his panel, and `bc-fx-ring` comes up from the village far below.
- **No numbers.** Nothing in the yard is numbered in the paintings. If the yard should read as
  numbered, code stamps one or two pixel digits on the blank tags.
- **Ropes.** The rope-way's rope, the incline's haul rope, the hung slab's and the scaffold's
  ropes and the lanterns' cords run on to the screen's edge as lines in the colour of the sprite.
'''
)
