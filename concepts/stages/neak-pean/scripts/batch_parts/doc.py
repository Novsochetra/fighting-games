# the words of prompts.md round its tables; make_batch.py fills in the counts and the tables


# a table as the repo's formatter leaves it, every column padded to its widest cell, so a fresh run
# of make_batch.py and `npm run format` agree
def table(head, rows):
    widths = [max(len(row[i]) for row in [head, *rows]) for i in range(len(head))]

    def line(cells):
        return '| ' + ' | '.join(cell.ljust(width) for cell, width in zip(cells, widths)) + ' |'

    return '\n'.join([line(head), line(['-' * width for width in widths]), *map(line, rows)])


HEAD = '''# Neak Pean, round 1: the whole stage

{jobs} Krea jobs in `scripts/batch1.json` (names `np-…`, seeds 25001–{last}, one seed a job), in
order from low risk to high risk inside each section, to run as one batch in one pod session: there
is no test run and no later round. The {twins} riskiest prompts are in it twice, the second time as
a `-b` job on the next seed, so the better of the two is picked without going back to the pod.

They cover every zone of `plan.md` back to front (sky, far, middle, near, play plane, foreground),
the one water plane the whole mission stands on, a tile kit of its own for every zone (top edge
with its lip, end caps, fill, underside, steps, floating pieces, wall faces, a sheet of small
dressing), the made things that carry the hero from ground to ground (the guardian horse Balaha,
the boardwalk, the rope ferry, the dredging hoist, the well raft) and the tall pictures that scroll
past the two lifts, the hiding obstacles, things to break, water, light and air effects on black,
things that are alive, loot, three new raiders, the boss's reference pictures, the end door, and
one mock screen per zone. The temple is the real one's character (a round stepped island
sanctuary, two coiled stone serpents, four pools and their spouts, the horse's statue); everything
the raiders built is our own design, and no character, vehicle, logo or picture of another game is
asked for.

No job uses `init`. `scripts/make_batch.py` wrote both `scripts/batch1.json` and this file from
`scripts/batch_parts/`: change a prompt there and run `python3 scripts/make_batch.py` again, so
the two never drift apart.

```bash
python3 concepts/runpod/comfy_pod.py up        # prints the pod's COMFY_URL when it is ready
cd concepts/stages/neak-pean
export COMFY_URL=https://<pod>-8188.proxy.runpod.net
export COMFY_PASSWORD=$(cat ../../runpod/.comfy-password)
python3 scripts/gen.py scripts/batch1.json
python3 scripts/fetch.py scripts/batch1.json
python3 ../../runpod/comfy_pod.py down         # the pod bills until this runs
```

At about 13 s a painting on the pod, the batch takes about {minutes} minutes. Paintings land in
`~/ComfyUI-Shared/output/neak-pean/`.

Always set `COMFY_URL`: without it `gen.py` queues on the local ComfyUI, which is not to be used.
`scripts/gen.py`, `scripts/fetch.py` and `scripts/template.json` are Bokor's, with the output
folder changed to `neak-pean` and nothing else.

**Seeds.** Mission 25 has 25001–25999. The jobs take them in batch order, one each, and a `-b`
twin takes the seed after its first job's; `make_batch.py` stops if a job would pass 25999.

## Rules in every prompt

- **Paint it lit, and say from where.** The light comes from **high on the upper left** in every
  picture: the sun climbs behind the hero's left shoulder all morning and stands near the top of
  the sky at the end. Every prompt has one of these, word for word, or the same light said for its
  own kind of picture (a rim light on a figure, "on each" on a sheet of small things, "on the top
  left edge of every block" on a fill):
  - Baray's Edge: "soft hazy pale-gold late-morning sunlight from high on the upper left with cool
    jade-green shadows on the right sides and undersides",
  - the Gallop, and the water every zone stands on: "bright hazy silver-gold late-morning sunlight
    from high on the upper left with cool blue-jade shadows on the right sides and undersides",
  - Drowned Causeway: "clear warm white-gold late-morning sunlight from high on the upper left
    with cool teal shadows on the right sides and undersides",
  - the Four Pools: "warm green-gold sunlight falling through tall trees from high on the upper
    left with soft olive-teal shadows on the right sides and undersides",
  - the Conduit, the pit and the well: "cool pale aqua daylight falling from openings at the upper
    left with deep jade-teal shadows on the right sides and undersides",
  - the Island and the end door: "hard bright white-gold noon sunlight from high on the upper left
    with short crisp teal-blue shadows on the right sides and undersides",
  - things used in every zone: "soft warm white-gold daylight from high on the upper left with
    cool teal shadows on the right sides and undersides"; code tints them to the zone.

  The sheets that are light itself say so instead (`np-fx-glitter`, `np-fx-glare`, `np-fx-light`,
  `np-fx-flame`, `np-fx-caustics`, `np-fx-dapple`, `np-fx-boss-light`).

- **Jade, turquoise and pale gold; rust-red laterite and honey sandstone.** Gold is kept for two
  things: the sun on the water, and Sovanmacha and her fish. Orange is the marigold of an
  offering. "No pink, no purple" is in all {jobs} prompts. Lotus and jasmine are cream-white:
  nothing keyed may be pink.
- **No black areas.** Shade is deep jade-teal. The Conduit is "mid-bright all over with no dark
  areas"; doorways and openings show "warm shadowed grey-brown and not black"; the cormorant is
  "dark slate-brown and not pure black".
- **Leaves are "olive, sage and deep jade-green" with "no bright emerald green"** (the Moss
  Shade's `#24be59` is his alone).
- **No glitter, haze, glare, light shaft, caustic, splash, spout water or halo in a plate or on a
  sprite.** They are fourteen pictures on flat black, drawn additive (`lighter`) in code. A lit
  lamp on a keyed sheet shows "a small bright flame and no halo painted round it". Only the two
  cards and the six mocks may show them: nothing is cut from them.
- **Water is one plane.** No layer paints its own lake: things that stand in water are cut off
  "flat on one level water line" with "no water painted", and `np-water-plane`,
  `np-water-section` and `np-water-front` are laid under, between and over them in code, with
  their reflections mirrored. The tile sheets say "no lake painted under it". Water that is keyed
  is "solid colour that is not see-through".
- **Body only.** Balaha, the rafts, the hoist, the raiders and the boss say "no water, no splash,
  no spray, no mist, no glow … nothing touching the edges of the picture".
- **Balaha is a helper, never a target.** He is "a great powerful pure white horse of Khmer
  legend", with "no saddle, no bridle, no reins, no armour, no wings, no horn". No prompt shows
  him struck, bound or harnessed. The buffalo of `np-rider` and `np-life-buffalo` are never hit
  either.
- **Nothing holy is hit or stood on.** The island sanctuary and its two serpents, the three spout
  chapels, the horse's statue, the landing pavilion, the spirit houses and every offering stand
  behind the fight and never break. What breaks is the raiders' own.
- **Carving is plants, serpents and animals, never people.** Temple stone is "carved only with
  plain lotus petals and leaf scrolls, no human figures, no human faces". The four spouts are an
  elephant, a lion, a horse and a lotus bud ("animals and a flower only, no human heads"). The
  figures that cling to the horse's statue are "plain smooth shapes with no faces and no details".
- **Sovanmacha is graceful and dressed.** "A fitted high-necked bodice of gold cloth with a
  jade-green sash", "calm and proud with a small smile, no weapon, no trident, no shell, no
  mirror": she is the Reamker's golden mermaid, not a monster and not a sea-queen of another
  story.
- **Nothing woven, meshed or see-through.** No net anywhere (the hoist says "no mesh, no net, no
  cage"); fences and barricades are "thick bamboo stakes … with wide gaps"; scaffolds have "wide
  gaps between the poles and no fine lattice"; baskets are "close-woven … solid with no gaps";
  the boardwalk is "solid with no gaps to see through"; the baluster window of the door is
  "solid … not see-through".
- **A broken thing is one thing in two or three states, left to right**, or two things in two
  rows.
- **A hiding obstacle is big and solid**: "as tall as a standing man's chest and wider than it is
  tall … solid with no holes to see through" (36 w tall and 30 w wide or more in the game).
- **The door stands on one flat line.** Both door prompts carry, word for word: "the steps and the
  building stand together on one flat level ground line along the very bottom, nothing under them,
  no roots, no rocks, no leaf piles, no slope, the bottom edge is a straight horizontal line", and
  "no plants at its foot".
- **No ladders.** The pit and the well say "no ladder"; the well adds "no rungs"; the tile sheets
  all say "no ladders".
- **No flags, no signs, no text anywhere.** Cloth is plain tan tarp ("plain and not a flag"). The
  prow board of `np-prow` has "no eyes, no face, no letters and no symbols painted on" it.
- `gen.py` adds the magenta sentence and the style line itself.

## Sizes

As on Bokor. **w** is a world pixel: the view is 384 × 216 w, the road's surface is row 184, every
backdrop layer is 216 rows tall. **s** is a sprite pixel, half a world pixel: fighters, props,
platforms and effects are stored twice as fine. The hero is 60 s tall, 30 w on screen. One block
of the tile kit is 16 w. The water's surface, where it is seen, lies 12 w under the base line
(row 196), as the engine's pools do.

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
        ['the Gallop', "Baray's Edge → Drowned Causeway", 'a ride that is played: the hero sits Balaha and the screen runs right', '**new work** (see below)', "`np-balaha…`, the Gallop's section, `np-fx-hooves`, `np-fx-speed`"],
        ['stepping stones', 'inside the Drowned Causeway', 'jumped, two blocks apart', "`moats` with `'pool'`, tile platforms", '`np-tile-cause-stones`'],
        ['boardwalk', 'inside the Drowned Causeway', 'walked over, fought under; one plank falls', 'a `tile` platform, `fallingPlanks`', '`np-boardwalk`, `np-boardwalk-parts`'],
        ['rope ferry', 'Drowned Causeway → the Four Pools', 'a ride that is stood on, sideways', "Tonle Sap's `lake` with one boat and two `piers`", '`np-ferry-raft`, `np-ferry-stations`'],
        ['dredging stage', 'inside the Four Pools', "walked over, with a gap in the spout's water", "tile platforms over a `'pool'` moat", '`np-pool-scaffold`'],
        ['dredging hoist', 'the Four Pools → the Conduit', 'a lift, down', '**small new work**: `exit: lift` climbs only today (`rideDirection`); until it can go down, `exit: fall` with the cradle as its art', '`np-hoist`, `np-shaft-pit`, `np-hoist-gear`'],
        ['well raft', 'the Conduit → the Island', 'a lift, up, on rising water', '`exit: lift`, new art `wellRaft`', '`np-well-raft`, `np-shaft-well`, `np-water-rise`'],
        ['stepping stones that rise', 'the Island → the end door', 'walked, after the boss', 'three tile platforms shown when she yields', '`np-tile-cause-stones`, `np-boss-things`'],
    ],
)

GALLOP_LAYERS = table(
    ['Layer', 'Art', 'How it moves'],
    [
        ['sky', '`np-sky-baray`', '0.03'],
        ["the sun's road, haze", '`np-fx-glare`, `np-fx-haze`', 'with the sky'],
        ['the island', '`np-gallop-far`', '0.1; slides in over the last third'],
        ['the lake', '`np-water-plane` in three bands, `np-fx-glitter` on each', '0.12, 0.25, 0.45'],
        ['drowned forest', '`np-gallop-mid`, each piece mirrored under itself', '0.25'],
        ['stakes, stumps', '`np-gallop-near`, `np-water-plants`', '0.6'],
        ['the sandbar, the jumps, the rafts, the perches', '`np-tile-sandbar`, `np-gallop-jumps`, `np-rafts`, `np-gallop-perches`', '1.0'],
        ['Balaha and the hero, raiders, fishermen', '`np-balaha-gallop`, `np-balaha-poses`, `np-rescued`, `np-rider`', '1.0'],
        ['hoof rings, spray, splashes', '`np-fx-hooves`, `np-fx-splash`', '1.0'],
        ['the near water', '`np-water-front`', '1.15'],
        ['reeds and trunks', '`np-gallop-front`, smeared', '1.8'],
        ['the wind', '`np-fx-speed`', '2.0'],
    ],
)

LIFTS = table(
    ['Ride', 'In the order it passes', 'Height', 'At about'],
    [
        ['Dredging hoist (down)', "the sheer-legs and the kerb (`np-hoist-gear`, the pool kit), `np-shaft-pit` (684 w) from its top to its foot, a band of `np-tile-laterite-fill` (180 w), the Conduit's ceiling with its broken hole (`np-tile-drain-holes`)", '864 w: four screens', '96 w a second for 9 s'],
        ['Well raft (up)', 'the well hall, `np-shaft-well` (684 w) from its foot to its top, a band of `np-tile-sandstone-fill` (108 w), the top 288 w of `np-shaft-well` again, the well head of `np-isle-pedestals`', '1080 w: five screens', '90 w a second for 12 s'],
    ],
)

TERRAIN = table(
    ['Zone', 'Ground', 'Kit', 'Heights used (w)', 'What makes it not flat'],
    [
        ["Baray's Edge", 'packed red earth on a laterite dyke', '`np-tile-edge-…`, `np-tile-earth-fill`', '+64, +32, +16, 0, −16 (the sluice bed, the shallows); stages at +64, +48 and +32', "three terraces going down to the lake, a walked flight, a sluice cut 80 w wide under a plank bridge, a culvert cave under the first terrace, the landing's steps into the shallows"],
        ['the Gallop', "the lake's own skin; a sandbar", '`np-water-plane`, `np-tile-sandbar`', '0', 'nothing stands still: fences and booms to leap, a sandbar the riders use, a lotus field'],
        ['Drowned Causeway', 'sandstone blocks standing in water; a drowned laterite embankment; a bamboo boardwalk', '`np-tile-cause-…`, `np-tile-sandstone-fill`, `np-boardwalk`', '0, +16, +32, +48; the boardwalk at +48 over the embankment at 0', 'stepping stones that rise, a standing span, a deck with a floor under it, a gap of open water under a plank that falls, a quay'],
        ['the Four Pools', 'sandstone kerbs; a pool floor of cracked silt', '`np-tile-pool-…`, `np-tile-pool-silt`, `np-pool-back`', '+16, +32, 0 (the drained pool); stages at +32 and +48', "walked pool steps up and down, a full pool crossed on two stages with the spout's water between, a drained pool to go down into, the dig pit"],
        ['the Conduit', 'wet laterite slabs under a corbelled ceiling', '`np-tile-drain-…`, `np-tile-laterite-fill`', "0, +16; the ceiling's underside at +80, at +64 over the squeeze", 'a ceiling with three openings, a sump with a pier to hop, a low squeeze, a water curtain, the well'],
        ['the Island', 'pale sandstone paving between two pools', '`np-tile-isle-…`, `np-tile-sandstone-fill`', '0; two slabs at +16', 'water at both ends, two raised slabs that are carried off, stepping stones that rise at the end'],
    ],
)

THINGS = table(
    ['Thing', 'States', 'Zones', 'Hides a raider', 'What it does'],
    [
        ['upturned dugout, roped jars, basket stack (`np-hide-edge`)', '1', "Baray's Edge, one a wave", 'the dugout and the baskets', 'the jars are only jars: not every obstacle hides one'],
        ['fallen lintel, silt sledge, pole stack (`np-hide-cause`)', '1', 'Drowned Causeway', 'the lintel and the sledge', 'the lintel is cover from the slinger on the boardwalk'],
        ['punt on its side, silt heap, pedestal stack (`np-hide-pools`)', '1', 'the Four Pools', 'the punt and the pedestal stack', "the silt heap is also the step up to the loot stage's side"],
        ['fallen vault blocks, jar stack (`np-hide-drain`)', '1', 'the Conduit', 'the jar stack', 'the block heap narrows the low floor'],
        ['pedestal slabs (`np-isle-pedestals`)', '3', 'the Island', 'no', "high ground against the boss's wave; her fish carry them off at half health"],
        ['crate, clay jar (`np-breakables-crates`)', '2', 'every zone', 'no', 'loot or nothing'],
        ['fish basket, drying rack (`np-breakables-baskets`)', '2', "Baray's Edge, the quay", 'no', 'food'],
        ['tarp shelter, crates of bronze (`np-breakables-camp`)', '2', 'the three raider camps', 'no', 'treasure'],
        ['bamboo barricade (`np-barricade-break`)', '3', 'the quay of the Drowned Causeway', '—', 'closes wave 3; broken to reach the ferry'],
        ["the boardwalk's plank (`np-boardwalk-parts`)", '3', 'Drowned Causeway, over the gap', 'no', 'sags and falls a moment after it is stood on'],
        ['floating log, fence, boom, stump, dugout, blockade (`np-gallop-jumps`)', '1', 'the Gallop', 'no', 'each is a leap; a miss costs health and a stride'],
    ],
)

TAIL = (
    '''
