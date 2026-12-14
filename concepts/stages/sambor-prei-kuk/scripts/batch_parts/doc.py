# the words of prompts.md round its tables; make_batch.py fills in the counts and the tables
HEAD = '''# Sambor Prei Kuk, round 1: the whole stage

{jobs} Krea jobs in `scripts/batch1.json` (names `sp-…`, seeds 21001–{last}, one seed per job), in
order from the back of the picture to the front, zone by zone, to run as one batch in one pod
session: there is no test run and no later round. The {twins} riskiest prompts are in it twice, the
second time as a `-b` job on the next seed, so the better of the two is picked without going back
to the pod.

They cover every zone of `plan.md` back to front (sky, far, middle, near, play plane, foreground),
a tile kit of its own for every zone (top edge with its lip, end caps, fill, underside, steps,
floating pieces, wall faces, a sheet of small dressing), the things the hero topples (a dead tree,
two bare tower shells, a gate pier) each standing and fallen, the raft and the hoist and what
scrolls past them, the walked crossings (boardwalk, rope bridge, scaffold, root bridge), the hiding
obstacles, things to break, dust and light on black, things that are alive, loot, three new
raiders, the two lions' reference pictures, the end door, and one mock screen per zone. The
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

**Seeds.** Mission 21 has the range 21001–21999. The jobs take 21001–{last} in batch order, so
every job has a seed of its own and a `-b` twin has the seed after its first job's.
`make_batch.py` stops with an error if the batch ever grows past 21999.

## Rules in every prompt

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
- **No ladders.** The hoist's guide posts say "no rungs"; the scaffold is "one flight of six equal
  low plank steps … no ladders, no rungs"; every keyed sheet says "no ladders".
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
| Brick hoist (upward) | the Dig's hoist bay (216 w), `sp-tile-earth-fill` (108 w), `sp-shaft-dig` (684 w: shored earth, laterite footing under roots, brick with a niche, the flagstones edge-on), `sp-tile-brick-fill` (180 w), the head frame of `sp-hoist-gear` on the terrace | 1188 w: five and a half screens | 85 w a second for 14 s |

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
  `sp-tile-dig-ceiling`, a root of `sp-fig-hang`, or a band of `sp-fx-dust-low`.

## Terrain: each zone has its own ground

The maps with real heights are in `plan.md`. The shapes are the game's own
(`src/data/missions/ground-shapes.js`) and the tile terrain drawer of Ta Prohm and Preah Vihear:
a zone names its kit (`tiles: 'sp-forest'` and so on), gives its `ground` as columns and heights,
its `platforms` with `kind: 'tile'`, its `blocks` overhead and its `moats`. A fighter walks up a
step of 8 w or less and jumps a taller one, up to 32 w; he jumps a gap of 40 w.

| Zone | Kit | Heights used (w) | What makes it not flat |
| ---- | --- | ---------------- | ---------------------- |
| Dry Forest | `sp-tile-forest-…`, `sp-tile-earth-fill` | −16 (gully), 0, +16, +32; shelves and the lookout at +48 and +64 | a root ramp, a bank, a gully 112 w wide with a cave under its overhang, crossed on a felled dead tree, a lookout deck, steps down to the landing |
| Moat and Causeway | `sp-tile-moat-…`, `sp-tile-laterite-fill` | water, +8 (jetties), +16, +32; wall tops at +48 and +64 | a causeway in water, a broken span on two pier stumps, the gate platform, the inner arm 112 w wide crossed on a toppled tower shell with a low jetty under it, wall-top ledges |
| The Ravine | `sp-tile-ravine-…` (two top strips: rim and bed) | −16 (bed), +16 (ledges), +48 (rims and the rock stack); shelves at +80 | two rims 64 w over a sand bed, ledges down, the tower bridge and the rope bridge 64 w over the bed, a rock stack, a cave and a seep pool under the east rim |
| Fig Ruin | `sp-tile-fig-…`, `sp-tile-brick-fill` | 0 (the split), +32, +48, +64; slabs at +80 and +96; the enclosure wall at +96 | a heaved floor at three heights, a rubble pit under a root bridge, a split 64 w wide crossed on a toppled pier, slabs hung in aerial roots, a floor that breaks |
| The Dig | `sp-tile-dig-…`, `sp-tile-earth-fill` | −16 (pool), 0, +16; shelf at +64; the ceiling's underside at +96, at +48 over the squeeze | a ceiling with holes, a seep pool under a broken plank walk, galleries at two heights, a low squeeze |
| Lion Terrace | `sp-tile-terrace-…` over the fig kit's fill, faces and underside | 0, +16 (the two plinths and the porch); the gateway's lintel at +64 | two plinths, two leaning piers, a lintel out of the hero's reach (the lions' perch), the door's porch |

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
