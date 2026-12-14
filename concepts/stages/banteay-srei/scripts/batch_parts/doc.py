# the words of prompts.md round its tables; make_batch.py fills in the counts and the tables
HEAD = '''# Banteay Srei, round 1: the whole stage

{jobs} Krea jobs in `scripts/batch1.json` (names `bs-…`, seeds 24001–{last}), in order from low
risk to high risk inside each part, to run as one batch in one pod session: there is no test run
and no later round. The {twins} riskiest prompts are in it twice, the second time as a `-b` job on
the next seed, so the better of the two is picked without going back to the pod.

They cover every zone of `plan.md` back to front (sky, far, middle, near, play plane, foreground),
a tile kit of its own for every zone (top edge with its lip, end caps, fill, underside, steps,
floating pieces, wall faces, a sheet of small dressing), the things the hero crosses on (a
palm-trunk bridge, a convoy of two rafts and a rope ferry, the raiders' stone hoist with the tall
picture that scrolls past it, a scaffold deck that gives way), the low gates and their
barricades, the hiding obstacles, things to break, dawn light, mist, dust and the waking light on
black, things that are alive, loot, two new raiders, the kneeling guardians asleep and awake, the
boss's reference pictures, the end door, and one mock screen per zone. Everything the raiders
built is our own design, and no character, vehicle, logo or picture of another game is asked for.

No job uses `init`. `scripts/make_batch.py` wrote both `scripts/batch1.json` and this file from
`scripts/batch_parts/`: change a prompt there and run `python3 scripts/make_batch.py` again, so
the two never drift apart, then `prettier --write prompts.md`, which lines the tables up.

```bash
python3 concepts/runpod/comfy_pod.py up        # prints the pod's COMFY_URL when it is ready
cd concepts/stages/banteay-srei
export COMFY_URL=https://<pod>-8188.proxy.runpod.net
export COMFY_PASSWORD=$(cat ../../runpod/.comfy-password)
python3 scripts/gen.py scripts/batch1.json
python3 scripts/fetch.py scripts/batch1.json
python3 ../../runpod/comfy_pod.py down         # the pod bills until this runs
```

At about 13 s a painting on the pod, the batch takes about 34 minutes. Paintings land in
`~/ComfyUI-Shared/output/banteay-srei/`.

Always set `COMFY_URL`: without it `gen.py` queues on the local ComfyUI, which is not to be used.
`scripts/gen.py`, `scripts/fetch.py` and `scripts/template.json` are Bokor's, with the output
folder changed to `banteay-srei` and nothing else.

**Seeds.** Mission 24 owns 24001–24999. Every job has a seed of its own, in batch order from
24001 to {last}; a `-b` twin takes the seed after its first job's. No seed comes twice.

## Rules in every prompt

- **Paint it lit, and say from where.** The sun rises **behind the hero, off the left edge of the
  screen**, and climbs as he goes: level from the left on the road and the causeway, from the
  upper left by the time he stands on the platform. Shadows always fall to the right. Every
  prompt has one of these, word for word, or the same light said for its own kind of picture (a
  rim on a front layer or a fighter, "on each" on the loot):
  - Sugar-Palm Road: "the first low peach-gold light of dawn from the left with long deep
    umber-brown shadows stretching to the right",
  - the Causeway: "low golden sunrise light from the left with a bright apricot rim on the left
    edges and long deep umber-brown shadows stretching to the right",
  - the Moat and the hoist's tower: "clear golden early morning sunlight from the left with warm
    olive-brown shadows on the right sides and undersides",
  - the Courts: "warm golden morning sunlight slanting from the upper left with soft umber-brown
    shadows on the right sides and undersides",
  - the Central Platform, the guardians and the end door: "bright warm morning sunlight from the
    upper left with a pale gold rim on the left edges and warm umber-brown shadows on the right
    sides and undersides",
  - things used in every zone: "warm golden morning sunlight from the left with umber-brown
    shadows on the right sides and undersides"; code tints them to the zone.

  The blue of first light on the Sugar-Palm Road is not painted: it is a tint laid on in code
  after the key. The twelve pictures on black are light or air themselves and say so instead.
- **The pink stone is painted as an orange red.** The temple is built of pink-red sandstone, and
  pink is the one colour a magenta key cannot stand. The cut tools call a pixel "ground" when its
  red and its blue both stand over its green (`../phnom-kulen/scripts/kulen_cut.py`,
  `../koh-ker/scripts/kk_key.py`); Krea's flat magenta itself drifts toward crimson; and Koh
  Ker's key also deletes every plum or purple pixel as the ground's shadow. A pink wall would
  lose paint to all three. So:
  - **The stone is asked for with its blue under its green.** Every keyed picture of the temple
    says, word for word: "fine red sandstone the colour of fired terracotta, burnt orange in the
    light, apricot on the lit edges and deep red-brown umber in the shade, with charcoal-grey
    lichen streaks and olive moss in the joints, an orange red like fired clay and rust and never
    a pink, a crimson or a wine red". Terracotta, burnt orange, apricot and umber all hold more
    green than blue, lit or shaded, so no pixel of the stone can read as ground. Laterite is
    "rust-orange in the light and dark red-brown umber in the pits".
  - **Its shade is warm.** A red in cool shade is purple, which the key deletes. Every light
    string gives umber-brown or olive-brown shadows, never blue, teal or plum ones, and every
    tile, set-piece and prop sheet ends "the shade deep umber-brown and not black".
  - **The words "pink" and "rose" are in no keyed prompt except as a ban.** All {keyed} keyed
    jobs say "no pink, no magenta" and "no purple", and every sheet of stone, of timber or of a
    fighter adds "no crimson".
  - **The rose comes back where no key can eat it.** `bs-fx-dawn` is rose-gold light on black,
    drawn additive over the whole screen: orange-red stone under it reads as the pink stone of
    the real temple. The four sky plates, the two cards and the five mocks are never keyed and
    are painted as rose-gold as the dawn is. Past sunrise, the stone layers of the Courts and the
    Central Platform take a light tint toward rose in code, after the key (see "Left to code").
  - **Cut it with the key that reads the ground off the border.** Start every red-stone sheet
    with `../koh-ker/scripts/kk_key.py` (it fits the ground's own colour from the picture's
    border and un-mixes the edge pixels), not with a fixed magenta test. Look at each cut for
    holes in lit apricot edges and in shaded joints before it is scaled. If a stray pink pixel
    survives, the palette fold pulls it to terracotta (`#c8643c`).
  - **The riskiest stone sheets are in the batch twice**: `bs-tile-court-top`, `bs-east-gate`,
    `bs-temple-across`, `bs-library`, `bs-devata-wall`, `bs-towers`, `bs-pediment`,
    `bs-slab-tilt`, `bs-guard-kneel` and `bs-boss`.
  - **Nothing else keyed is pink either.** Lotus flowers are "cream-white", the egret is
    "cream-white … never pure white and never pink", jasmine is white, marigolds are orange, the
    raiders' krama is "brick-red and cream".
- **Warm earth colours, with one cold light.** Red earth, rust laterite, terracotta stone,
  straw-gold thatch, golden-tan bamboo, grey-brown timber. "No purple" is in all {jobs} prompts;
  the skies and the pictures on black add "no violet". The only cold thing in the mission is the
  pale ice-blue waking light (`bs-fx-wake`, `bs-fx-boss-light`), which is never painted on a
  sprite: the guardians and the boss have "eyes plain carved stone with no glow painted in them".
- **No black areas.** Shade is deep umber. No prompt says "night" or "dusk": the first sky is "a
  little before sunrise", blue-teal and clear. Windows and doorways show "warm brown shadow".
- **Leaves** are "deep olive, bottle green and sage … with a few straw-gold dry ones and no
  bright emerald green" (the hero's own green is his alone).
- **No mist, smoke, dust, glow, halo or light shaft in a plate or on a sprite.** They are twelve
  pictures on flat black, drawn additive (`lighter`) in code. A lit lamp on a keyed sheet shows
  "a small hard-edged flame and no halo painted round" it. Only the two cards and the five mocks
  may show mist and light rays: nothing is cut from them.
- **Body only.** Rafts, the hoist, raiders, guardians and the boss say "no mist, no dust, no glow,
  no light rays, no motion lines … nothing touching the edges of the picture … no ground, no
  shadow". A boat is "cut off flat along one level waterline at the bottom with no water
  painted".
- **The temple is painted as it is; only the raiders' things are invented.** Walls, gates,
  pediments and lintels are "carved with fine leaf scrolls, flame-shaped leaves and rows of lotus
  petals and with no figures, no faces and no animals in the carving". Three pictures are the
  exceptions, and each says exactly what it may show:
  - `bs-devata-wall` and the niches of `bs-towers` show the temple's guardian maidens in low
    relief: "calm and serene, the carving whole and undamaged", "one figure only, no weapons".
    They stand behind the fight, are never hit and never break,
  - `bs-pediment` shows a stepped mountain with small animals on it and, under it, the kneeling
    many-armed giant who is the boss: "nothing on top of the mountain, no gods, no other human
    figures".

  No prompt asks for a god, a Buddha image, a shrine image or a priest. The kneeling guardians
  are guardians, not gods: they are shown whole, asleep or awake, and never broken.
- **Nothing holy is hit or stood on.** The towers, the libraries, the gates, the maiden walls,
  the spirit house and the offerings are behind the fight and have one state. What breaks is the
  raiders': palisades, barricades, scaffold, crates, sledges, boats.
- **The raiders' loot is never shown as a carving.** What they have cut loose is "wrapped in tan
  sacking" and roped, "plain with no carving showing". No skulls, no bones, no blood. No flags,
  no banners, no signs, no symbols, no letters on any crate, sack or jar. Nothing modern: timber,
  bamboo, rope, tarp, iron bars and clay lamps. The loot is food, a betel box, anklets, a jar
  and a bell: "no coins, no gems".
- **Nothing woven, meshed or see-through.** The hoist's pallet has "no nets, no cage, no roof,
  no walls" and the ferry "no mast, no sail, no roof, no cabin"; the open space inside a frame is
  said to be "flat magenta". A scaffold is square bays, "every bay square and as tall as a
  standing fighter so it reads as a scaffold and not as a ladder"; the hoist's masts have "no
  rungs, no cross bars". Palisades are "thick logs with narrow gaps".
- **No ladders.** No prompt asks for one, and every tile, set-piece and scaffold sheet ends "no
  ladders".
- **A deck to fight on is long, level and bare.** The rafts and the ferry say "the deck is one
  straight level line from end to end and at least eight times as long as the craft is tall,
  bare so fighters can stand and fight on it"; the pallet's deck is "four times as wide as the
  rail is tall".
- **A broken thing is one thing in two or three states, left to right**, "the same width and the
  same flat foot line" in each. The tilting slab is "the same length in every state" and "whole
  and not broken": it tips, it never breaks.
- **A hiding obstacle is big and solid**: "as tall as a standing man is to the chest and wider
  than it is tall, a thing a man can crouch behind and not be seen, solid with no holes to see
  through" (36 w tall and 30 w wide or more in the game).
- **The door stands on one flat line.** Both door prompts carry, word for word: "the steps and
  the building stand together on one flat level ground line along the very bottom, nothing under
  them, no roots, no rocks, no leaf piles, no slope, the bottom edge is a straight horizontal
  line", and "no plants at its foot".
- **Krea draws key poses, not loops.** The frame sheets say "the same … in every frame": the
  mynah and the egret (4 frames each), the guardian waking (4 key poses), the flames (8 cells),
  the trunk, the boat, the slab and every breakable (2 or 3 states).
- **No text anywhere.**
- `gen.py` adds the magenta sentence and the style line itself.

## Sizes

As on Bokor. **w** is a world pixel: the view is 384 × 216 w, the road's surface is row 184,
every backdrop layer is 216 rows tall. **s** is a sprite pixel, half a world pixel: fighters,
props, platforms and effects are stored twice as fine. The hero is 60 s tall, 30 w on screen. One
block of the tile kit is 16 w.

A `21:9` painting is 1568 × 672, so `key 0.3214` gives 504 × 216. A `16:9` is 1368 × 768, a `1:1`
is 1024 × 1024, and a `9:16` is 768 × 1368, which at 0.5 is 384 × 684 w: one screen wide and a
little over three screens tall. Every keyed sheet is keyed first (`purekey` in the tables; for
the red stone, the border-fitted key above), then `key <scale>`, `pieces` where it holds more
than one thing, and the palette fold (48 colours a layer, 32 a sprite). Sprites then go through
`match` with `strength=0`. The `key` scales in the tables are a start. Pictures on black are never
keyed: they are scaled, cut by brightness and drawn additive. A hiding obstacle is never cut
smaller than 72 s tall and 60 s wide.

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

`bs-door-end-tall` is a third picture of the door, with a second storey, on a seed of its own.

## The crossings: what the long and the tall pictures must do

Every zone is left on something made. Two are walked, two are ridden.

| Crossing | From | Made of | Size | At about |
| -------- | ---- | ------- | ---- | -------- |
| Palm-trunk bridge | Sugar-Palm Road to the Causeway | `bs-trunk-bridge` on two cribs, over `bs-road-water` | 96 w long, its top at +32; the stream bed 32 w under it | walked over, or dropped under and waded |
| Raft convoy | the whole Moat | `bs-raft`, `bs-ferry`, `bs-raft` on `bs-moat-water`, between the two landings of `bs-piers` | decks of 128, 160 and 128 w with 26 w between them; 992 w of water | a walk, 0.65 w a tick: 524 w in about 13 s, then moored at the west landing |
| Stone hoist | the Moat to the Courts | from the bottom up: the west landing and the capstan of `bs-hoist-stations`, `bs-shaft-wall` (684 w: 230 w of quay and enclosure wall, 454 w of scaffold tower), the head landing of `bs-hoist-stations` | 520 w: nearly two and a half screens | 65 w a second for 8 s |
| The scaffold's fall | the Courts to the Central Platform | `bs-scaffold-break`, the last five blocks of the top deck, onto the heap in `bs-arena-props` | from +64 down past the blocked gateway | the engine's fall |

- **The convoy is the floor of the Moat.** The three decks lie level with the landings, so the
  hero walks off the Causeway's steps onto the first raft. The convoy sails when the heroes are
  aboard and stops when the lead raft's prow meets the west landing; the fight goes on moored.
  The ferry's rope is one line in code through the two rollers on its posts and on to both edges
  of the screen; two short lines tie the rafts to it. Nobody is painted on a deck.
- **What passes the convoy.** `bs-temple-across` stands behind the water the whole way at 0.25,
  so the temple grows no nearer but is always there. `bs-moat-near` (a rain tree, a fishing
  platform, reeds) slides by at 0.45; lotus and floats of `bs-moat-dress` at the hulls; egrets
  lift off as a deck comes near. `bs-fx-mist` lies on the water in two bands and thins from the
  first screen to the third. Raiders come alongside in `bs-raider-boat`, from both sides (the one
  from the right is the sprite turned round), their decks a step higher than the rafts.
  `bs-drift-trunk` comes down on the convoy twice.
- **The hoist climbs the wall.** `bs-shaft-wall` is as wide as the screen; its bays are magenta,
  so `bs-sky-moat`, `bs-moat-far` (sinking slowly) and `bs-ride-canopy` (treetops and tower tops,
  0.3) show through the scaffold. Past the wall's coping the hero looks down, for the first time,
  into the temple he is about to enter. The far mast of `bs-tile-hoist-masts` scrolls with the
  wall behind the fighters; the near mast is drawn after them, darkened 0.3, at 1.15. The four
  ropes of `bs-hoist` meet in its block; from the block one line in code runs to the top of the
  screen.
- **On the way up.** Raiders step onto the pallet from two of the tower's three landings. Half
  way, the counterweight of `bs-hoist-gear` passes downward on its own line and the pallet jolts:
  everyone staggers a step. At the top the head landing comes down into view with its bell, and
  the sky is cross-faded to `bs-sky-morning`.
- A plate's top and bottom rows will not match the next picture's. Hide the foot of
  `bs-shaft-wall` behind the west landing of `bs-piers`, the change from wall to scaffold behind
  a row of `bs-tile-way-top`, and its top behind the head landing's deck.
- **The fall is short.** `bs-scaffold-break` cracks, sags and gives way under the heroes when the
  Courts are clear; poles and planks of `bs-fx-debris` go down with them and lie as the heap they
  land on.

## Terrain: each zone has its own ground

The maps with real heights are in `plan.md`. The shapes are the game's own
(`src/data/missions/ground-shapes.js`) and the tile terrain drawer of Ta Prohm, Preah Vihear and
Bokor: a zone names its kit (`tiles: 'bs-road'` and so on), gives its `ground` as columns and
heights, its `platforms` with `kind: 'tile'`, its `blocks` overhead and its `moats`. A fighter
walks up a step of 8 w or less and jumps a taller one, up to 32 w; he jumps a gap of 40 w.

| Zone | Kit | Heights used (w) | What makes it not flat |
| ---- | --- | ---------------- | ---------------------- |
| Sugar-Palm Road | `bs-tile-road-…`, `bs-tile-earth-fill` | −16 (the sluice bed), 0, +16, +32; the stilt deck at +32, bamboo shelves at +48 and +64 | a road on a dike between paddies: a house deck to fight under, a walked flight, a sluice gap under a plank, a jumped block, shelves between the palms, a stream under the trunk bridge, a flight down |
| The Causeway | `bs-tile-way-…`, `bs-tile-laterite-fill` | −16 (the slumped stretch), 0, +16, +32; stone beams at +48, a shelf at +64; the gate's lintel 40 w over the floor | the gallery plinth, stone beams on pillars, a slumped stretch under raider planks, the gate terrace, the passage under the lintel, the landing steps |
| The Moat | the Causeway's kit on both landings; the decks of `bs-raft` and `bs-ferry` | 0 on every deck and both landings; the water 12 w under them | three decks with 26 w of water between them, the gaps opening and closing on the swell; raider boats a step higher alongside |
| The Courts | `bs-tile-court-…`, `bs-tile-sandstone-fill`, `bs-tile-scaffold-…` | 0, +16, +64 (the wall walk); scaffold decks at +32, +48 and +64; two lintels 40 w over the floor | a raider ramp of eight walked steps, three narrow courts, two low gates to pass under, the raised terrace by the library, a climb of scaffold decks |
| Central Platform | `bs-tile-arena-…` over the Courts' fill and faces | 0 (the court), +16 (the platform); a tipped slab's ends at +8 and +24 | walked steps at both ends, thirteen flat blocks of which twelve are three slabs that tip, sling loads overhead |

Every fight is on a flat run of seven blocks (112 w) or more. On the Moat the widest deck is ten
blocks and the next deck is a jump away. Height is for flavour, loot, short cuts and the raiders'
perches, never a wall in the middle of a fight; the low gates are closed by something to break,
not by a jump.

## Where each obstacle and breakable goes

| Thing | States | Zones | Hides a raider | What it does |
| ----- | ------ | ----- | -------------- | ------------ |
| handcart, frond heap, stone sledge (`bs-hide-road`) | 1 | Sugar-Palm Road, waves 1, 2 and 3 | the handcart and the sledge | the heap is only a heap: not every obstacle hides one, so the player keeps guessing |
| timber stack, fallen pillar blocks, crate stack (`bs-hide-way`) | 1 | the Causeway, waves 1, 2 and 3 | the timber and the crates | the fallen blocks are cover from the slinger on the stone beam |
| crate stack, sandbag wall, work table, jammed sledge (`bs-hide-court`) | 1 | the Courts | the crates and the sandbags | the table hides loot; the sledge blocks the last gateway and sends the hero up the scaffold |
| crate, water tub (`bs-breakables-crates`) | 2 | every zone, and one on each raft | no | loot or nothing |
| glazed jar, stacked pots (`bs-breakables-jars`) | 2 | Sugar-Palm Road, the Causeway, the Courts | no | loot; the jar spills water |
| rice sacks, drying rack (`bs-breakables-sacks`) | 2 | Sugar-Palm Road, the raider camps | no | loot |
| log palisade (`bs-palisade-break`) | 2 | the bridge head of the Sugar-Palm Road; the mouth of the east gate | no | closes wave 3 of each zone; opens the way on |
| gate barricade (`bs-barricade-break`) | 3 | the two low gates of the Courts | no | holds a court shut until it is broken: the fight stays tight |
| raider boat (`bs-raider-boat`) | 2 | the Moat | brings a wave | sinks when its raiders are beaten |
| drifting trunk (`bs-drift-trunk`) | 3 | the Moat | no | knocks down whoever it meets; a blow breaks it in two |
| scaffold deck (`bs-scaffold-break`) | 3 | the end of the Courts | — | breaks by itself when the zone is clear: the fall onto the platform |
| tilting slab (`bs-slab-tilt`) | 3 positions | Central Platform | — | tips under the boss's stamp and slides whoever stands on its low end; never breaks |
| sling load (`bs-fx-boss`) | 3 | Central Platform, under the gantry | — | falls where its shadow lies when the boss shakes the ground; the heap is cover from his roar |

A mynah (`bs-life-mynah`) sits on every obstacle that hides a raider and flies off half a second
before he leaps: the tell. Never broken and never stood on: the towers, the libraries, the gates
and their lintels, the maiden walls, the pedestals, the spirit house, the offerings, and the
guardians themselves.

## Left to code, not to a second run

- **The dawn.** `bs-fx-dawn` is fixed to the screen, its bright end at the left edge: 0.3 on the
  Sugar-Palm Road, 0.25 on the Causeway, 0.15 on the Moat, 0.12 in the Courts and on the
  platform. The Sugar-Palm Road's keyed layers are tinted 0.2 toward `#6a7ea0` at its first
  screen (the blue of first light) and lose the tint by its third. Far layers are faded toward
  the zone's haze colour: `#e8c8a8`, `#f0d0a0`, `#eedcb0`, `#f0dcb4`.
- **The rose of the stone.** The stone layers and tiles of the Courts and the Central Platform
  are tinted 0.1 toward `#e0907c` after the key and the palette fold. Try it against the real
  stone's photographs and raise or drop it: no paint depends on it.
- **Lamps go out as the sun comes up.** Each lit lamp is its sprite, a `bs-fx-flame` frame and a
  `bs-fx-light` disc that breathes a little. All are lit on the Sugar-Palm Road, half on the
  Causeway, and only the candles at the offerings from the Moat on.
- **Mist.** `bs-fx-mist` lies on the paddies and on the moat, one copy behind the fighters and
  one in front of their feet; `bs-fx-veil` drifts over the far layers. Both thin as the zones go
  by and are gone in the Courts, where `bs-fx-shafts` and `bs-fx-motes` take their place.
- **Hiding.** A wave marked as hiding waits behind its obstacle, drawn under it (`hideIn`, with
  the obstacle as its cover and the mynah as its tell).
- **The waking.** A kneeling guardian is dressing (`bs-guard-kneel`) until his wave. Then two
  points of `bs-fx-wake` show where his eyes are for a second, a crack line runs over him, a
  trickle of `bs-fx-dust` falls from him, the statue is taken off its pedestal and the fighter
  stands in its place (the four poses of `bs-guard-wake`). Beaten, he goes down on one knee
  where he stands and the light goes out; when the wave ends the statue is drawn on its pedestal
  again: nothing is broken. Until `wakeIn` is in the game the wave is a `hideIn` whose cover is
  the pedestal and whose tell is the two points.
- **The slabs.** Each of the platform's three slabs is drawn from `bs-slab-tilt`, turned about
  its middle by up to 8 w at each end, over its bed. A tipped slab slides whoever stands on its
  low end and settles level after two seconds. Until that is in the game the stamp is the Bayon's
  cracked `slabs` and a shockwave along the floor.
- **Falling stones.** A sling load of `bs-fx-boss` hangs from each pulley of `bs-arena-gantry` on
  a line in code. When the ground shakes, `bs-fx-dust` trickles from the block, the shadow grows
  under it, and it falls. It is hung again, by a raider's rope that nobody sees, for the next
  shake.
- **The pediment.** `bs-pediment` shows its first state until the boss steps out, its second
  while he fights, and its first again when he is drawn back into it, with the arch glow of
  `bs-fx-boss-light` over it both times.
- **Water.** `bs-moat-water` is drawn behind the rafts and its lowest rows again, see-through,
  in front of their hulls; `bs-fx-water` gives the glitter, the wakes and the splashes. The
  towers of `bs-temple-across` are drawn a second time upside down in the water, squashed to a
  third and broken by the glitter.
- **Ropes.** The ferry's rope, the hoist's rope and its counterweight's, the sling loads' ropes
  and the lantern cords run on to the screen's edge as lines in the colour of the sprite.
- **Turning wheels.** The pulley wheels and the capstan of `bs-hoist-gear` turn while the hoist
  moves; the ferry's two rollers turn while the convoy sails.
- **Leaves.** A shower of `bs-life-leaves` falls from the top of the screen at every shake of
  the boss, and now and then in every zone.
- **The tint of everything keyed**, from blue-peach on the road to clear gold on the platform.
'''
