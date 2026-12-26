# Neak Pean: direction

> **The boss is another one since 26 December 2026.** The owner looked at the boss this file was written for and chose a
> machine snake instead: the **False Naga** (`falseNaga`). Who it is, how it fights and how it ends are in
> `notes/round6/snake-brief.md` and `notes/round6/made-false-naga.md`; whatever is said below of the first boss, her fish and
> her gold no longer holds. What is said of the arena, its pools and its light still does.

What everyone who builds the mission follows. `plan.md` is the story, the beats, the respect rules
and the art list; where this file differs from it, this file wins. The look to reach is the user's
picture `concepts/stages/neak-pean-handoff/terrain-style-reference.webp`:
many heights on one screen, ragged undersides with hanging plants, caves and arches under the path,
bridges, falls, lamps, something alive everywhere. The colour and mood to reach are the six mock
screens `np-mock-*` (section "Paintings").

**In one line:** a hazy gold morning over a jade lake that you can see into, crossed behind a white
horse, to a round temple in the middle of its pools.

## 1. The user's rules

1. High quality, great composition, great colour, alive. Every pixel matters.
2. Terrain is never flat: raised platforms, drops, cliffs, overhangs, gaps, tunnels, bridges.
3. Tiles merge: no visible grid, seam, repeated mark or square patch of shade.
4. Everything is seen flat from the side. Nothing from above or in three-quarter view, except doors.
   Look at each painting before using it and reject a wrong view.
5. Nothing is cut off by a picture's edge, floats, hangs from empty air, or stands half in a wall.
   No flat black holes: what is open shows a back wall, water or the far scene.
6. No ladders, and nothing that reads as one.
7. No human faces or figures in carving, no letters, no nets, no flags
   (one exception, the user on 26 December: the lift net behind the raft and the folded nets in the canoes stay). Nothing holy is hit, stood on
   or hidden behind. No animal is ever hurt.
8. Pieces meet the ground exactly. A shelf is held by something: posts, ropes, roots, a wall.
9. Whole pixels only: one picture pixel is one world pixel in `assets/backdrops/` (never scaled by
   1.3 or 1.6, never averaged). Sprites of fighters and doors have two pixels a world pixel.

**The user's remark of 2026-12-22, 15:18, about the great tree over the stone gate** (picture: `notes/user-1-root-tree.png`): "the root, the tree over the rock is cut off and so bad." The tree was one painting, the gate another, and they met on one straight line; the painted roots stopped there and thin poles began. So, for every scene:

- A tree or a root and the stone, wall or bank it grips are one picture. No straight joint between them, no root, trunk, branch or creeper that ends on a ruler line, no root that changes its width, ink or light where one piece meets the next.
- A root comes from its trunk, bends over the edge, grips, forks, thins and ends in a point, or goes behind something that is drawn in front of it.
- A trunk's foot spreads into the ground: roots, earth, grass or stones cover the line where it stands.
- Look at every tree and root of your scene at 3x for this, before anything else. To be checked for sure: `pl-tree` (a dark flat trunk under another tree's crown), `pl-root-kerb` with `-long` and `-wide` (a level log with legs), `pool-wall-roots` (tops cut level), `cw-shore-tree` (its right end), `ed-tree-root` with `-thin` (their right ends), `roots-a` and `roots-wide` (level tops).
- The four spouts of the pools are an elephant, a lion, a horse and an **ox**, the four mouths of the holy lake Anavatapta. The lead first asked for a man: that was wrong, rule 7 stands. The ox is painted: `chatgpt/spout-ox.png`.
- `gl-gate-tree` is painted anew (26 December): `chatgpt/rework/g-landing.png`, tree, roots, bank and stones in one painting, its foot down in the lake. It is the example for all others; `chatgpt/root-gate-b` and the older ones do not come back.

**The user's rule of 2026-12-26:** "always ensure don't use dummies enemies / assets that you draw by yourself if possible as chatgpt for generate assets and you can edit (http://127.0.0.1:8791) to ensure it pixel is good. just ensure the assets is not plastic style". So, before every other rule here:

- What the player sees comes from a painting: ChatGPT's (`chatgpt/`, newest in `chatgpt/rework/`) or the mission's own (`~/ComfyUI-Shared/output/neak-pean`, `round-2/neak-pean`). A script may cut, scale, clean, recolour, tile and pack; it never draws a figure, prop, plank, pole, stone, leaf or animal, and it never makes a pose by turning or bending a cut-out arm, leg or tail.
- No stand-in while better art is on its way: a raider wears a real sheet the game has.
- Not plastic: no glossy round highlight, no smooth gradient, no flat fill between a light and a dark edge, no toy shape. Skin is matte, cloth has weave and folds, wood is split and stained with grain along the board, stone is worn with lichen, bamboo is dry with uneven joints.
- Small water and light effects of a few pixels (ripples, drops, glints, dust) may be made by code.
- What is missing goes on the list for ChatGPT, with its view, size, material and what it joins to. No painting, no prop: leave the place empty rather than draw one.

## 2. What makes this road its own

**Water you can see into.** On every other road water hides what is in it. Here the front of the
picture is a cut through clear jade water: old stones, steps, lotus stems, fish and a horse's legs are
seen under the line, paler and bluer the deeper they lie, with caustic light on them. Every screen
has water in it, at more than one height where it can: a full pool beside an empty one, a fall from
the one into the other.

**It is still.** No wind, no rain. What moves is water, light on water, birds, fish, dragonflies, a
few falling leaves, smoke going straight up. So each moving thing is worth looking at.

**Gold is kept** for the sun on the water, candles, and Sovanmacha and her fish. A golden carp on the way
says she is near.

**The light** is always from high on the upper left. The haze thins zone by zone until the hard clear
noon of the island.

## 3. Colour script (take the colours from the mocks and paintings, not from words)

| Zone     | Air                                          | Ground                                           | Water                            | Accent                                 | Feeling               |
| -------- | -------------------------------------------- | ------------------------------------------------ | -------------------------------- | -------------------------------------- | --------------------- |
| Edge     | cream-gold sky, far things pale jade in haze | rust-red laterite lit orange on top, olive grass | pale milky jade                  | marigold garlands, candles, a campfire | space, stillness      |
| Gallop   | silver-gold, the sun's road on the lake      | drowned silver-white trees, straw sandbars       | jade to teal, bright foam        | the white horse and his orange garland | speed, joy            |
| Causeway | clear white-gold, one soft light shaft       | honey-grey sandstone, moss-green under water     | turquoise, very clear            | pale gold bamboo, cream lotus          | discovery             |
| Pools    | green-gold under tall trees, cream gaps      | honey kerbs over warm brown-red brick            | bright turquoise                 | falls of white water, candles          | a garden, secret      |
| Conduit  | aqua shafts in jade shade                    | brown laterite, lit edges                        | glowing turquoise                | torches, caustics on every wall        | cool, close           |
| Island   | hard noon, blue sky, piled white cloud       | pale honey-white stone                           | deep turquoise with gold glitter | her gold                               | all the light at once |

Shade is deep jade-teal, never black and never plum. Leaves are olive, sage and deep jade, never bright
emerald (the hero's own). Never pink or purple: many paintings have plum shade, so turn it to teal or
brown when you cut. Lotus is cream-white.

Depth: far things pale, flat and near the sky's colour; the near layer darker and richer; the play
plane sharpest and with the most contrast; front pieces dark and soft in colour and out of the way of a fight. A
raider must read at a glance on every fight floor.

## 4. Names (fixed)

- Theme, backdrop id and mission key `neakPean`; constant `NEAK_PEAN`; name `Neak Pean`. It is **mission 25** (the user, 2026-12-22):
  its files begin with `25-`, and it is the last entry of `MISSION_SPECS`. Missions 21 to 24 are Phnom Da, Sambor Prei Kuk,
  Preah Khan and Beng Mealea, built at the same time in other worktrees. Never write in those worktrees, never take their file
  numbers, names or prefixes for something new, and never change what a file made for one of them does there. Until they are
  merged the game here counts Neak Pean as 21, so never write its number or index in code or a test: use
  `MISSIONS.findIndex((mission) => mission.theme === 'neakPean')`. `notes/merge-as-25.md` says how it joins the others.
- Zones, in order: `edge`, `gallop`, `causeway`, `pools`, `conduit`, `island`.
- Specs `src/data/missions/specs/25-neak-pean*.js`: `25-neak-pean.js` (root), `-grid.js`, `-tells.js`, `-exits.js`, and for
  each zone `-<zone>.js` (ground, platforms, blocks, hollows, water, waves) and `-<zone>-dress.js` (dress, lights).
- Backdrop `src/data/backdrops/neak-pean*.js`: `neak-pean.js` (the join), `-kits.js`, `-decks.js`, `-fx.js`, and for each zone
  `-scene-<zone>.js` (plate, layers, fronts, grade), `-air-<zone>.js` (ambient), `-dress-<zone>.js` (its pieces);
  rides `-hoist.js`, `-well.js`.
- Theme `src/art/painted-themes/neak-pean.js`. Art `assets/backdrops/neak-pean/` with `dress/`, `decks/`, `fx/`, `ride/`; boats
  `assets/sprites/boats/np-*.png`; road props `assets/sprites/lake/np-*.png`; doors `props/doors/neak-pean.png`.
- Tile kits `np-edge`, `np-causeway`, `np-pools`, `np-drain`, `np-isle`.
- Raiders: `diver`, `poler`, `oarsman` (Phnom Da's, already in the tree) and `prow` (ours, the Prow Bearer). Boss
  `sovanmacha`, shown as "Sovanmacha". End door `neakPeanDoor`. Entry here: `banteaySreiDoorOut`.
- Art scripts `concepts/stages/neak-pean/scripts/np_*.py`, over `np_art.py` and `np_fit.py`.

## 5. Zones and grid

`offset = blocks * 16 + pad`. A screen is 24 blocks (384 w). Row 184 of the screen is rise 0, the camera never moves up or
down, the screen's top is rise 184 and its foot is rise -32.

| #   | Zone             | Scene      | Kit                              | Left | Width | Pad | Leaves by                |
| --- | ---------------- | ---------- | -------------------------------- | ---- | ----- | --- | ------------------------ |
| 1   | Baray's Edge     | `edge`     | `np-edge`                        | 300  | 1152  | 4   | the landing, at R 0      |
| 2   | The Gallop       | `gallop`   | (banks `np-edge`, `np-causeway`) | 1752 | 1536  | 8   | ashore, at R 0           |
| 3   | Drowned Causeway | `causeway` | `np-causeway`                    | 3588 | 1152  | 12  | the island's shore, R 48 |
| 4   | The Four Pools   | `pools`    | `np-pools`                       | 5040 | 1152  | 0   | the dredging hoist, down |
| 5   | The Conduit      | `conduit`  | `np-drain`                       | 6492 | 1152  | 4   | the well raft, up        |
| 6   | The Island       | `island`   | `np-isle`                        | 7944 | 384   | 8   | the gate pavilion        |

### What the hero can do

Walks up steps of 8; jumps 56 (raiders hop 48); a gap of 2 blocks is easy, 3 is the most. Falling in deep water costs a little and
he climbs out. Fight floors: 7 to 13 level blocks on multiples of 16. Decks stand at most 48 over the floor beside them,
nothing over R 112. Under a roof 48 clear at least. A walked lower way is ground, the upper way a deck over it (`roof: true`).
No bridge is a wall: every gap has a second way through that a raider and the test bot can walk.
No level run longer than 13 blocks.

### What each screen has

- three ground heights or more, one of them reached by a jump, and one hollow, arch or overhang with its fringe over water
  or over a lit back wall;
- a perch, walkway or roof over the path that raiders use too;
- **one** focal piece, bigger or brighter than all else, on a third of the screen, and a calm place beside it;
- sky, far, middle, near, play plane and front all readable, with at least one thing taller than the hero every 100 w
  on the ground before the far layers, and small things between them: no bare top run over 48 w;
- one warm light with its pool on what stands near it;
- three moving things or more, of different kinds;
- weight in one lower corner (a front plant, a dark stone, deep water), the middle clear;
- an outline unlike the screen before it.

### The maps

`b` is a block counted from the zone's left end, `R` a rise. They are the starting point: the zone's builder improves them
in the real game and keeps the idea, the focal piece and the two walk levels.

**1 Baray's Edge.** Up over the dyke, and the whole lake opens; then down to it.

| b        | R        | What                                                                                                                                                                                                                                                  |
| -------- | -------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| -19 to 2 | 0        | Banteay Srei's door; the land side of the dyke: a red path, a spirit house with candles, sugar palms, paddies behind                                                                                                                                  |
| 3 to 7   | 8 to 40  | a worn laterite stair up the dyke; grass, a hen or two                                                                                                                                                                                                |
| 8 to 20  | 48       | **the dyke's top: the lake opens behind** (the far layer's island and tower). Wave 1. Under it the old culvert, an arch over running water with a lamp in it; a bamboo watch stage at R 96 over b 14 to 17                                            |
| 21 to 27 | two ways | **focal: the broken sluice.** Over: a plank bridge at R 48. Under: the brick channel at R 0, ankle water, a fall out of the culvert, loot; treads out on the right                                                                                    |
| 28 to 40 | 56, 64   | the second bank: a great tamarind or rain tree leaning over the lake, the raiders' fish-drying camp; wave 2 behind the upturned **dugout on trestles** (cover, an egret on its keel tells). Undercut: roots hang over water; a fishing stage at R 112 |
| 41 to 44 | 48, 32   | two ledges down, a small fall beside them                                                                                                                                                                                                             |
| 45 to 51 | 16       | the reed terrace: a brimming basin to wade, lotus, egrets; over it the veranda of a stilt hut at R 64                                                                                                                                                 |
| 52 to 72 | 8, 0     | **focal: the landing pavilion with its bronze gong**, the jetty; wave 3; as the last raider falls the gong swings and **Balaha comes over the water**                                                                                                 |

**2 The Gallop.** The Tonle Sap's lake engine: Balaha gallops ahead on the water and pulls a long bamboo raft by a rope of marigolds;
the heroes stand and fight on the raft. He is never touched. Lake from 104 to 1432, 4 screens.

- first: the jetty and stilt huts slide away, drowned silver trees go by on three planes at three speeds, the sun's road on the water;
- wave 1: raiders' rafts pulled by swimming buffalo (nobody hurts the buffalo: when a raft breaks up he swims off);
- middle: stranded fishermen on their stage wave at him, sandbar with bamboo stakes, birds go up in a white cloud;
- wave 2 from both sides; then the lotus field, everything slows and is quiet, a **gold shape passes under the raft**;
- wave 3; then the island grows, the causeway's first stones, the raft bumps the landing slab.

**3 Drowned Causeway.** Old stone standing in clear water. Water at R 12 (behind a weir: the lake itself lies at -12).

| b        | R        | What                                                                                                                                                                      |
| -------- | -------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| -9 to 3  | 0        | the landing slab; Balaha kneels, then goes                                                                                                                                |
| 4 to 7   | 8 to 32  | the stair beside **the weir**, a low white fall from the causeway's water to the lake's                                                                                   |
| 8 to 18  | 48       | the quay on two arches, light and fish under them; wave 1; a guardian-less plinth with lotus offerings                                                                    |
| 19 to 29 | water    | **stepping pillars** at R 48, 64, 48 (two blocks each, gaps of 2): sunken steps, lotus stems, fish seen under the water                                                   |
| 30 to 42 | 64       | **focal: the standing span on one great arch**, the island and its tower seen through it and over it, a drowned white tree beside it; wave 2; a raiders' lookout at R 112 |
| 43 to 53 | two ways | over: the raiders' bamboo boardwalk at R 64, one place falls. Under: the drowned embankment at R 8, ankle water, loot; treads out                                         |
| 54 to 66 | 48       | the raiders' quay: a crane, crates, a barricade; wave 3; a boat house under it with moored boats and a lamp                                                               |
| 67 to 70 | water    | the rope ferry's raft, moored: a floating deck to cross on                                                                                                                |
| 71 on    | 48       | the island's shore, the first roots of the big trees                                                                                                                      |

**4 The Four Pools.** A garden of water under tall trees. Kerbs at R 64, pools at different levels.

| b        | R        | What                                                                                                                                                                                                   |
| -------- | -------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| 0 to 8   | 48, 56   | shore, roots over old paving; wave 1                                                                                                                                                                   |
| 9 to 12  | 64       | the first kerb; **chapel one** behind, its elephant spout pours into the pool                                                                                                                          |
| 13 to 22 | pool     | **the full pool**, water at R 48; the raiders' dredging stage over it at R 64 in two halves with a gap of 2 where the spout gushes on a beat; steps, lotus and golden carp under water                 |
| 23 to 27 | 64       | the dividing wall; the lion spout pours down its far face                                                                                                                                              |
| 28 to 41 | two ways | **focal: the emptied pool.** Under: steps down to its cracked bed at R 0, a stranded boat, baskets of silt, puddles; wave 2. Over: a bamboo bridge at R 64. When wave 2 is beaten the water comes back |
| 42 to 46 | 64       | a kerb with **chapel two**, the horse spout                                                                                                                                                            |
| 47 to 56 | pool     | the central pool, water at R 48, two pedestals at R 64 to cross on; **focal: the round sanctuary with its two nagas behind, and Balaha's stone statue**                                                |
| 57 to 71 | 64       | the raiders' dredge camp: heaps of silt, sheer-legs over their pit; wave 3; the hoist (b 67 to 70)                                                                                                     |

**5 The Conduit.** Under the temple, where the water runs. A ceiling of its own shape over a floor of its own shape; openings with
shafts of daylight; caustics on every wall.

| b        | R        | What                                                                                                                                                                     |
| -------- | -------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| 0 to 6   | 48       | rubble under the broken roof, day falling in                                                                                                                             |
| 7 to 18  | 32       | the first vault, wave 1; a runnel along the floor; a raiders' torch and stacked loot                                                                                     |
| 19 to 28 | two ways | a stone lintel at R 64 over **the sump** (floor R 0, wading water, loot); a hole of light with fig roots hanging into it                                                 |
| 29 to 34 | 32       | the squeeze, ceiling at R 88                                                                                                                                             |
| 35 to 48 | 48       | **focal: the root hall**: a wall of roots with water threading down it into a lotus basin under the widest shaft of light; wave 2 (cover); a **water curtain** on a beat |
| 49 to 55 | 32 to 8  | steps down beside a small fall                                                                                                                                           |
| 56 to 69 | 16       | the cistern: pillars, still water, a boardwalk at R 64; wave 3; the well raft (b 64 to 69)                                                                               |

**6 The Island.** One screen, noon: a paved causeway at R 48 (R 32 at its right end if the door needs the height) on low arches between
two pools, water at R 16, sea-blue sky. **Focal: the sanctuary with its two nagas behind.** The boss rises out of the water behind and beside the paving.

## 6. Engine parts

Copied byte for byte from the Phnom Da session, final and tested: strip tile kits, `hollows` and `archOf`, `materials`; the `flood`
water with `floats`, `glints`, reflections and floating decks; `surfaceIn` divers; `raiderBoat`; falling planks with a rise; `loops`, `swimmers`, startled birds,
`ambience`; `exit.fights`; the wading, rising and yielding of a boss in water. How to use them:
`"$HOME/Library/Application Support/Claude/side-session-notes/local_3676a18b-6083-4a36-bbce-30aa6f02f5e3/phnom-da/guides/made-*.md"`.
**Do not edit those files** (list: `from-pd.json`); if one must change, make it one small hook to a file of ours and
write the change in `notes/changed-shared-files.md`, as the two branches merge later.

General guides: `notes/{code-mission-structure,code-render-backdrops,code-enemies-boss,code-tests-tooling,art-tiles,art-backdrops}.md`.

New, ours:

- **Basins**: `flood: { levels, basins: [[from, to, level]] }`, water of its own height between two walls; `level` may be a list, one per wave as
  `levels`; `null` is dry. So a full pool, an empty pool and the lake stand on one screen.
- **Clear water**: a theme or zone option that makes the front sheet see-through in our jade, darker with depth, so what is drawn on the road plane
  under the line is seen.
- **The puller**: a boat kind with an animal that gallops or swims ahead of it on a rope.

## 7. Paintings

- 238 raw paintings: `~/ComfyUI-Shared/output/neak-pean/np-<name>_00001_.png` and `~/ComfyUI-Shared/output/round-2/neak-pean/np-<name>-r2|-r2b_00001_.png`. Read only.
- Each is already put on its own pixels by the user's Pixelize tool and cleared of its pink ground. **Look at** the numbered sheets
  `index/<name>.png` (boxes and sizes in game pixels, list in `index.json`), not at the raw files.
- In a script: `from np_art import painting, pieces, graded, save, sheet`, `painting('edge-near')` gives the cleared picture at its own size;
  `from np_fit import shrunk, folded, onto, palette_of, fitted, toward, laid`. Shrink only with `shrunk` (whole colours, dark lines kept), after folding. Run
  with `~/flux3-env/bin/python` from the scripts folder and `PYTHONDONTWRITEBYTECODE=1`. Scenery 32 colours, dress and sprites 16, one palette a tile kit.
- Prompts and intended sizes: `prompts.md`.
- A missing picture: say so in your report, with a one-paragraph description. The lead asks ChatGPT for it.

## 8. Rules for every builder

- One worktree, many hands: `.claude/worktrees/neak-pean`. Work only there. Other worktrees are read only. Own only
  the files your brief names; in a shared list make the smallest edit and read it again just before. No commits, no stash, no checkout of files, no installs.
- Node 22 in every shell: `unset -f node npm npx 2>/dev/null; export PATH=/opt/homebrew/opt/node@22/bin:$PATH VITEST_MAX_WORKERS=2`. Run only the tests you need, by
  file. Never the whole suite: the lead runs it. The machine is shared: no more than one browser of yours at a time.
- The game runs on http://localhost:9085 (the lead keeps it up). Look at your work in it with
  `node tools/shot.mjs --port 9085 --mission neakPean --at <zone index>:<offset>[:ticks],... [--foes] --out <your folder>` and read the pictures. Never touch other ports.
- Small files (150 lines), functions of 40 lines, complexity 10, 4 parameters, plain names, blank lines between steps, comments only for a why that the code cannot say, as short
  `//` lines. No hex colour outside `src/art/`. Every part has tests: unit for its data and functions, integration where parts meet.
- Look, compare with the mock and with the user's reference, fix, look again. At least three rounds. Say honestly what is still weak.
- End with a short note in `concepts/stages/neak-pean/notes/made-<part>.md`: what files, names, sizes and anchors, how to use it, what is weak.
