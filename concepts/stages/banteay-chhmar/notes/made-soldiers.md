# The waking wall and its three soldiers

`stonespear`, `stoneshield` and `stonedrum` replace the stand-ins. Paths are under `apps/web/games/steel-and-dust-2/` unless they start with
`concepts/`. Shared files changed: section "The waking wall and its three soldiers" of `changed-shared-files.md`.

## How to use it

A zone names its carvings; nothing else is needed:

    wallPlaces: [
      [288, 38, 'stonespear', { facing: -1 }], // offset, height of his feet over the road's lowest line, kind
    ],
    soldiersGoHome: true,                       // with the raiders beaten they lower their arms and go home

- A wave that names one of the three wakes the nearest sleeping carving of that kind in sight. With none in sight he walks in from the edge like
  any raider. One with `ambush: 'boat'` comes by boat and steps over (the moat).
- From code: `wakeSoldier(game, { kind, near })` (`src/sim/wall/places.js`) gives the soldier, or null.
- A place needs a niche about 32 w wide and 40 w high, 20 w or more inside the screen's edge, with nothing tall standing in front of it.
- The road opens only when a soldier walking home is a carving again (`holdsTheRoad`). He walks at most 150 w and only over level ground; from
  further off, or with no place on the road (the moat), he goes as light.

## What happens

| Waking (154 ticks, 2.6 s) | 64 the seam of light runs round him, dust trickles, his eyes open; 16 half out; 12 whole; 20 leans out; 13 steps down; 20 lands on a knee with dust; 9 rises      |
| ------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Beaten                    | 10 reels, 14 kneels, 46 bows his head, 44 turns to light from the feet up, 34 the light flies home and fills his shape, 16 settles. Nobody can hit him in between |
| The fight over            | 34 lowers his arms, walks home, steps up, 36 turns back to stone                                                                                                  |

The times are in `src/data/wall-soldiers.js`.

| Who       | hp, speed | Moves                                                              | What to do                                                                                                                                                        |
| --------- | --------- | ------------------------------------------------------------------ | ----------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| spearman  | 44, 0.7   | `stoneThrust` (long, level), `stoneSweep` (high, throws down), 38% | his round shield turns one light blow, then rests 130 ticks                                                                                                       |
| shieldman | 64, 0.45  | `stoneMace` (over the shield), `stoneShove` (shield first)         | turns every light blow from the front; a heavy one, one from behind, or any while he strikes gets in                                                              |
| drummer   | 40, 0.4   | none; `wallBeat`                                                   | his rings make soldiers within 190 w 1.55 times as fast for 170 ticks (a warm edge shows who); each 4th beat wakes one more, up to 4 standing. He keeps 96 w away |

## Art

    ~/flux3-env/bin/python concepts/stages/banteay-chhmar/scripts/bc_soldiers.py [spear shield drum]   # some minutes
    ~/flux3-env/bin/python tools/pack_enemy_sheets.py stonespear stoneshield stonedrum

- `assets/sprites/enemies/stone-{spear,shield,drum}.png`: 160x96 cells, feet (72, 92), 16 colours, two sheet pixels to one w, no half-clear pixel.
  Strips are in the sprites README and `src/data/enemies/wall-sheets.js`. Heights standing: spearman 65 with his helmet, shieldman 61, drummer 65;
  sawyer 55, bearer 62.
- One body for every frame: parts cut whole from one painted pose (`bc_soldier_cut.py`, `_poses.py`), on legs drawn joint by joint
  (`_legs.py`). Wakes, cracks, light, seam and relief are pixels by hand (`_marks.py`, `_wall.py`).
- `stride` (28, 20, 16 w a round) picks the walk frame by the way gone, so a planted foot stays where it is at any speed, quickened too.
- Colours of the light: `src/art/wall-soldier-colors.js`. Drawing: `src/render/wall/` (`wall-places` the carving and what he leaves, `stone-light`
  seam, eyes and halo, `homeward` the light on its way, `beat` the rings, `stone-glow` the warm edge).

## Looked at in the real game

As strips of frames: the event in the gallery, each blow, block, hurt, a thrown fall, the walk, home as light, home on
foot, the beat, the boat, the end of the last fight, wave one and a fight in the heart whole screen.

Put right on the way: covers that hid carvings, a drummer who walked past his place, a leap from the boat like an acrobat's, eyes too small to see,
rings like loose lines, a halo with smooth round edges, a brush reset that changed every other road's recorded frames.

## Weak

- The wall and the soldiers are the same grey. In the gallery a sleeping carving is easy to miss (as it should be), but a soldier standing before the
  carved crowd is told from it by his dark outline and warm cracks alone. In the heart's light they stand out well.
- A tight place: the heart's at `at(35)` stands between a pillar and the scaffold. The gallery's six all stood free at 17:00.
- No sounds of their own: relief, crumble, heavy and the fists' swing for the drum's beat. The drum most wants a real one.
- The boats they come on in the moat were still raiders' boats when I looked; the stone ones were being made.
- Balance is a first guess: played by staged films and tests, never by a person with a pad. The drummer with two shieldmen may be long.
- The lying frames of `ko` are plainer than the rest: they show only when he is thrown into the air.
- Of the unpacked enemy sheets these three are 1.8 MB, the bearer's four 2.8. The test's
  limit is now 106 MB; one road never loads them all.