## The second seeds

{twin_table}

`np-door-end-tall` is a third picture of the door, with a taller roof, on a seed of its own.

## The rides and crossings: what each must do
'''
    + '\n' + CROSSINGS + '\n' +
    '''
### The Gallop

Eight screens of open water (3072 w) at 2.4 w a tick: about 21 seconds. Balaha stays in the left
third of the screen; the player moves him a little forward and back, leaps with the jump button
(a leap clears 48 w of height and 96 w of length) and strikes from his back with the hero's own
blows. Nothing can make the hero fall off: a hit costs health and Balaha breaks stride for a
moment. Nothing hits Balaha.
'''
    + '\n' + GALLOP_LAYERS + '\n' +
    '''
- `np-balaha-gallop` is four key poses; the tool that draws the hero's frames makes the loop from
  them, with `np-balaha-rider` for how the hero sits.
- A fisherman is swept up when Balaha passes within 24 w of his perch: `np-rescued`'s top row on
  the perch, its bottom row on the horse (holding the tail, then astride behind the hero).
- **Until the mount is built** the zone is a Tonle Sap `lake` crossed on one boat: a `BOAT_KINDS`
  entry whose picture is Balaha in his flying pose towing the long bamboo raft of `np-rafts` by a
  rope, the heroes standing on the raft, the boat's speed raised to 2.4. It is show only, as the
  lifts are: nothing boards it, and the jumps and the rafts pass behind.

