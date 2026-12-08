# the words of prompts.md round its tables; make_batch.py fills in the counts and the tables
HEAD = '''# Bokor Mountain, round 1: the whole stage

{jobs} Krea jobs in `scripts/batch1.json` (names `bk-…`, seeds 2801–2899), in order from low risk
to high risk, to run as one batch in one pod session: there is no test run and no later round. The
{twins} riskiest prompts are in it twice, the second time as a `-b` job on the next seed, so the
better of the two is picked without going back to the pod.

They cover every zone of `plan.md` back to front (sky, far, middle, near, play plane, foreground),
a tile kit of its own for every zone (top edge with its lip, end caps, fill, underside, steps,
floating pieces, wall faces, a sheet of small dressing), the two lifts and the tall pictures that
scroll past them, the hiding obstacles, things to break, fog, rain and light effects on black,
things that are alive, loot, three new raiders, the boss's reference pictures, the end door, and
one mock screen per zone. All of it is our own design: no real hotel, casino, church or car, and no
character, vehicle, logo or picture of another game is asked for.

No job uses `init`. `scripts/make_batch.py` wrote both `scripts/batch1.json` and this file from
`scripts/batch_parts/`: change a prompt there and run `python3 scripts/make_batch.py` again, so
the two never drift apart.

```bash
python3 concepts/runpod/comfy_pod.py up        # prints the pod's COMFY_URL when it is ready
cd concepts/stages/bokor
export COMFY_URL=https://<pod>-8188.proxy.runpod.net
export COMFY_PASSWORD=$(cat ../../runpod/.comfy-password)
python3 scripts/gen.py scripts/batch1.json
python3 scripts/fetch.py scripts/batch1.json
python3 ../../runpod/comfy_pod.py down         # the pod bills until this runs
```

At about 13 s a painting on the pod, the batch takes about 30 minutes. Paintings land in
`~/ComfyUI-Shared/output/bokor/`.

Always set `COMFY_URL`: without it `gen.py` queues on the local ComfyUI, which is not to be used.
`scripts/gen.py`, `scripts/fetch.py` and `scripts/template.json` are Preah Vihear's, with the
output folder changed to `bokor` and nothing else.

**Seeds.** The range 2801–2899 holds 99 seeds and the batch has {jobs} jobs. The first 99 jobs take
2801–2899 in batch order; the last {reused} start again at 2801. A seed that comes twice always
meets two different prompts, so it paints two different pictures, and no `-b` twin shares its
first job's seed. If one seed per job is wanted, give this mission a wider range and change
`LAST_SEED` in `make_batch.py`.

## Rules in every prompt

- **Paint it lit, and say from where.** The light comes from the **upper left** in every picture:
  the hero walks away from the sea, and the pale sky over the sea is behind him. Every prompt has
  one of these, word for word, or the same light said for its own kind of picture (a rim on a
  front layer, "on each" on a sheet of small things):
  - Cliff Road and the cable car's cliff: "soft silver-white overcast daylight from the upper left
    with cool blue-green shadows on the right sides and undersides",
  - Chapel Heath: "pale grey-silver daylight from the upper left through thin cloud with cool
    teal-grey shadows on the right sides and undersides",
  - Hotel Terraces: "cool blue-grey rain-washed daylight from the upper left with deep teal
    shadows on the right sides and undersides",
  - the Cellars and the lift shaft: "cool pale blue-green daylight falling from the upper left
    with slate-teal shadows on the right sides and undersides",
  - Roof Terrace and the end door: "clear cold moonlit blue-grey light from the upper left with a
    pale silver rim on the left edges and blue-teal shadows on the right sides and undersides,
    mid-bright and not dark",
  - things used in every zone: "soft cool silver daylight from the upper left with blue-green
    shadows on the right sides and undersides"; code tints them to the zone.

  Three sheets are light itself and say so instead (`bk-fx-flame`, `bk-fx-ghost-lights`,
  `bk-fx-boss-light`).
- **Cool blue-green, teal and grey, with warm amber only where a lamp or a candle burns** and
  rust-orange lichen on stone and plaster. "No pink, no purple" is in all {jobs} prompts; the
  moonlit sky adds "no violet".
- **No black areas.** Shade is deep teal. No prompt says "night", "dark" or "dusk": the roof is
  "moonlit blue-grey … mid-bright and not dark", the cellars are "mid-bright all over". Windows
  and doorways show "warm shadowed grey-brown and not black". Crows and bats are "dark slate-blue"
  and "slate-brown", "not pure black".
- **Wet.** Stone glistens, puddles lie on every floor, drops cling to every underside. Leaves are
  "deep teal-green, grey-green and olive" with "no bright emerald green" (the Moss Shade's
  `#24be59` is his alone).
- **No fog, mist, rain, glow, halo or light shaft in a plate or on a sprite.** They are thirteen
  pictures on flat black, drawn additive (`lighter`) in code. A lit lamp on a keyed sheet shows "a
  bright amber glass and no halo painted round it". Only the two cards and the five mocks may
  show fog and rain: nothing is cut from them.
- **Body only.** Lifts, raiders and the boss say "no fog, no mist trails, no rain, no glow …
  nothing touching the edges of the picture … whole and complete".
- **An empty hill station of no name.** No prompt names a real place, hotel, casino, church or
  car. Buildings say "no name, no letters, no crest"; luggage, tins and drums say "no labels, no
  stickers and no letters"; the car says "an invented car of no real make, no badge, no emblem,
  no number plate"; the key tag has no number; the weather vane has no letters. No flags, no
  banners, no signs anywhere. Cloth is plain (dust sheets, tarps, a torn curtain "not a flag").
- **Nothing holy is hit or stood on.** The chapel, the pagoda, the spirit houses and the candle
  shrines are behind the fight and never break. The chapel prompt asks for no cross, no statue and
  no grave; the pagoda has an altar table and candles and no statue. Statues are a stone lion and
  urns: "no faces, no human statues".
- **Nothing woven, meshed or see-through.** Lift decks are open, with "no mesh, no cage"; iron
  gates and railings are "thick plain upright bars with wide gaps … no fine scrollwork"; the
  catwalk is "riveted iron plates … no grating"; the laundry cart is "solid wooden panels"; the
  car's windows and the beacon's glass are solid colour, "not see-through".
- **A broken thing is one thing in two or three states, left to right**, or two things in two
  rows.
- **A hiding obstacle is big and solid**: "as tall as a standing man's chest and wider than it is
  tall … solid with no holes to see through" (36 w tall and 30 w wide or more in the game).
- **The door stands on one flat line.** Both door prompts carry, word for word: "the steps and the
  building stand together on one flat level ground line along the very bottom, nothing under them,
  no roots, no rocks, no leaf piles, no slope, the bottom edge is a straight horizontal line", and
  "no plants at its foot".
- **No ladders.** The lift's guide rails say "no rungs"; the tile sheets all say "no ladders".
- **No text anywhere.**
- `gen.py` adds the magenta sentence and the style line itself.

## Sizes

As on Preah Vihear. **w** is a world pixel: the view is 384 × 216 w, the road's surface is row
184, every backdrop layer is 216 rows tall. **s** is a sprite pixel, half a world pixel: fighters,
props, platforms and effects are stored twice as fine. The hero is 60 s tall, 30 w on screen. One
block of the tile kit is 16 w.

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

`bk-door-end-tall` is a third picture of the door, with a taller tower, on a seed of its own.

## The rides: what the tall pictures must do

Both shafts are one screen wide. A `9:16` plate at 0.5 is 384 × 684 w.

| Ride | From the bottom up | Height | At about |
| ---- | ------------------ | ------ | -------- |
| Cable car | `bk-cable-stations` (the foot), `bk-shaft-cliff` (684 w), a band of `bk-tile-rock-fill` with `bk-tile-road-ledges` and `bk-tile-road-dress` on it (180 w), the first 216 w of `bk-shaft-cliff` again, the head station | 1080 w: five screens | 90 w a second for 12 s |
| Goods lift | the lift hall (216 w), `bk-tile-cellar-fill` (216 w), `bk-shaft-hotel` (684 w: kitchen, lobby, corridor, attic), `bk-tile-cellar-fill` (180 w), the head-house of `bk-roof-skyline` | 1296 w: six screens | 86 w a second for 15 s |

- **The cable car climbs into the cloud.** It starts under `bk-sky-road` with the sea in the open
  left third of the screen. Half way up a thick band of `bk-fx-fog-veil` and `bk-fx-fog-low`
  whites the screen out for a second: behind it the sky plate is swapped for `bk-sky-heath` and
  the cliff plate's repeat is joined. It arrives in grey light with the sea gone.
- The cliff stays in the right two thirds of the screen (`bk-shaft-cliff` is full width: cut its
  left edge ragged in code, as Preah Vihear's safe copy was meant to be). The cable is one line in
  code through the car's wheels; `bk-lift-gear`'s pylon arm passes once, and the car jolts.
- **The goods lift goes up through the hotel.** The four rooms of `bk-shaft-hotel` are 171 w
  apart, so one passes every two seconds. The two guide rails (`bk-tile-lift-frame`) scroll with
  the wall; the near one is drawn after the fighters, darkened 0.3, at 1.15. Bats burst out of the
  attic. At the top the wall is swapped for `bk-sky-roof` behind the head-house, and the fog sea
  lies below.
- A plate's top and bottom rows will not match the next picture's. Hide each join behind a floor
  beam (a row of `bk-tile-terrace-under`), a ledge, or a band of fog.

## Terrain: each zone has its own ground

The maps with real heights are in `plan.md`. The shapes are the game's own
(`src/data/missions/ground-shapes.js`) and the tile terrain drawer of Ta Prohm and Preah Vihear:
a zone names its kit (`tiles: 'bk-road'` and so on), gives its `ground` as columns and heights,
its `platforms` with `kind: 'tile'`, its `blocks` overhead and its `moats`. A fighter walks up a
step of 8 w or less and jumps a taller one, up to 32 w; he jumps a gap of 40 w.

| Zone | Kit | Heights used (w) | What makes it not flat |
| ---- | --- | ---------------- | ---------------------- |
| Cliff Road | `bk-tile-road-…`, `bk-tile-rock-fill` | 0, +32, +48, +64; shelves at +64 and +96 | a walked flight, a gully 80 w wide under a plank bridge, a culvert cave under the road, two jumped blocks, floating rock shelves |
| Chapel Heath | `bk-tile-heath-…`, `bk-tile-rock-fill` | 0, +16, +32, +48, +64; deck at +96, shelf at +48 | rock steps up to the chapel's terrace, a stream gully under a stone footbridge, the pagoda's knoll with a timber deck over it, steps down to the hotel drive |
| Hotel Terraces | `bk-tile-terrace-…` | 0, +32, +48, +64, pit at +16; balconies at +64 and +96 | the grand stair, two terraces, a collapsed section crossed on a hanging balcony, a stair down to the loggia, a floor that breaks |
| The Cellars | `bk-tile-cellar-…` | −16 (water), 0, +16, +32; catwalk at +16, shelf at +64; the ceiling's underside at +96, at +48 over the squeeze | a ceiling with holes, a flooded cistern under a broken catwalk, three rooms at two heights, a low squeeze |
| Roof Terrace | `bk-tile-roof-…` over the terrace kit's fill, faces and underside | 0, +16; chimney tops at +64 and +80 | two raised skylight bases, cover, two chimney tops out of the hero's reach (the boss's perches), the roof's end over the fog |

Every fight is on a flat run of seven blocks (112 w) or more. Height is for flavour, loot, short
cuts and the raiders' perches, never a wall in the middle of a fight.

## Where each obstacle and breakable goes

| Thing | States | Zones | Hides a raider | What it does |
| ----- | ------ | ----- | -------------- | ------------ |
| abandoned car (`bk-hide-car`) | 1 | Cliff Road, wave 1 | yes | a Fog Stalker leaps over the bonnet when the hero is two blocks away |
| water tank on its side, landslide heap, oil drum stack (`bk-hide-road`) | 1 | Cliff Road, waves 2 and 3 | the tank and the drums | cover from the slinger on the shelf; the heap narrows the lower road |
| toppled fountain, fallen pavilion roof, headless lion, well head (`bk-hide-heath`) | 1 | Chapel Heath | the fountain, the roof, the lion | the well is only a well: not every obstacle hides one, so the player keeps guessing |
| furniture stack, luggage trolley, sheeted piano (`bk-hide-hotel`) | 1 | Hotel Terraces | all three | the piano's raider throws the sheet off as he comes |
| barrel pyramid, boiler, laundry cart (`bk-hide-cellar`) | 1 | The Cellars | the barrels and the cart | the boiler hides loot instead |
| chimney stack, water tank (`bk-roof-props`) | 1 | Roof Terrace | no | cover from the Lamplighter's lantern sweep |
| crate, travel trunk | 2 | every zone | no | loot or nothing |
| water jar, garden urn | 2 | Cliff Road, Chapel Heath, Hotel Terraces | no | loot; the jar spills a puddle |
| armchair, side cabinet | 2 | Hotel Terraces, The Cellars | no | loot; the cabinet's candle goes out |
| furniture barricade | 3 | Hotel Terraces, The Cellars | no, jumped (28 w) | the raiders behind it lose their cover |
| hotel gate | 2 | end of the Chapel Heath | — | closes wave 3; opens the way to the hotel |
| chandelier | 3 | the loggia of the Hotel Terraces | no | a blow to its chain drops it on who stands below |
| ballroom floor | 3 | end of the Hotel Terraces | — | breaks by itself when the zone is clear: the fall into the Cellars |
| one-block balcony | 1 | Hotel Terraces, over the collapsed section | no | shakes and falls a moment after it is stood on (`crumble`) |

A crow (`bk-life-crow`) sits on every obstacle that hides a raider and flies off half a second
before he leaps: the tell. Never broken and never stood on: the chapel, the pagoda, the spirit
houses, the candle shrines.

## Left to code, not to a second run

- **The fog tide.** `bk-fx-fog-wall` slides in from the right until it covers the right third of
  the screen, holds while a wave steps out of it (`bk-fx-fog-part` on each raider), and slides
  back. `bk-fx-fog-low` lies on the ground all the time, one copy behind the fighters and one in
  front of their feet; `bk-fx-fog-veil` drifts over the whole screen. Everything a fog layer
  covers is also faded toward the zone's haze colour, so far layers go pale before they vanish.
- **Hiding.** A wave marked as hiding waits behind its obstacle, drawn under it. Until that is in
  the game it is a `dropIn` wave whose perch is the obstacle.
- **Lamps.** Each lit lamp is its sprite, a `bk-fx-flame` frame, and a `bk-fx-light` disc that
  breathes a little; a hanging lantern swings through its three positions. In fog the disc is
  drawn larger and softer. Lamps light when the fog comes in.
- **Wet.** Puddles in the dressing sheets get a `bk-fx-rain` ripple now and then; every underside
  strip gets `bk-fx-drips` at random teeth; the rain sheets scroll along their slant, light on
  the first terrace and heavy on the second, and stop under the loggia's roof.
- **Daylight in the Cellars.** Under each hole in the ceiling a `bk-fx-light` shaft, a pool on the
  floor and drips. Between the holes the zone is tinted 0.25 toward `#243c44`; lamps cut a warm
  round out of it.
- **Cables and chains.** The cable car's cable, the goods lift's two chains and the catwalks'
  chains run on to the screen's edge as lines in the colour of the sprite.
- **Turning wheels.** The cog wheels and the cable wheel of `bk-lift-gear` turn while a lift
  moves.
- **Curtains.** The cloth of `bk-life-curtain` is cut off its window and hung in any opening of
  `bk-hotel-facade`.
- **The beacon.** When the Lamplighter falls, the turret of `bk-door-end` lights: a `bk-fx-light`
  disc and a slow sweep of the pale shaft.
- **Phase two of the boss.** The roof's lamps go out, `bk-fx-fog-wall` covers both ends of the
  roof, and `bk-fx-ghost-lights` drift as his false lanterns.
- **The tint of everything keyed**, from silver on the road to blue-grey in the rain and
  moon-blue on the roof.
'''
