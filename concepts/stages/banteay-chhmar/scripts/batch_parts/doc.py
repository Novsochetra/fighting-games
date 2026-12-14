

# a table as the repo's formatter leaves it, every column padded to its widest cell, so a fresh run
# of make_batch.py and `npm run format` agree
def table(head, rows):
    widths = [max(len(row[i]) for row in [head, *rows]) for i in range(len(head))]

    def line(cells):
        return '| ' + ' | '.join(cell.ljust(width) for cell, width in zip(cells, widths)) + ' |'

    return '\n'.join([line(head), line(['-' * width for width in widths]), *map(line, rows)])


HEAD = '''# Banteay Chhmar, round 1: the whole stage

{jobs} Krea jobs in `scripts/batch1.json` (names `bc-…`, seeds 27001–{last}, one seed a job), in
order from low risk to high risk inside each section, to run as one batch in one pod session: there
is no test run and no later round. The {twins} riskiest prompts are in it twice, the second time as
a `-b` job on the next seed, so the better of the two is picked without going back to the pod.

They cover every zone of `plan.md` back to front (sky, far, middle, near, play plane, foreground),
the five skies of one morning's eclipse, a tile kit of its own for every zone (top edge with its
lip, end caps, fill, underside, steps, floating pieces, wall faces, a sheet of small dressing), the
carved wall that stands behind the fight and the panels a soldier steps out of, the made things
that carry the hero from ground to ground (the cart train, the stone war boat, the rope-way, the
incline, the bridge of shields) and the tall pictures that scroll past the two rides, the hiding
obstacles, things to break, the eclipse, light, dust and water on black, things that are alive,
loot, two new raiders and three soldiers of the wall, the boss's reference pictures, the end door,
and one mock screen per zone. The temple is the real one's character (a wide moat, a long causeway
with serpent rails, a long gallery wall carved with armies, boats and daily life, face towers, a
many-armed panel, a fallen heart under scaffolds); everything the raiders built is our own design,
and no character, vehicle, logo or picture of another game is asked for.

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

**Seeds.** Mission 27 has 27001–27999. The jobs take them in batch order, one each, and a `-b`
twin takes the seed after its first job's; `make_batch.py` stops if a job would pass 27999.

## Rules in every prompt

- **Paint it lit, and say from where.** The light comes from **the upper left** in every picture:
  the sun stands over the hero's left shoulder all morning while it is eaten. Every prompt has one
  of these, word for word, or the same light said for its own kind of picture (a rim light on a
  figure, "on each" on a sheet of small things, "on the top left edge of every block" on a fill):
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
- **No black areas.** Shade is "deep slate-teal and not black". Doorways show "warm shadowed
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
- **Nothing a fighter stands on has a face.** The tile kits are "carved only with plain lotus
  petals and leaf scrolls, no human figures, no faces". The causeway's rail is a serpent "on short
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
        ['Rope-way (down)', "the top station of `bc-ropeway-stations` on `bc-wall-top`, a band of `bc-tile-sandstone-fill` (108 w), `bc-shaft-wall` (684 w) from its top to its foot, a band of `bc-tile-earth-fill` (72 w), the yard's floor and the anchor", '864 w: four screens', '96 w a second for 9 s'],
        ['Incline (up)', "the yard's floor and the foot of `bc-incline-ramp`, `bc-shaft-heap` (684 w) from its foot to its top, a band of `bc-tile-rubble-fill` (108 w), the top 288 w of `bc-shaft-heap` again, the winding drum", '1080 w: five screens', '90 w a second for 12 s'],
    ],
)

TERRAIN = table(
    ['Zone', 'Ground', 'Kit', 'Heights used (w)', 'What makes it not flat'],
    [
        ['the Dry Baray', 'sun-cracked lake clay; laterite step banks; a packed-earth dike road', '`bc-tile-bed-…`, `bc-tile-bank-…`, `bc-tile-clay-fill`, `bc-tile-laterite-fill`', '+48, +32, +16, 0, −16 (the dried channel); the boat bridge at +32, the prow shelf at +48, the barn floor at +80, the cart decks at +8', 'a bank to come down, a channel 80 w wide under a boat that lies across it, a culvert cave, the dike to climb, a walked flight down to the ford, three decks over water'],
        ['the Long Causeway', 'sandstone paving on corbel-arched piers; a mud-and-lotus flat under it', '`bc-tile-cause-…`, `bc-tile-flat-top`, `bc-tile-sandstone-fill`', '0, +16, +32, +48; the deck at +48 over the flat at 0; a pier top at +80', 'a walked flight up, a deck with a floor under it, a break under a plank that falls, a second break to jump, a water stair down to the boat'],
        ['the Moat', "the war boat's stone deck", '`bc-warboat`, `bc-moat-plane`', '0', 'nothing stands still: one long deck with water at both ends, and a second boat alongside'],
        ['the Carved Gallery', 'a moulded sandstone plinth; fallen vault blocks; a timber cutting stage', '`bc-tile-gallery-…`, `bc-tile-sandstone-fill`, `bc-cutting-stage`', '0, +16, +32, +48, +64, −16 (the sunken bay); the lintel at +32, the stage at +64 over the plinth at +16', 'a fallen bay to climb, a second floor along the wall, a sunken bay under a lintel, a pillar perch, the fallen vault as a stair to the wall top'],
        ['the Numbering Yard', 'sand and duckboards; rows of sorted blocks on sleepers', '`bc-tile-yard-…`, `bc-tile-earth-fill`', '0, +16, +32; the hung slab at +64', 'block rows walked as terraces, a hung slab, a sieve pit under a plank walk, a block that swings across the lane'],
        ['the Fallen Heart', 'tumbled blocks bound by fig roots; timber scaffold decks', '`bc-tile-heap-…`, `bc-tile-rubble-fill`, `bc-scaffold`', '0, +16, +32; decks at +32, +64 and +96', 'scaffold decks at three heights, a propped passage under the upper shelf, a propped doorway, a still basin crossed on shields'],
        ['the Sanctuary of the Sun', 'pale sandstone terrace paving', '`bc-tile-sanct-…`, `bc-tile-sandstone-fill`', '0; two gong pedestals at +16', 'two pedestals to stand on when a hand sweeps the floor; the basin behind and the gate ahead'],
    ],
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
  of fill.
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