### The two lifts

Both shafts are one screen wide. A `9:16` plate at 0.5 is 384 × 684 w.
'''
    + '\n' + LIFTS + '\n' +
    '''
- **The hoist goes down out of the green shade.** The tint goes from the pools' green-gold to the
  Conduit's aqua over the ride; `np-fx-dapple` fades out and `np-fx-caustics` fades in. The pit's
  two water threads are `np-fx-curtain`. The rope is a line in code up to the pulley of
  `np-hoist-gear`, which turns.
- **The well fills.** `np-water-rise` is drawn at the raft's foot for the whole ride with
  `np-water-section` under it to the bottom of the screen; `np-fx-curtain` pours from each water
  slot as it passes; golden carp of `np-life-fish` leap beside the raft. The tint goes from aqua
  to white-gold, and at the top `np-sky-noon` and `np-fx-glitter` come in over the rim.
- A plate's top and bottom rows will not match the next picture's. Hide each join behind a row of
  the zone's underside strip or a band of fill.
- Both lifts are show only, as every lift of the game is: they start when the zone is clear and
  every hero stands on them, and nobody is hurt on them.

## Terrain: each zone has its own ground

The maps with real heights are in `plan.md`. The shapes are the game's own
(`src/data/missions/ground-shapes.js`) and the tile terrain drawer of Ta Prohm, Preah Vihear and
Bokor: a zone names its kit (`tiles: 'np-edge'` and so on), gives its `ground` as columns and
heights, its `platforms` with `kind: 'tile'`, its `blocks` overhead, its `moats` (here always
`'pool'`: the water is seen) and its `shallows`. A fighter walks up a step of 8 w or less and
jumps a taller one, up to 32 w; a gap he must jump is 32 w.
'''
    + '\n' + TERRAIN + '\n' +
    '''
