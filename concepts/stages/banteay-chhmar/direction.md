# Banteay Chhmar: direction

What everyone who builds the mission follows. `plan.md` is the story, the beats, the respect rules and the art list; where
this file differs from it, this file wins. The look to reach is the user's picture `reference-terrain.webp` (in this
folder): many heights on one screen, ragged undersides with hanging plants, caves and lit arches under the path, bridges,
falling water, lamps, something alive everywhere. Its method is ours, its look is not. The colour to begin from are the six
mock screens `bc-mock-*`; go further than they do, as they are plain.

**In one line:** a bright country morning walks into an eclipse: along a carved wall that wakes, to the roof of a fallen
temple under a black sun, and out again into full day.

## 1. The user's rules

1. High quality, great composition, great colour, alive. Every detail and every pixel matters.
2. Terrain is never flat: raised platforms, drops, cliffs, overhangs, gaps, tunnels, bridges.
3. Tiles merge: no visible grid, seam, repeated mark or square patch of shade. (The mocks and the `tile-*-blocks` paintings
   show an even grid of squares: take their colours and stone, never their grid.)
4. Everything is seen flat from the side. Nothing from above or in three-quarter view, except doors. Look at each painting
   before using it and reject a wrong view.
5. Nothing is cut off by a picture's edge, floats, hangs from empty air, or stands half in a wall. No flat black holes:
   what is open shows a back wall, water or the far scene.
6. No ladders, and nothing that reads as one (two posts with rungs, a scaffold with close cross bars).
7. No letters, no nets, no flags. No blood, no bones. No animal is ever hurt.
8. **Respect.** The face towers, the many-armed panel, the relief wall, the lintels, the serpent rails, every offering stand
   BEHIND the fight, whole from start to end: never hit, stood on, hidden behind or broken. Only foot soldiers and their
   drummer step out of the wall. A beaten soldier is not killed: he turns and goes back into his panel. The Hive Titan is
   beaten, gives the sun back and bursts; he is a machine, not a carving.
9. Pieces meet the ground exactly. A shelf is held by something: posts, ropes, roots, a wall.
10. Whole pixels only: one picture pixel is one world pixel in `assets/backdrops/` (never scaled by 1.3 or 1.6, never
    averaged). Sprites of fighters and doors have two pixels a world pixel.

## 2. What makes this road its own

**The light is the story.** One sun, drawn by code, stands in the upper left of every open sky (centre about x 118, y 68 of
the 384 x 216 screen, below the status bars, radius 13), and it is eaten without a jump as the hero walks: whole at the
start of the baray, a third gone on the causeway, half at the gallery, three quarters in the yard, a thin crescent on the
heart, a black disc with a pearl crown over the sanctuary, whole again at the end. Everything answers it: the gold goes out,
shadows go hard, the flecks of light under trees become small crescents, birds fly to roost, lamps are lit, fireflies and
two planets come out.

**It is never dark.** The eclipse is a change of colour, not a loss of light. No zone goes below half brightness. Shade is
deep slate-teal, never black and never plum. A raider reads at a glance on every fight floor.

**The wall is alive.** The relief wall stands right behind the fight, and its soldiers step out of it and go back.

## 3. Colour script

