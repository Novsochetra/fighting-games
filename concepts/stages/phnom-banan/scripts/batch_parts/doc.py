# the words of prompts.md round its tables; make_batch.py fills in the counts and the tables
HEAD = '''# Phnom Banan, round 1: the whole stage

{jobs} Krea jobs in `scripts/batch1.json` (names `pb-…`, seeds between 26001 and {last}), in order
from low risk to high risk inside each part, to run as one batch in one pod session: there is no
test run and no later round. The {twins} riskiest prompts are in it twice, the second time as a
`-b` job on a seed of its own, so the better of the two is picked without going back to the pod.

They cover every zone of `plan.md` back to front (sky, far, middle, near, play plane, foreground),
a tile kit of its own for every ground (one painting of a rounded block of that ground that is cut
3 × 3, with the lip for its tops and the fringe for its undersides; its landmarks; a sheet of
small dressing), the made things that carry the hero from one ground to the next (the bamboo
bridge, the cliff walkway, the cave floor that breaks, the counterweight hoist), the stair's naga
balustrade and its guardians, the river and the cave pools as their own layers, the bat stream as
four keyed layers, the hiding obstacles, things to break, light, dust, smoke and wind on black,
things that are alive, loot, three new raiders, the boss's reference pictures, the end door, and
one mock screen per zone. All of it is our own design: the towers and the stair are painted with
the real character of their kind and age (sandstone towers with lotus-bud tops, laterite steps
between naga balustrades) and named in no prompt; no character, vehicle, logo or picture of
another game is asked for.

No job uses `init`. `scripts/make_batch.py` wrote both `scripts/batch1.json` and this file from
`scripts/batch_parts/`: change a prompt there and run `python3 scripts/make_batch.py` again, so
the two never drift apart.

```bash
python3 concepts/runpod/comfy_pod.py up        # prints the pod's COMFY_URL when it is ready
cd concepts/stages/phnom-banan
export COMFY_URL=https://<pod>-8188.proxy.runpod.net
export COMFY_PASSWORD=$(cat ../../runpod/.comfy-password)
python3 scripts/gen.py scripts/batch1.json
python3 scripts/fetch.py scripts/batch1.json
python3 ../../runpod/comfy_pod.py down         # the pod bills until this runs
```

At about 13 s a painting on the pod, the batch takes about 35 minutes. Paintings land in
`~/ComfyUI-Shared/output/phnom-banan/`. Nothing has been run.

Always set `COMFY_URL`: without it `gen.py` queues on the local ComfyUI, which is not to be used.
`scripts/gen.py`, `scripts/fetch.py` and `scripts/template.json` are Bokor's, with the output
folder changed to `phnom-banan` and nothing else.

**Seeds.** Mission 26 has the range 26001–26999. Every job's seed is written down by its name in
`scripts/batch_parts/seeds.py`, and no seed comes twice. The first list ran 26001–26176 in batch
order, and a job from it keeps the seed it had. The 36 seeds of the cell paintings that the block
sheets replaced are not used again. The twelve block sheets took the next free seeds, 26177–26188,
one each; a new job takes the next seed after the highest in the file.

## Rules in every prompt

- **Flat from the side, no tops.** The game's camera looks straight at the side of everything.
  "Straight side view" alone lets the painter turn a crate or a raft until its top shows, so
  `make_batch.py` passes every prompt through `../flat_view.py`, which adds "flat with no
  perspective, only the front faces are visible and the top surfaces are not visible" to each prop,
  vehicle and deck, and "flat with no perspective" to each building and background piece. The doors
  and the boss stay a little turned on purpose. A painting that shows a top or a second side is
  rejected.
- **A zone's ground comes from its one block sheet only** (`pb-tile-<zone>-blocks`); no other job
  paints a piece of walkable ground. What else is walked on is a made thing or a landmark with a
  prompt of its own (the stair's flights, the palm trunk, the root bridge, the rock bridge, the
  diggers' boardwalk and walkway, the span that drops, a boat, a raft, a platform), never a top,
  an end, a face, a fill or a step of the ground. See "Tile kits: one block painting, cut 3 × 3".
- **One palette a zone, said word for word.** The block sheet and every other job that is built
  into its zone's ground or is of its stone names the same palette, and with it the zone's
  deepest shade: each zone's dressing sheet; the bridge's stage, heads and falling span; the
  stair's flights, the naga rail, its heads and the lions, the root bridge's blocks and the
  rockfall's steps; the cave mouth, the rock bridge, the shrine, the pool rims, the hollow floor
  and the falling stalactites; the boardwalk, the roost's rock and the stumps; the fire bowls
  and the cover blocks. The palettes:
  - the Riverbank: "ochre-brown clay, tan, pale sand, grey river cobble and dry gold-green grass,
    the deepest shade a deep olive-green and not black",
  - the Sangker Bridge: "golden-tan bamboo, weathered silver-grey bamboo, pale straw-gold and dark
    tan rope, the deepest shade a deep olive-brown and not black",
  - the Naga Stair: "dark rust-brown laterite, deep orange-ochre, grey-buff sandstone, pale grey
    lichen and dry olive moss, the deepest shade a deep blue-green and not black",
  - the Shrine Cave: "pale cream-grey limestone, cream flowstone, ochre and rust-orange stain and
    pale teal, the deepest shade a deep teal-grey and not black",
  - the Deep: "dark grey-brown rock, pale ochre guano, pale mineral grey and warm umber, the
    deepest shade a deep umber-brown and not black",
  - the Five Towers: "grey-buff sandstone, dark rust-brown laterite, bright amber on the left
    edges and slate-blue, the deepest shade a deep blue-teal and not black".

  Neighbours differ on purpose: clay and sand, then bamboo, then red laterite, then pale
  limestone, then dark rock under guano, then sandstone over laterite under amber. A thing of
  another stuff (the sandstone naga on the laterite stair, the timber boardwalk beside the rock)
  takes those colours only where it shares them: the lions and the fire bowls say "made to stand
  on ground painted in" the palette, and the naga rails and heads and the boardwalk, which got
  that ground painted under them, say "… in the colours" of it instead. The dressing sheets say "in the
  colours" of it too, and that each item stands alone on the magenta with nothing under it. Every
  other keyed sheet says "the deepest shade a deep blue-green and not black".
- **Paint it lit, and say from where.** The light comes from the **left** in every picture: the
  sun goes down behind the hero, over the plain he came from. It starts high and clear and ends
  low and amber. Every prompt has one of these, word for word, or the same light said for its own
  kind of picture (a rim on a front layer, "on each" on a sheet of small things):
  - the Riverbank and the Sangker Bridge: "warm clear afternoon sunlight from the upper left with
    soft olive-green shadows on the right sides and undersides",
  - the Naga Stair and the cliff path: "low rich late-afternoon gold sunlight from the left with a
    warm gold edge on the left sides and long cool blue-green shadows on the right sides and
    undersides",
  - the Shrine Cave: "cool pale blue-green daylight falling in from the upper left with deep
    teal-grey shadows on the right sides and undersides, mid-bright and not dark",
  - the Deep and the hoist's shaft: "faint cool slate-blue light from the upper left with warm
    umber-brown shadows on the right sides and undersides, mid-bright and not dark",
  - the Five Towers: "the last low amber light of evening from the left under a deep blue-teal
    sky, a thin bright amber rim on the left edges and deep blue-teal shadows on the right sides
    and undersides, mid-bright and not dark",
  - on a keyed sheet of the Shrine Cave or the Five Towers, and on the end door, the sky and the
    falling daylight got painted round the pieces, so these say only how each is lit: "cool pale
    blue-green light from the upper left on each piece with deep teal-grey shadows on its right
    side and underside, mid-bright and not dark" and "the last low warm amber light of evening
    from the left on each shape, a thin bright amber rim on the left side of each shape and cool
    shadows on its right side and underside, mid-bright and not dark",
  - things used in every zone: "soft warm neutral daylight from the upper left with grey-green
    shadows on the right sides and undersides"; code tints them to the zone.

  Sheets that are light itself say so instead (`pb-fx-flame`, `pb-fx-light`, `pb-fx-sunrays`,
  `pb-fx-glints`, `pb-fx-motes`, `pb-fx-caustics`, `pb-fx-boss-light`).
- **An evening with no red and no violet.** The summit's pictures name their colours: "amber,
  gold, cream, blue-green, blue-teal and slate-blue only, no red, no orange-pink, no violet". "No
  pink, no purple" is in all {jobs} prompts. No prompt says "night", "dusk" or "sunset", and none
  calls its light dark: the evening is "the last low amber light of evening … mid-bright and not
  dark".
- **No black areas.** Shade is deep blue-green, teal-grey or umber. The two caves are "mid-bright
  all over"; the dark of the caves and of the bat stream is laid on in code, where lamps and
  fires can cut rounds out of it. Doorways and passages show "warm shadowed grey-brown and not
  black" (the end door's alone is "almost black", as the door rule asks). Bats, buffalo and the
  myna are "not pure black".
- **Bats are never pink.** Every keyed prompt that draws a bat says "dark slate-brown fur and
  warm umber wing skin, not pure black and never pink": a bat's ears and wing skin drift to pink,
  and pink on a magenta ground is keyed away with it. The far ribbon's bats are only "deep
  slate-brown and blue-grey specks, not pure black". In the band, the front bats and the flurry
  all fly one way: "every bat flying to the left with its head to the left".
- **Rust-brown, never pink.** Laterite is "dark rust-brown and deep orange-ochre, never pink and
  never rose" in every keyed prompt that paints it lit.
- **Two waters, each one colour.** The river is "slow opaque green-brown river water with pale
  gold glints", and its two pictures say "no blue"; the cave pools are "still clear pale teal
  cave water". **Paint it dry:** near layers, set pieces and obstacles are "standing dry with no
  water painted round its foot", a block sheet has "no water painted round any piece", and boats
  and rafts are "cut off flat along its waterline at the bottom with no water painted". The
  water is five pictures of its own (`pb-river-…`, `pb-pool-…`, `pb-fx-water`).
- **No fog, mist, smoke, glow, halo, dust or light shaft in a plate or on a sprite.** They are
  ten pictures on flat black, drawn additive (`lighter`) in code. A lit lamp, candle or fire
  on a keyed sheet shows its flame "bright" with "no halo painted round" it. Only the two cards and the six
  mocks may show light shafts, smoke and the stream painted in.
- **Body only.** The hoist, its counterweight, the raiders and the boss say "no water, no smoke,
  no dust, no mist, no glow … nothing touching the edges of the picture". The Bat Mother says "no
  fangs showing, no wounds, no flames, no aura, no halo, no crown, no weapon"; her wings are
  "solid and not see-through".
- **Real towers and a real stair, and everything else our own.** The towers are "an ancient Khmer
  sandstone temple tower of the eleventh century … one tall narrow doorway in a plain frame under
  a lintel carved with leaf scrolls, a stepped roof of four shrinking tiers and a rounded
  lotus-bud top stone", five in a row with the middle one tallest. The stair is laterite steps
  between "a Khmer naga balustrade of weathered grey-buff sandstone". No prompt names the place.
  Everything the raiders built (the toll bar, the walkway, the boardwalks, the hoist, the camps)
  is our own design, and so is the bamboo bridge.
- **Nothing holy is hit or stood on.** The spirit houses, the naga balustrade and its heads, the
  guardian lions, the dripping-water shrine, the bell pavilion and the towers stand behind the
  fight and never break. The shrine holds "a plain round stone basin on a plain square stone
  pedestal … no statue, no idol". Carving is "only leaf scrolls and lotus petals", with "no
  figures and no faces". A naga is "a serpent only, no human figures, no human faces, no gods",
  painted "calm and whole and unbroken", with "no fangs, no tongues"; the lions have "a closed
  mouth".
- **No skulls, no bones, no blood. No flags, banners, signs or letters.** Cloth is plain: tarps,
  sacks, a checkered krama. Sacks, crates, the gong and the bells say "no labels and no letters".
  Boat bows are "plain … with no face and no eyes painted". Nobody is in the pilgrims' and
  sellers' pictures: they went down to the village before the mission starts.
- **Nothing woven, meshed or see-through.** The hoist is an open deck with "no mesh, no cage";
  bamboo is "thick poles with wide gaps and no fine lattice"; the walkway has "one single thick
  hand rope … on short thick bamboo posts spaced far apart … no net"; fish baskets and trays are
  "solid … with no see-through weaving"; the tub's bridle is "three thick ropes with wide gaps
  and no net"; the counterweight's timbers are "close together with no gaps to see through".
- **No ladders.** Stairs are "solid with no open gaps between the treads"; the bridge's block
  sheet, the boardwalk and the hoist's guide posts say "no rungs".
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
of the tile kit is 16 w; one step of the stair is 8 w tall and 16 w deep.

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

`pb-door-end-wall` is a third picture of the door, with a length of carved wall, on a seed of its
own.

## The bat stream: four keyed pictures, and a dark and a push in code

The stream has one number in code, its strength from 0 to 1, and everything is drawn and done from
that number. It is keyed, not additive: bats are dark, and a dark thing cannot be added.

| Layer | Art | Parallax | What it does as the strength rises |
| ----- | --- | -------- | ---------------------------------- |
| the ribbon in the sky | `pb-stream-far` | 0.1, drifting left | always there from the top of the hoist ride on; thicker (a second copy) above 0.5 |
| behind the fight | `pb-stream-band` | 0.45 | fades in from 0.2; scrolls left at 2 w a tick |
| in the play plane | `pb-stream-band`, a second copy | 1.0 behind the fighters, 1.15 in front of them | from 0.5; scrolls left at 3 w a tick; never drawn inside a fire's round |
| nearest the camera | `pb-stream-front` | 1.3 | from 0.7: single big bats cross at 5 w a tick |
| the dark | a wash toward `#14242c` over the whole screen | — | alpha up to 0.62 at full strength; every lit fire bowl, lamp and torch cuts its `pb-fx-light` disc out of it |
| the push | `pb-fx-gust`, `pb-life-leaves` | 1.0 and 1.2 | streaks and leaves cross to the left; fighters in the open are pushed left |
| eyes | `pb-fx-boss-light` (the eye pairs) | 1.0 | the Bat Mother's two amber eyes show where she is in the dark |

- **It is told before it comes.** Single bats of `pb-life-bats` cross first; every flame leans to
  the left (the blown frame of `pb-fx-flame`); `pb-fx-gust` fades in for a second; then the band.
- **Fire is shelter.** Inside the round of a lit fire bowl (40 w each way) there is no dark and
  no push: the stream parts round it. The same holds for a campfire or a torch in the Deep, with
  a smaller round, and for a hero who carries the loot torch.
- **A flurry** (the Deep, the hoist ride, the boss's call) is the same thing for two or three
  seconds with `pb-stream-flurry` in place of the band and a dark of 0.35.
- **The push never takes the floor away.** It is a walk-speed push to the left, no stronger than
  Preah Vihear's wind: it costs ground, not health, and no ledge of the boss arena or the Deep's
  wave floors lies downwind closer than four blocks.

## The ride: what the pictures must do

| Ride | Built on | From the bottom up | Height | At about |
| ---- | -------- | ------------------ | ------ | -------- |
| Counterweight hoist | the engine's `lift` exit with new art (`pbHoist`) | the Deep's camp (216 w), the Deep kit's `fill` cells (160 w), `pb-shaft-chimney` (684 w: guano-streaked rock, pale limestone with the lit cell, the roots, the platform's foundation), the summit kit's `fill` cells (130 w), the head of `pb-hoist-stations` | 1190 w: five and a half screens | 85 w a second for 14 s |

- **The hoist goes up through the hill.** The four bands of `pb-shaft-chimney` pass in turn; the
  lit cell is where raiders step onto the deck. The two guide posts (`pb-tile-hoist-rails`)
  scroll with the wall; the near one is drawn after the fighters, darkened 0.3, at 1.15.
- **The counterweight passes.** Half way up, `pb-counterweight` comes down the far side of the
  shaft at the wall's speed again, behind the fighters; the deck jolts and everyone staggers a
  step, as when Bokor's pylon arm passes.
- **The bats go up with it.** As the roots pass, a rising flurry (`pb-stream-flurry`, turned
  upright) pours up the shaft past the deck: a dark of 0.5 for three seconds with the deck's own
  lantern cutting a round out of it, and no push. This is the first time the dark is whole.
- At the top the wall is swapped for `pb-sky-dusk` behind the head frame, with `pb-stream-far`
  already crossing it.
- A plate's top and bottom rows will not match the next picture's. Hide each join behind a row of
  the Deep kit's `hang` cells, a band of roots, or the cell's floor.

## Terrain: each zone has its own ground

The maps with real heights are in `plan.md`. The shapes are the game's own
(`src/data/missions/ground-shapes.js`) and the tile terrain drawer of Ta Prohm, Preah Vihear and
Bokor: a zone names its kit (`tiles: 'pb-bank'` and so on), gives its `ground` as columns and
heights, its `platforms`, its `blocks` overhead and its `moats`. A fighter walks up a step of 8 w
or less and jumps a taller one, up to 32 w; he jumps a gap of 40 w.

| Zone | Kit | Ground made of | Heights used (w) | What makes it not flat |
| ---- | --- | -------------- | ---------------- | ---------------------- |
| The Riverbank | `pb-tile-bank-blocks` | banded river clay with cobbles and shells in a rim of clods and cobbles, dry grass on trodden sand on the lip | 0, +16, +32; creek at −16; trunk at +16; platforms at +48 and +64 | a creek mouth under a fallen palm trunk, a jumped bank, a walked flight, a fishing platform, the bridge's head |
| The Sangker Bridge | `pb-tile-bridge-blocks` | a split-bamboo deck on bundles of lashed poles, open underneath on pairs of poles, over the river; closed bays of upright poles for the piers | +32, +16; barge at 0; look-out at +64 | a span that sags and drops, a barge under it, a wide stage, two steps down to a low span, a pulled-down span crossed on a raft |
| The Naga Stair | `pb-tile-stair-blocks`; `pb-tile-stair-stairs` | small pitted laterite blocks in a rim of big worn ones, laterite paving over a sandstone kerb on the lip, the naga balustrade behind | 0, +32, +48, +64; hollow at 0; shelves at +64 and +80 | three walked flights, three landings, a torn gap under a root bridge with a hollow below, the walkway off the top |
| The Shrine Cave | `pb-tile-shrine-blocks`; `pb-tile-shrine-arch` | layered pale limestone in a rim of cream flowstone, a wet flowstone floor on the lip, under a roof of the same | +32, +16, 0; chasm at −16; rock bridge at +16; shelf at +48; the roof's underside at +96 | a roof with holes, rimstone terraces stepping down with a pool on each, a chasm pool under a natural rock bridge, a floor that breaks |
| The Deep | `pb-tile-deep-blocks`; `pb-tile-deep-walk` | layered dark rock in a rim of guano-streaked lumps, a guano crust on the lip, under a roof of the same; and the diggers' timber boardwalk on posts over an underground river | 0, +16, +32; raft and stumps at 0; hung decks at +16 and +64; the roof's underside at +96, at +64 over the passage | water under half the zone, a broken boardwalk crossed on a raft and stumps, two rock islands, a hung deck in a low passage |
| The Five Towers | `pb-tile-summit-blocks` | big laterite blocks in a rim of sandstone moulding, sandstone paving over a plinth edge of lotus petals on the lip | 0, +16; the Bat Mother's perches at +64 and +80 | the door's plinth, two cover blocks, three fire bowls, two cornice stubs out of the hero's reach |

Every fight is on a flat run of seven blocks (112 w) or more. Height is for flavour, loot, short
cuts and the raiders' perches, never a wall in the middle of a fight.

## Tile kits: one block painting, cut 3 × 3

The first list painted each zone's ground as three to eight separate jobs (a top strip, end caps,
a fill, an underside, steps, ledges, faces). Separate paintings never agree: colour, value, stone
size and light drift from cell to cell, their ends are hard and square, and the map reads patched.
Now each zone's ground is **one painting**, `pb-tile-<zone>-blocks` (with a second seed, `-b`): a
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

The Five Towers has nothing under its platform and so no F. No prompt asks for a grid, numbers,
tile lines or labels: a picture model draws them. The cutter finds the grid.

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
| 5 | `hang` × 8 | F cut in eight; clear in the Five Towers |
| 6 | `half` × 4 | C's three cells and D, each with its middle eight rows taken out so the top rim meets the bottom rim, in the top half of the cell |
| 6 | `ledgeL`, `ledgeM` × 2, `ledgeR` | C's left end, C's middle and the `-b` sheet's middle, C's right end, under E's lip |
| 7 | `back` × 8 | no kit of Phnom Banan has a back-wall job (the two caves' walls are the plates `pb-shrine-back` and `pb-deep-back`): the `fill` row at twice the `depthShade`, for the inside of the creek mouth, the stair's hollow and the chasm |

Variants come from every straight run on the sheet (A's edge middles, B's four runs, the length
of E and F) and from the `-b` seed: when both seeds come well, the better one is the kit and the
other gives its second looks. **No engine change is needed: the atlas layout stays as
`tile-cells.js` has it**, and the terrain drawer reads a block-sheet kit as it reads any other.

What has no cell in the atlas is kept as a small piece of its own beside it, set by hand like any
dressing: D, the lone block; and B's two upper inside corners, for where a cave's roof meets a
wall.

What the first list's cell jobs gave that the block sheets do not:

- **Steps.** A jumped step is the kit's own `capL` over `faceL`; a walked flight of 8 w steps is
  the `half` cells (the bank's flight to the bridge's head, the two steps down to the bridge's
  low span, the steps off the hoist's head). Only the Naga Stair's own flights keep a painting
  (`pb-tile-stair-stairs`, twice): they are the zone's landmark, and they name the stair's
  palette.
- **Rimstone terraces.** The Shrine Cave's steps between its halls are jumped blocks of its kit:
  the block's own flowstone rim is the bowl's lip, `pb-pool-rims` stands on each tread and the
  pool lies behind it.
- **Platforms on legs.** The bank's bamboo fishing platforms and the stair's fallen coping stones
  on their stumps are the bamboo stage and the sandstone slab of `pb-platforms`. The Shrine
  Cave's rock shelf is its kit's `ledge` cells.
- **Pillars, piers and posts.** A free rock pillar or a masonry pier is a `faceL` beside a
  `faceR`, tiled upward. The bamboo post and the timber post that two face sheets held are gone:
  a platform stands on the legs of its own sprite, and the boardwalk on its own posts.
- **Ceilings.** A cave's roof is a block overhead like any other: its underside is the kit's
  `under` cells with F's stalactites hanging from them. The three sleeping bats of the Deep's
  old ceiling strip are not painted on the fringe: bats come from `pb-deep-roost` and
  `pb-life-bats`, so none repeats along the roof.
- **The fills two zones shared** are gone: the laterite fill of the stair and the summit, and the
  limestone fill of the cliff and the Shrine Cave. Each zone's fill is its own block's centre.
  The cliff behind the walkway is the Shrine Cave kit's `fill` cells, tinted 0.3 toward
  `#d8cca0`; the foot of the hoist's shaft is the Deep kit's and its head the summit kit's.
- **Ends that told a story** (the undercut bank, the snapped span, the stair torn by fig roots,
  the stepped plinth corner) are rounded ends now; the story is told by the dressing sheets, the
  near layers, the root bridge and the hanging halves of `pb-bridge-span-break`.

**The Sangker Bridge is the one kit that is not solid ground**: a split-bamboo deck on trestles
with the river showing under it. Its sheet is the same six pieces in bamboo. A is a closed bay
(upright poles side by side in a rim of lashed pole bundles) for the piers a fighter climbs out
at and for the bridge's two abutments. B is the **open bay**: a bundle above and below and a pair
of poles at each side, round an opening of magenta. A span or the stage is laid as a block one
course tall, so it takes C's `ledge` cells under E's slats with F's baskets and gourds hanging
below; B's side runs are the legs, tiled down into the river as dressing under every second
block, and B's top run is a floor bundle with nothing under it. The braced pair of the first
list is not asked for: a slanting brace in every bay can come as a ladder.

**The Deep has two floors and one kit.** Its rock (the landing rock, the great island, the camp,
the roof) is the block sheet. Its other floor, the diggers' boardwalk, is not ground but a made
thing, like the walkway on the cliff: `pb-tile-deep-walk` (twice) is one strip of planks on a
beam and braced posts, laid as platforms over the river, and a length of it cut above the posts
and hung on two ropes drawn in code is each hung deck. It names the Deep's palette for its dust
and its shade and is folded onto the block sheet's 24 colours with the rest of the kit.

## The crossings: what carries the hero to the next ground

| From | To | The made thing | Kind | Art | In the engine |
| ---- | -- | -------------- | ---- | --- | ------------- |
| The Riverbank | The Naga Stair | the bamboo bridge over the Sangker | walked, and fought on | `pb-tile-bridge-blocks`, `pb-bridge-stage`, `pb-bridge-heads`, `pb-bridge-span-break`, `pb-boats`, `pb-bridge-far` | a zone of its own: ground with the bridge kit over a `pool` moat; one `crumble` span; boats as platforms |
| The Naga Stair | The Shrine Cave | the guano diggers' plank walkway along the cliff | walked | `pb-catwalk`, `pb-catwalk-ends`, `pb-cave-mouth`, the Shrine Cave kit's `fill` cells as the cliff | a run of platforms over an `air` moat on the road between the zones; `fallingPlanks` behind the hero |
| The Shrine Cave | The Deep | the hollow flowstone floor | a drop | `pb-floor-break` | the `fall` exit with new art |
| The Deep | The Five Towers | the diggers' counterweight hoist up the chimney | a ride, upward | `pb-hoist`, `pb-counterweight`, `pb-shaft-chimney`, `pb-tile-hoist-rails`, `pb-hoist-gear`, `pb-hoist-stations` | the `lift` exit with new art |

Inside the zones, smaller made things do the same work: the fallen palm trunk over the creek
(`pb-trunk-bridge`), the fishing platforms, the sand barge and the raft under the bridge
(`pb-boats`), the fig-root bridge over the stair's torn gap (`pb-root-bridge`), the rimstone
terraces and the natural rock bridge (`pb-tile-shrine-arch`), the boardwalks and the decks hung
on ropes (`pb-tile-deep-walk`), the tethered raft and the stalagmite stumps (`pb-deep-floats`).

## Where each obstacle and breakable goes

| Thing | States | Zones | Hides a raider | What it does |
| ----- | ------ | ----- | -------------- | ------------ |
| beached boat, ox-cart of bamboo, tarped bamboo stack (`pb-hide-bank`) | 1 | The Riverbank, waves 1, 2, 3 | the boat and the bamboo stack | the ox-cart is only a cart |
| stack of fish baskets (`pb-hide-bank`) | 1 | the bridge's stage | yes | the last cover before the stair |
| juice seller's handcart, sack sledge, fallen pavilion roof (`pb-hide-stair`) | 1 | The Naga Stair | the handcart and the sledge | the fallen roof hides loot instead |
| stalagmites, crate stack, tub sledge (`pb-hide-shrine`) | 1 | The Shrine Cave | the crates and the sledge | the stalagmites hide nobody |
| sack stack, guano cart, rope sledge (`pb-hide-deep`) | 1 | The Deep | the sacks and the sledge | the cart is cover from a flurry's push |
| cornice block, laterite stack (`pb-summit-props`) | 1 | The Five Towers | no | the hero's cover from the wing gust |
| fire bowl (`pb-braziers`) | 3 | The Five Towers | no | a round of light with no dark and no push; blown low by a wing gust, relit by a blow |
| water jar, juice-tube rack | 2 | The Riverbank, the bridge, The Naga Stair | no | loot; the jar spills a puddle |
| raider crate, sacks | 2 | every zone | no | loot or nothing |
| wheelbarrow, guano tub | 2 | The Shrine Cave, The Deep | no | loot |
| barricade | 3 | The Naga Stair, The Shrine Cave, The Deep | no, jumped (28 w) | the raiders behind it lose their cover |
| bridge span (`pb-bridge-span-break`) | 3 | the bridge's first span | no | sags and drops a moment after it is stood on (`crumble`) |
| bar gate (`pb-gate-break`) | 2 | end of The Naga Stair | — | closes wave 3; opens the way onto the walkway |
| hollow floor (`pb-floor-break`) | 3 | end of The Shrine Cave | — | breaks by itself when the zone is clear: the fall into the Deep |
| tethered raft (`pb-deep-floats`) | 2 | The Deep, the broken boardwalk | no | tips a moment after it is stood on (`crumble`) |
| hanging tub (`pb-bucket-drop`) | 3 | The Deep, wave 2 | no | a blow to its rope drops it on who stands below |

A myna (`pb-life-myna`) stands on every obstacle that hides a raider in the open and flies off
half a second before he leaps; under the ground a cluster of bats (`pb-life-bats`) hangs on it
and bursts off. Never broken and never stood on: the spirit houses, the naga balustrade and its
heads, the guardian lions, the dripping-water shrine, the bell pavilion, the towers.

## Used again from earlier missions (no new art)

- The lift's "ready" ring (Preah Vihear's `pv-fx-lift-ready`), tinted amber, on the hoist's deck.
- Bokor's hiding ambush (`hideIn`) and its tell, with the myna and the bat cluster in the crow's
  place; `dropIn` for the Roof Hangers.
- Preah Vihear's wind (`wind`) with its `cover` spans: the stream's push, turned to the left.
- The dark `wash` and the lights that cut it (Ta Prohm's tunnels, Bokor's cellars): the two
  caves' own dark, and the stream's.
- Preah Vihear's `crumble` (the bridge span, the raft) and Tonle Sap's `fallingPlanks` (the
  walkway).
- Ta Prohm's falling block and its warning shadow: the Shrine Cave's stalactites.
- Bokor's chandelier: the hanging tub. Bokor's flood water and Koh Ker's `shallows`: the cave
  pools.
- The hornets' flight, with `pb-fx-boss`'s brood ball: the Bat Mother's brood.
- The rolling boulder (down the stair's second flight in wave 2), the powder keg, the campfire.

## Left to code, not to a second run

- **The stream** and everything drawn from its strength (see "The bat stream" above).
- **The river.** `pb-river-body` under `pb-river-surface`, as a back sheet at 0.3 behind the bank
  (its top on row 176) and in the play plane in the creek mouth and under the whole bridge;
  `pb-fx-glints` on it; a splash of `pb-fx-water` where anything falls in. The trestle's feet,
  the boats and the wading buffalo are drawn with the surface strip over their foot.
- **The pools.** Each rimstone tread, the shrine hall's pool and the chasm are a row of
  `pb-pool-surface` over `pb-pool-body` behind a `pb-pool-rims` dam; a `pb-fx-drips` drop falls
  into each and a `pb-fx-water` ring spreads. The Deep's river is the same two pictures tinted
  0.45 toward `#243c44`.
- **The water wheel** turns: its face-on wheel is turned about its hub at one turn in eight
  seconds, and a string of drops falls from the tube at its top.
- **Gold on the stair.** `pb-fx-sunrays` shafts lie over the near layer and dapple the landings;
  `pb-fx-motes` dust drifts in them; `pb-life-leaves` flowers fall. The gold fades by a third
  from the stair's first screen to its last.
- **Daylight in the caves.** At the Shrine Cave's mouth the wedge of `pb-fx-light` pours in from
  the left, gold; under each roof hole a pale shaft, a pool of light on the floor and drips.
  Between them the Shrine Cave is tinted 0.22 toward `#28444c` and the Deep 0.34 toward
  `#1c2c34`; candles, lamps, torches and campfires cut warm rounds out of it. `pb-fx-caustics`
  plays on the roof over every pool.
- **Lamps.** Each lit lamp is its sprite, a `pb-fx-flame` frame and a `pb-fx-light` disc that
  breathes a little; a hanging lantern swings through its three positions; every flame takes its
  blown frame while the stream or a flurry passes.
- **Ropes.** The hoist's two ropes, the counterweight's, the hanging tub's, the hung decks' and
  the walkway's hand rope beyond its ends are lines in the rope colour of the sprite.
- **Turning wheels.** The windlass, the pulley wheels and the capstan wheel of `pb-hoist-gear`
  turn while the hoist moves.
- **The walkway goes.** Planks fall from `pb-catwalk` behind the hero; the hanging end of
  `pb-catwalk-ends` swings where they were.
- **The evening comes on.** On the stair's last landing a first thread of `pb-stream-far` leaves
  the cave mouth of `pb-hill-mid`. On the summit the sky plate is still, and the towers' amber
  rims are faded 0.5 by the time the Bat Mother is at half health.
- **The end.** When the Bat Mother is beaten the stream's strength falls to 0 over four seconds,
  every fire bowl burns high, and `pb-stream-far` alone goes on crossing the sky, with her
  sprite, small, at its head.
- **The tint of everything keyed**, from clear afternoon on the bank to gold on the stair, cool
  in the caves and amber and blue-teal on the summit.

## Code the art needs that the game does not have yet

- **The stream: a dark that comes and goes with a push.** A zone hazard with one strength on a
  clock: it fades a dark wash in and out, pushes whoever stands in the open to the left, draws
  its four layers, and leaves both the dark and the push out of every lit fire's round. Until it
  exists: Preah Vihear's `wind` with a negative `strength` (the sim adds the strength to a
  fighter's x, so it pushes left as it is; only its drawn streaks need turning), the fire bowls
  as its `cover` spans, and a steady dark `wash` of 0.3 cut by their lights.
- **Fire bowls that are blown low and relit.** A prop with three states that a boss's move sets
  and a hero's blow resets, and that switches a `cover` span and a light on and off. Until it
  exists the bowls always burn.
- **A flurry a raider calls.** The Gong Bearer's beat starts a short gust of the stream. Until it
  exists he is a `shield`, and the Deep's flurries come on the zone's own clock.
- **A smoke cloud.** The Smoke Carrier's pot leaves a low cloud for three seconds that hides who
  stands in it. Until it exists he is a `bomber` and `pb-fx-smoke` is only drawn where his pot
  bursts.
- **A dark cut round a moving light**: the hoist's lantern on the ride, and the loot torch a hero
  carries. The lights that cut today's washes stand still.
- **A thing that passes the lift downward** (the counterweight). Until it exists it scrolls with
  the wall like Bokor's pylon arm.
- **A boss that flies.** The Bat Mother hangs in the air over the platform, lands on two stubs
  out of reach, and dives. Until it exists she is the `djinn`: its floating body and its vanish
  for her going into the dark.
- **Wading that slows**, if Bokor's cellar water is not in the game by then: the cave pools are
  `shallows` that only show.

## Risks

- Nothing in this batch has been run. The {twins} extra seeds are the only cover.
- **Pink bats.** Ears, muzzles and wing skin on `pb-stream-…`, `pb-life-bats`, `pb-deep-roost`,
  `pb-fx-boss` and the boss. `purekey.py` takes strong pink for background: a bat that comes
  with pink ears loses them. Fold pink toward `#6c5040` before the key.
- **Bats facing both ways, or as birds.** The stream's bats must all fly left. A band that comes
  mixed is cut into single bats by hand and the wrong ones mirrored.
- **Red on magenta.** Laterite on the stair's and the summit's block sheets, the flights and the
  door, the carnelian beads, the krama. Look at every lit red edge; a stair that comes rose is
  folded toward `#a8582c`.
- **An evening that goes pink, red or violet** (`pb-sky-dusk`, `pb-summit-far`, `pb-towers`, the
  door). Fold pink toward `#e0a848` and violet toward `#2c5870`. A sky that comes near black is
  lifted toward `#3c6474`.
- **Caves that come black** (`pb-shrine-back`, `pb-deep-back`, `pb-shaft-chimney`). Two seeds
  each; a dark plate is lifted before the fold. The game's own dark goes on top, so the plates
  must be the brighter of what comes.
- **Blue water.** Every river prompt says "green-brown" and "no blue"; a blue river is folded
  toward `#6c7040`.
- **Faces and figures.** `pb-towers`, `pb-hill-mid`, the door and its carved wall, `pb-naga-heads`,
  `pb-summit-near`, `pb-shrine-niche`. A tower that comes with carved faces, a shrine that comes
  with an image, or a wall that comes with figures is not used; paint out a small one.
- **The naga.** `pb-naga-rail` may come with heads all along it or as a plain wall;
  `pb-naga-rail-steps` may come at the wrong slope; `pb-naga-heads` may come fanged, broken or
  with a figure. The rail and the heads have a second seed; a rail that fails is cut to one bay
  by hand and repeated.
- **Five towers.** Counts drift: three, seven or nine. `pb-towers` has two seeds; if both fail,
  towers are cut out singly and set five in a row.
- **Open decks.** The hoist may come as a cage or a basket. The prompt gives the deck's width
  against the rail's height.
- **Bamboo as mesh or as ladders.** `pb-tile-bridge-blocks`, `pb-catwalk`, `pb-waterwheel`,
  `pb-platforms`. A lattice is redrawn by hand as a few thick poles.
- **Strips that must tile and stay open** (`pb-tile-deep-walk`, `pb-catwalk`, `pb-naga-rail`):
  each has a second seed; if the posts come uneven, the strip is cut to one bay and repeated.
- **Block sheets.** A new kind of picture, and each zone's whole ground: all six have a second
  seed. A sheet may come as a scene, with a drawn grid or labels, with the frame's hole filled,
  with pieces touching, or with a block that is a rounded hill and not a square; a rim may come
  thicker on one piece than another. A piece that fails is taken from the `-b` sheet, mapped onto
  the first sheet's palette. A strip (E or F) that fails on both is drawn by hand in the sheet's
  palette.
- **The bridge's open bay** must come open: bundles and pole pairs round magenta. If it comes
  filled, the legs are cut from the closed bay's rim; if it comes as a lattice or a ladder, they
  are drawn by hand as two poles.
- **Pale and dark rock on magenta.** The Shrine Cave's sheet may come washed out and the Deep's
  near black; each is lifted or lowered toward its plate (`pb-shrine-back`, `pb-deep-back`)
  before the 24 colours are taken.
- **Counts** ("eight steps", "three times as wide") are often off by one. Each piece of a block
  sheet is scaled on its own; the stair's flights are scaled by hand until one step is 16 × 8 w.
- **Three states** (`pb-bridge-span-break`, `pb-floor-break`, `pb-bucket-drop`,
  `pb-barricade-break`, `pb-braziers`) can come as three different things.
- **Loops** (`pb-fx-drips`, the myna, the leaves, the flames) are key shapes, not smooth loops;
  expect to draw in-betweens or blend in code.
- **Tiny things** (`pb-life-small`, `pb-life-leaves`, `pb-loot`, the dressing sheets) come too
  big and too detailed; they are cut down hard and tidied by hand.
- **New kinds of picture**: `pb-stream-far`, `pb-stream-band`, `pb-fx-gust`, `pb-pool-rims`,
  `pb-fx-motes`. The first two have a second seed; the others can be drawn by hand if they fail.
- **The boss** may come fanged, torn-winged, see-through-winged or with a crown or a halo.
  `pb-boss-things` holds a wing by itself to keep.
- All of it still needs the palette fold, the haze and sizing against the 30 w hero before it sits
  beside the other roads.
'''