Every fight is on a flat run of seven blocks (112 w) or more. Height is for flavour, loot, short
cuts and the raiders' perches, never a wall in the middle of a fight. Nothing stood on is higher
than +64, and no floor is lower than −16.

## Where each obstacle and breakable goes
'''
    + '\n' + THINGS + '\n' +
    '''
An egret (`np-life-egret`) stands on every obstacle that hides a raider and flies off half a
second before he leaps: the tell. Never broken and never stood on: the sanctuary and its serpents,
the chapels and their spouts, the horse's statue, the landing pavilion and its gong, the spirit
houses, the offerings.

## Left to code, not to a second run

- **The water plane.** `np-water-plane` is cut into three bands (far, middle, near) that scroll at
  0.12, 0.25 and 0.45 between the plate's horizon and the play plane. Every far, middle and near
  piece is mirrored into it under its own foot at 0.35 and broken by a 1 w sideways ripple.
  `np-fx-glitter` lies on each band, sparse in the first two zones and dense on the Island, its
  two frames swapped twice a second. `np-water-front` lies in front of every foot that stands in
  water.
- **Balaha.** The mount, his leap, the fishermen he sweeps up, and the stand-in until then (see
  "The Gallop"). A ring of `np-fx-hooves` at each hoof fall and its spray behind.