| Zone           | Sun                      | Air                                                                    | Ground                                                            | Water                                        | Accent, few and strong                                      | Feeling                            |
| -------------- | ------------------------ | ---------------------------------------------------------------------- | ----------------------------------------------------------------- | -------------------------------------------- | ----------------------------------------------------------- | ---------------------------------- |
| Dry Baray      | whole, then a first bite | deep sky blue to cream at the horizon, small piled clouds, warm haze   | rust-red laterite lit orange, straw-gold grass, pale cracked clay | small jade pools left by the dry season      | marigolds, dyed silk on a rack, cooking fires               | a wide good day                    |
| Long Causeway  | a third gone             | pale silver-gold, far wall blue-grey in haze                           | honey-grey sandstone, sage moss, ochre lichen                     | jade to deep teal, cream lotus, white falls  | bamboo and tarp gold of the raiders' camp, one lamp         | the place at last, a thinner day   |
| Moat           | a third to a half        | cool silver, a road of glitter under the sun                           | the boat's grey stone                                             | teal mirror with the wall upside down        | lotus, the glint on the prow                                | wonder                             |
| Carved Gallery | half                     | pewter-silver with a peach band low down                               | grey-buff stone, rust-orange lichen, moss                         | one still dark-teal pool with a broken image | candles, the raiders' red-brown timber, crescents of light  | awe                                |
| Numbering Yard | three quarters           | steel blue above, dusty rose-gold low                                  | cream fresh-cut stone, pale sand, weathered planks                | a wheel's trough with bright falls           | amber lamps with real pools of light                        | dusk at ten in the morning         |
| Fallen Heart   | a thin crescent          | deep teal-blue, first stars, a bronze rim on every edge toward the sun | mossy dark-sage stone, pale silver fig roots                      | a black-teal mirror with stars in it         | fireflies gold-green, candles, bronze rim                   | hush                               |
| Sanctuary      | gone, then whole         | indigo-teal above, a band of burning amber all round the horizon       | pale honey stone in bronze half-light, then in white-gold day     | —                                            | the corona, his cyan lights, the two gongs; then everything | the end of the world, then morning |