- **The ferry.** One boat on a `lake` span inside a tile zone; its rope a line from wheel to
  pulley that goes slack half way over (a gold shape passes under the raft: `np-fx-boss-light`).
- **The spouts.** Each head of `np-spouts` sits in a chapel's socket with `np-fx-spout` pouring
  from it into its pool. On a beat the stream gushes (drawn 1.6 times as wide) across the gap of
  the dredging stage or the lane in front of the third chapel, and knocks back whoever is in it:
  the engine's `vents` with a sideways push and no burn. The lion's spout over the drained pool
  only drips.
- **The water curtain** in the Conduit is the same beat, falling: `np-fx-curtain` under the slot
  of `np-tile-drain-holes`.
- **Light under the trees.** `np-fx-dapple` over the Four Pools at 0.2–0.35, drifting 2 w back and
  forth; `np-pool-canopy` along the top of the screen.
- **Light under the pools.** `np-fx-caustics` on the Conduit's back wall, ceiling and floors, its
  two sheets swapped three times a second; a `np-fx-light` shaft and floor pool under each
  opening; between the openings the zone is tinted 0.2 toward `#1f4a4c`; torches cut a warm round
  out of it.
- **Reed Divers.** A wave marked for them comes up out of the water beside a stone or a kerb with
  a `np-fx-splash` column. Until that is in the game it is a `burrowIn` wave.
- **Hiding.** Bokor's `hideIn`, with the egret as the tell.
- **Sovanmacha.** Her moves, the gold shape under the water that gives each away, the pedestal
  slabs carried off at half health, and the stepping stones that rise when she yields (see
  `plan.md`). Until her frames are drawn she is `crocKing` with the naga's tide.
- **Ropes.** The ferry's rope, the hoist's rope, the well raft's two guide ropes and the lanterns'
  cords run on to the screen's edge as lines in the colour of the sprite.
- **Turning wheels.** The pulley wheel of `np-hoist-gear` and the ferry station's rope wheel turn
  while their ride moves.
- **The tint of everything keyed**, from pale gold haze on the dyke to green-gold under the
  trees, aqua in the Conduit and white-gold on the Island; and the haze (`np-fx-haze`) thinning
  zone by zone until there is none at noon.
'''
)