Each neighbour must differ at one look, and the seven together must run like one slow breath. Leaves are olive, sage and deep
teal-green, never bright emerald (the hero's own). Never pink or purple: turn painted plum shade to slate-teal.

Depth: far things pale, flat and near the sky's colour; the near layer darker and richer; the play plane sharpest and with
the most contrast; front pieces dark, soft in colour and out of the way of a fight.

## 4. Names (fixed)

- Theme, backdrop id and mission key `banteayChhmar`; constant `BANTEAY_CHHMAR`; name `Banteay Chhmar`. The user calls it
  "mission 25"; Neak Pean holds that place (their word of the same day), and Phnom Banan is built next to it. The files are named
  `27-` after the plan, and it is the last entry of `MISSION_SPECS`. Its number may still change: **never write its number or index
  in code or a test**, use `MISSIONS.findIndex((mission) => mission.theme === 'banteayChhmar')`. Missions 21 to 26 (Phnom Da, Sambor
  Prei Kuk, Preah Khan, Beng Mealea, Neak Pean, Phnom Banan) are built at the same time in other worktrees: never write in those, never take
  their names or prefixes for something new, never change what a file taken from one of them does there.
- Zones, in order: `baray`, `causeway`, `moat`, `gallery`, `yard`, `heart`, `sanctuary`.
- Specs `src/data/missions/specs/27-banteay-chhmar*.js`: `27-banteay-chhmar.js` (root), `-grid.js`, `-tells.js`, `-exits.js`, and for each
  zone `-<zone>.js` (ground, platforms, blocks, hollows, water, waves) and `-<zone>-dress.js` (dress, lights).
- Backdrop `src/data/backdrops/banteay-chhmar*.js`: `banteay-chhmar.js` (the join), `-kits.js`, `-decks.js`, `-fx.js`, and for each zone
  `-scene-<zone>.js` (plate, layers, fronts, grade), `-air-<zone>.js` (ambient), `-dress-<zone>.js` (its pieces); rides `-ropeway.js`,
  `-incline.js`.
- Theme `src/art/painted-themes/banteay-chhmar.js`. Art `assets/backdrops/banteay-chhmar/` with `dress/`, `decks/`, `fx/`, `ride/`; boats
  `assets/sprites/boats/bc-*.png`; road props `assets/sprites/lake/bc-*.png`; doors `props/doors/banteay-chhmar.png`.
- Tile kits `bc-baray`, `bc-cause`, `bc-gallery`, `bc-yard`, `bc-heart`, `bc-sanct`.
- Raiders: the old `grunt`, `knife`, `sling`, `assassin`, `shield`, `bomber`; new `sawyer` (Stone Sawyer), `crater` (Crate Bearer).
  The wall's: `stonespear`, `stoneshield`, `stonedrum`. Boss `hiveTitan`, shown as "Hive Titan". End door `banteayChhmarDoor`. Entry on this
  branch: `preahKhanDoorOut`.
- Art scripts `concepts/stages/banteay-chhmar/scripts/bc_*.py`, over `bc_art.py` and `bc_fit.py`.

## 5. Zones and grid

`offset = blocks * 16 + pad`. A screen is 24 blocks (384 w). Row 184 of the screen is rise 0, the camera never moves up or down, the
screen's top is rise 184 and its foot is rise -32.

| #   | Zone                     | Scene       | Kit                              | Left | Width | Pad | Leaves by                            |
| --- | ------------------------ | ----------- | -------------------------------- | ---- | ----- | --- | ------------------------------------ |
| 0   | The Dry Baray            | `baray`     | `bc-baray`                       | 300  | 1152  | 4   | the ford's far bank, on foot, R 32   |
| 1   | The Long Causeway        | `causeway`  | `bc-cause`                       | 1752 | 1152  | 8   | the water stair, R 8                 |
| 2   | The Moat                 | `moat`      | (banks `bc-cause`, `bc-gallery`) | 3204 | 1152  | 12  | the wall's water gate, on foot       |
| 3   | The Carved Gallery       | `gallery`   | `bc-gallery`                     | 4656 | 1536  | 0   | the rope-way, down                   |
| 4   | The Numbering Yard       | `yard`      | `bc-yard`                        | 6492 | 1152  | 4   | the incline, up                      |
| 5   | The Fallen Heart         | `heart`     | `bc-heart`                       | 7944 | 1152  | 8   | the bridge of shields, on foot, R 32 |
| 6   | The Sanctuary of the Sun | `sanctuary` | `bc-sanct`                       | 9396 | 384   | 12  | the west gate                        |

### What the hero can do

Walks up steps of 8; jumps 56 (raiders hop 48); a gap of 2 blocks is easy, 3 is the most. Falling in deep water costs a little and he
climbs out. Fight floors: 7 to 13 level blocks on multiples of 16. Decks stand at most 48 over the floor beside them, nothing stood on
over R 112. Under a roof 48 clear at least. A walked lower way is ground, the upper way a deck over it (`roof: true`). No bridge is
a wall: every gap has a second way through that a raider and the test bot can walk. No level run longer than 13 blocks.

### What each screen has

- three ground heights or more, one of them reached by a jump, and one hollow, arch or overhang with its fringe over water, over a
  lit back wall or over the far scene;
- a perch, walkway or roof over the path that raiders use too;
- **one** focal piece, bigger or brighter than all else, on a third of the screen, and a calm place beside it;
- sky, far, middle, near, play plane and front all readable, with something taller than the hero every 100 w on the ground before
  the far layers, and small things between them: no bare top run over 48 w;
- one warm light with its pool on what stands near it;
- three moving things or more, of different kinds;
- weight in one lower corner (a front plant, a dark stone, deep water), the middle clear;
- an outline unlike the screen before it.

The status bars cover rows 0 to 52 at the left (x 0 to 160) and right (x 300 to 384) and rows 0 to 52 at x 165 to 215: no focal
piece has its head there.

### The maps

`b` is a block counted from the zone's left end, `R` a rise. They are the starting point: the zone's builder improves them in the real
game and keeps the idea, the focal piece and the two walk levels.

**0 The Dry Baray.** From the high east bank down into a dry lake, over boats that wait for rain, up to a village on its dike, down to
the ford.

| b        | R        | What                                                                                                                                                                                                                                                                                                                                                             |
| -------- | -------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| -19 to 2 | 48       | the way-in door; the east bank: red road, a spirit house with candles, sugar palms. The whole plain opens: far across it the long grey wall and five towers, small and clear under the sun                                                                                                                                                                       |
| 3 to 6   | 40 to 16 | laterite steps down the bank; the bank is undercut: roots, a swallow's nest, an old outlet arch with a candle and a pool                                                                                                                                                                                                                                         |
| 7 to 19  | 0        | the cracked bed. Wave 1. **Focal: a stranded racing boat's great prow** sticking up out of the clay, a plank shelf lashed over it at R 48 (b 14 to 17). An upturned fishing boat is the cover, a myna on it tells                                                                                                                                                |
| 20 to 26 | two ways | the old channel. Over: the upturned long boat's keel at R 32 or 40. Under: the channel at R -16, ankle water, lotus stalks, a brick culvert cave with loot                                                                                                                                                                                                       |
| 27 to 33 | 16, 40   | two ledges up the dike's foot, overhung by roots; a thread of water falls from a bamboo pipe into a jar                                                                                                                                                                                                                                                          |
| 34 to 50 | 64       | **the village on the dike.** Stilt houses, silk drying, a rice barn whose floor is a deck at R 104, fires. Wave 2. The villagers stand behind the fight: a girl points at the sun, an old man carries out a drum. b 41 to 46 the dike is open: over it a timber bridge deck at R 64, under it a laterite arch road at R 8 with a stream, ducks, loot; treads out |
| 51 to 54 | 48, 32   | down off the dike                                                                                                                                                                                                                                                                                                                                                |
| 55 to 63 | 32       | the head of the ford; wave 3 round a loaded ox cart (cover); a bamboo barricade                                                                                                                                                                                                                                                                                  |
| 64 to 71 | water    | **the ford:** three loot carts bogged to the axles, their decks the way over, the middle one gives way; two white oxen unyoked in the water beyond, tails swinging                                                                                                                                                                                               |

**1 The Long Causeway.** A stone road over deep water, dammed on one side, so that water falls through its broken places.

| b        | R        | What                                                                                                                                                                                                                                    |
| -------- | -------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| -18 to 3 | 32       | the lotus shore under big trees. Across the water, long and low in silver haze, the wall; face towers over it                                                                                                                           |
| 4 to 8   | 40 to 64 | steps up between **two great serpent heads** that begin the rails (behind the fight)                                                                                                                                                    |
| 9 to 21  | 64       | the causeway on corbel arches; through the arches water, light, lotus and the far wall. Wave 1. A fallen lump of paving under a tarp is the cover                                                                                       |
| 22 to 25 | gap      | the first break: the raiders' plank span, its middle falls                                                                                                                                                                              |
| 26 to 39 | two ways | **focal: the spillway.** Over: the deck at R 64 on its piers. Under: the mud-and-lotus flat at R 8, ankle water, a sledge, loot. Behind both, the high water of the moat pours white through three broken arches. Wave 2 on both floors |
| 40 to 44 | 32, 48   | jumped blocks up, dripping, ferns                                                                                                                                                                                                       |
| 45 to 48 | water    | the second break: open water, one drowned pier at R 56 to land on                                                                                                                                                                       |
| 49 to 62 | 56       | the end terrace, the raiders' loading place: a timber crane with a hanging stone, sledges, tarps, a lookout at R 104. Wave 3, the first Crate Bearers                                                                                   |
| 63 to 71 | 48 to 8  | the water stair down to a quay. When the last raider falls, the carved boat comes over the water and lies against it                                                                                                                    |

**2 The Moat.** The Tonle Sap's lake engine: the stone war boat carries the heroes; lake from about +104 to +1048. First: the quay slides away,
lotus fields on three planes. Wave 1: a second stone boat comes alongside and stone soldiers step over. Middle: a drowned gate tower
with four calm faces goes by, whole and mirrored, herons on it; quiet. Wave 2 from both sides. Then the wall grows, its boats and fish in
relief, and the hull bumps the water gate. The boat backs away and is a carving again. Behind him the sun is nearly half.

**3 The Carved Gallery.** The wall, an arm's length behind the fight, then above it, then its top.

| b        | R          | What                                                                                                                                                                                                                                                                     |
| -------- | ---------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| -19 to 3 | 16, 24, 32 | the water gate and its steps, water under the sill                                                                                                                                                                                                                       |
| 4 to 20  | 32         | the plinth. The wall behind in three registers, as far as can be seen; a row of pillars with half their corbel vault standing gives a roof at R 96 to run on (b 9 to 15). Wave 1: raiders, then a seam of light and **two soldiers step out of the stone**               |
| 21 to 29 | 48, 64, 80 | a fallen bay: great blocks piled up, hollow beneath with a candle and light falling in, roots and ferns                                                                                                                                                                  |
| 30 to 46 | two ways   | the plinth at R 32 and over it the raiders' **cutting stage** at R 80: red-brown timber, saws, dust in the light, a half-crated panel. Wave 2 on both                                                                                                                    |
| 47 to 52 | two ways   | the sunken bay: a pool at R 0 with the wall's broken image, loot; over it a fallen plain beam at R 48                                                                                                                                                                    |
| 53 to 74 | 32, 40     | **focal: the many-armed panel**, whole, twice a man's height, inside the raiders' frame of posts and ropes; candles and marigolds at its foot. Wave 3 with the Stone Drummer. When the winch breaks the frame falls away, the panel stands free and the soldiers go home |
| 75 to 84 | 48 to 80   | the fallen vault as a stair of blocks, a fig root through it, a gap that shows the court behind                                                                                                                                                                          |
| 85 to 95 | 88         | the wall's top: wind, a **face tower** close and calm against the pewter sky, the yard's lamps far below, the rope-way's station                                                                                                                                         |

**Rope-way ride.** The cradle slides down a slanted rope into the yard. The engine's ride goes straight; the picture behind moves across as it moves
up, so that it reads as a slant. Lamps come on below, one after another.

**4 The Numbering Yard.** Cream stones in rows, sand, planks and lamps in a steel-blue dusk.

| b        | R        | What                                                                                                                                                         |
| -------- | -------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| 0 to 6   | 32       | the landing deck at the foot of the wall; egrets cross the sky going home                                                                                    |
| 7 to 19  | 32, 24   | the sand floor, duckboards, a thatched work shed whose roof is a perch at R 80; wave 1; a sand heap with a sieve is the cover                                |
| 20 to 24 | 48, 64   | up onto the sorted stones                                                                                                                                    |
| 25 to 39 | two ways | over: planks across the tops of the stacks at R 72. Under: the lane between them at R 16, lamps, small tagged stones, loot. Wave 2. A slab on ropes at R 112 |
| 40 to 44 | 0        | the wash pit: **a big timber wheel turned by water** lifts and pours; bright falls in lamplight                                                              |
| 45 to 60 | 32       | **focal: the gantry** with its great swinging block, amber lamps on both legs; wave 3; the block swings through on a beat                                    |
| 61 to 71 | 40, 32   | the foot of the heap: tumbled stone rising out of the screen, plank rails up it, the truck                                                                   |

**Incline ride.** Up the heap's side, blocks, roots, a lit doorway; two planets, the first fireflies; bronze rims.

**5 The Fallen Heart.** The temple's middle, fallen in on itself and held by fig roots.

| b        | R        | What                                                                                                                                                                            |
| -------- | -------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 0 to 5   | 48       | the winding drum at the heap's shoulder; birds asleep in a row on a rail                                                                                                        |
| 6 to 18  | 48, 64   | the path over tumbled blocks, overhangs with roots and moss beards; wave 1; a scaffold deck at R 104                                                                            |
| 19 to 28 | two ways | over: a fig root as a bridge at R 72. Under: a fallen hall at R 16, still water, candles, crescents of light on the floor, pillars behind                                       |
| 29 to 44 | 64       | **focal: a giant fig holding a face tower in its roots**, bronze light on its edge, fireflies in its crown; a short carved wall; wave 2 with soldiers; a scaffold deck at R 112 |
| 45 to 50 | 48, 32   | down through a propped doorway, a candle in it                                                                                                                                  |
| 51 to 61 | 32       | the basin's shore; wave 3. When the last raider is down the soldiers lower their spears                                                                                         |
| 62 to 71 | water    | **the bridge of shields** over water full of stars; the sanctuary's tower mirrored                                                                                              |

**6 The Sanctuary of the Sun.** One screen: a terrace at R 32 on a lotus moulding, lit low arches under it, a gong on a pedestal at each end (R 48),
the sanctuary tower behind between two face towers, the lintel over its door an empty hollow. All round, the amber horizon. The Hive Titan.

## 6. Paintings and pictures

- 232 paintings are on their own pixels; look at the numbered sheets `/private/tmp/claude-501/s/080488854776/scratchpad/index/<name>.png`
  and at `notes/pictures.md`, which says what each is good for.
- In a script: `from bc_art import painting, pieces, graded, save, sheet`; `from bc_fit import shrunk, folded, onto, palette_of, fitted, toward, laid`. Shrink only
  with `shrunk` (whole colours, dark lines kept), after folding. Run with `~/flux3-env/bin/python` from the scripts folder and
  `PYTHONDONTWRITEBYTECODE=1`. Scenery 32 colours, dress and sprites 16, one palette a tile kit.
- Pictures ordered from ChatGPT land in `/private/tmp/claude-501/s/080488854776/scratchpad/pics/` (`strips/` for fighters, `scenery/`); the lead's notes on
  them are in `chatgpt/README.md` when they are there. Copy what you use to `concepts/stages/banteay-chhmar/chatgpt/` and read it from there.
- A missing picture: say so in your report, with a one-paragraph description. The lead asks for it.

## 7. Rules for every builder

- One worktree, many hands: `/Users/sochetranov/Documents/workspace/personal/fighting-games/.claude/worktrees/banteay-chhmar`. Work only there, with
  whole paths. Other worktrees are read only. Own only the files your brief names; in a shared list make the smallest edit and read it
  again just before. No commits, no stash, no checkout of files, no installs, no subagents.
- In every shell first: `source /private/tmp/claude-501/s/080488854776/scratchpad/tools/env.sh` (Node 22, few test workers). Run only the tests you need, by file.
  The machine is shared by six sessions: one browser of yours at a time, nothing left running.
- The game runs on http://localhost:9115 (the lead keeps it up). Look at your work in it with
  `node /private/tmp/claude-501/s/080488854776/scratchpad/tools/shot.mjs --port 9115 --mission banteayChhmar --at <zone index>:<offset>[:ticks],... [--foes] --out <your folder>`
  (ten pictures a run at most; it waits its turn) and read the pictures. Never touch other ports.
- Files of 150 lines, functions of 40, complexity 10, 4 parameters, plain full names, blank lines between steps, comments only for a why
  that the code cannot say, as short `//` lines. No hex colour outside `src/art/`. Every part has tests: unit for its data and functions,
  integration where parts meet.
- A change to a shared engine file is a small hook to a file of ours that does nothing for other roads; write it in
  `notes/changed-shared-files.md`, as the branches merge later.
- Look, compare with the mock and with the reference, fix, look again. At least three rounds. Say honestly what is still weak.
- Scratch goes to `/private/tmp/claude-501/s/080488854776/scratchpad/work/<part>/`, never into the repo.
- End with a short note `notes/made-<part>.md`: files, names, sizes, anchors, how to use it, what is weak.
