# Made: the False Naga (boss `falseNaga`, sheet `falseNaga`), by FIGHT, 26 December 2026

It stands where Sovanmacha stood; her bones of a fight are kept, everything that is seen, heard and read is its own. The old boss, whole, is in
`scratchpad/unused/sovanmacha/` (`game/`, `concepts/`: code, sheet, effects, scripts, tests, her recorded run, `made-boss.md`). Her paintings (`chatgpt/rework/m-*.png`, `chatgpt/ref-sovanmacha*.png`,
`chatgpt/not-used/mermaid-*.png`) stay in the archive of the paintings, as they cannot be made again.

## Files (under `apps/web/games/steel-and-dust-2/`)

- Type, kit, sheet: `src/data/enemies/types/false-naga.js`, `boss-kits/false-naga.js`, `false-naga-sheet.js` (BODY), its boxes in `boss-bodies.js`
- Moves: `src/data/enemies/moves/false-naga-{moves,kerb,swims,overload,shows}.js`. `shows` = `[tick, strip, frame]`: which drawing stands from that tick on
- Order of the fight: `src/sim/brains/enemy/boss-beats.js`, `src/sim/bosses/beats.js`, `held-health.js`
- Body in the pools: `src/sim/bosses/false-naga-*.js`. New ones: `-plates` (a blow turned aside), `-vents` (steam, the blow-off), `-end`, `-end-frames`, `-freed` (it breaks; the water; the banner; `holdsWaterBack`)
- What it sends out: `src/sim/hazards/false-naga-*.js`
- Drawing: `src/render/fighters/false-naga*.js` (mine, but `-deep*` is HELPERS'), `src/render/fx/false-naga-*.js` (HELPERS', but `-chest` is mine)
- Sounds: `src/audio/live/false-naga-sounds.js`, 28 of them, noise, hiss, thud, scrape and a low hum only: no instrument, no melody
- Tests: `test/unit/{data,sim}/false-naga*.test.js`, `test/unit/render/**/false-naga*.test.js`, `test/integration/sim/neak-pean-{island,ending,pool}.test.js`, the run `fixtures/scenario-falseNaga.json`,
  `test/support/false-naga-{game,view}.js`

## The moves (ticks, 60 a second; damage before the difficulty; the hero has 100)

| Move                             | It winds up                                                                                   | It strikes                                                                                                   | Damage      | How to dodge                                                                                                    |
| -------------------------------- | --------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------ | ----------- | --------------------------------------------------------------------------------------------------------------- |
| Bite `falseNagaBite`             | neck back and held, 0 to 35; the servo whine at 6                                             | 36 to 41, 10 to 52 ahead of its coil, chest high                                                             | 8           | step out of its reach, or go behind its coil. Till 54 its neck lies out over the stones and can be struck there |
| Hot Shots `hotShots`             | light in its throat from 7; a mark on the stones for each from 14                             | three, at 48, 64, 80, each on its own mark                                                                   | 10          | stand between two marks                                                                                         |
| Blade Tail `bladeTail`           | the tail rises from 6 and stands in a bow over its hood 22 to 49                              | the blades at 54, 11 to 49 ahead; then a low wave runs both ways along the paving                            | 10, wave 11 | step back, then jump the wave, or stand on a slab                                                               |
| Overheated `overheats`           | always after the tail: it sags for 8, falls at 8, lies from 13                                | not at all: 110 ticks, every blow counts double, plates open, its neck and head can be struck                | 0           | this is when to strike                                                                                          |
| The Vents Blow `ventsBlow`       | only if it is beaten down to a mark while it rests: it lifts its head, pressure hisses for 33 | 34 to 39, right round its coil                                                                               | 5           | step back as it hisses                                                                                          |
| Drones `droneCall`, `droneCalls` | the hood signals; the water rings 42 ticks where they will come up                            | two a string, knee high, 24 apart; from both ends after 60%                                                  | 7 each      | jump each                                                                                                       |
| Leap `leapCall`, `leapCalls`     | the long dark shape goes once round under the water, 40 wide, the way it will leap; two tones | over the paving in 44 ticks, its shadow ahead of it; after 60% there and back                                | 14          | stand under the MIDDLE of its way: only the ends strike                                                         |
| Under the Lake `deepGlide`       | it shuts and sinks when a hero has held it in one place                                       | not at all                                                                                                   | 0           | follow the rings                                                                                                |
| The Slabs Go `slabsGo`           | at 60%, once                                                                                  | two drones under each slab carry it off; from now on water stands up in the holes 6 after each tail blow     | 9           | keep off the holes                                                                                              |
| Overload `overload`              | at 30%, once: titled; the stones boil 32 ticks before each round                              | four rounds of columns at 127, 197, 267, 331; two of six stretches stay dry, and the dry ones move on by one | 9 each      | move to the dry stretch that lights up. It hangs still between the rounds and can be struck then                |
| Burnt Out `burntOut`             | after the overload                                                                            | not at all: 150 ticks, counts double                                                                         | 0           | strike                                                                                                          |

Its plates: outside a rest a blow does 0.55 of itself, with a few hard sparks and a dull clang. Where the fight keeps its health (`marks`) the blow does nothing and rings harder.

HP 280 on its type, 504 on this mission (the mermaid had 264 and 475: its box is taller and its neck can be struck far out, so it fell too soon). Beats, marks and kept shares are the mermaid's, number for number.

## The end (ticks after the last blow)

It jolts at 1, 20 and 33 with sparks, bends; four lights go out one after the other (54 to 90); the neck falls over the kerb and strikes the stones at 123, dust and a thud; it lies still for 52, one last curl of steam;
it slides under; at 240 or so the water comes up clear in every pool, the noon goes golden, and only now the banner says **The False Naga is still / The healing water is free**; the water brings up the two slabs, 30 apart, and then the chest.
Beaten in mid leap it finishes the arc as dead weight and comes up once more; beaten under water it comes up first.

## Bot fights (`work/r6-fight/fights-real.sh 3`: three heroes, three skills, difficulty 1 and 2, three seeds: 54 fights, on the game as it is now)

|                                                                         | the mermaid | the False Naga        |
| ----------------------------------------------------------------------- | ----------- | --------------------- |
| won                                                                     | 54 of 54    | 54 of 54              |
| seconds, mean (median, least, most)                                     | 47.3        | **47.5** (45, 33, 68) |
| health it costs a fight (a hero has 100; what is won back counts again) | 94          | 88                    |
| falls dead a fight                                                      | 0.37        | 0.28                  |
| of its health lost while it rests                                       | 51%         | 54%                   |

By skill, difficulty 1: beginner 53 s, middling 46, good 42. Difficulty 2: 55, 44, 45. Most harm comes from the wave (17), the drones (16) and the columns (11). Every move is seen in nearly every fight but `leapCall` (2 of 54: they reach 60% before
the calm part comes to it, as with her; the leaps after the turn are seen in all 54).

## Where a painting still comes

`x-slap-d` (`slap` 6, 7, 8) and `x-end-c` (`end` 3, 4, 5): how they are cut in, step by step, is at the end of `snake-strips.md`. No tick and no code changes with them. After `x-slap-d` the box of the tail's blow may want fitting
(`reach.bladeTail` in `boss-bodies.js` and the same numbers in `false-naga-kerb.js`): `test/regression/bugs/boss-boxes-fit-art.test.js` says by how much. The run `scenario-falseNaga.json` is recorded again after that.

## Pixelize's review (one, 6.5 cents: the screen of the tail's bow, `work/r6-fight/review/`)

Taken: the foam along the whole edge was one even strip (its point 5): the wet places that tell of the wave stand 48 apart now, the stone shows between them.
Not taken: redraw the tail's foot and the claws (4, 6: nobody draws on the painting); a pale ring round the hero (2: his own art, the same in every mission); the far sanctuary paler, the stone horse behind its head hazier,
the water under the arch greyer, the blue bird (1, 3, 7, 8: the island's scenery, judged and closed; for the director to weigh, 3 above all: at the middle place its head lies over the pale stone horse).

## The director's pass (21:41). Where it differs from the lines above, this holds

- **Its light.** From the moment its shape swims in, the far island loses its gold in eight steps (52 ticks); it comes back with the freed water (44 ticks). Paving, great tree and gate keep their tones. `sim/bosses/false-naga-light.js`. The pictures are the island's own, toned by `np_zone_island_robbed.py`: **cut or tone the island again and this script must run after it**, a test compares their outlines.
- **The tail's blow.** It lands on `slap` 4 and goes back the way it came (`slap` 3, 2, 0), so the head no longer jumps up out of the bow. `slap` 5 to 8 are not shown any more: **`x-slap-d` is not needed**. Box `[11, -14, 34, 14]`. It keeps its side from the blow to the rest (`keepsFacing`).
- **The rest.** One column of steam as its neck comes down (the game's own `fx/steam.png` cut off its coals: `falseNagaBlow`), then a curl every 9 ticks from the top of its neck, no longer across the open vents; two sparks with each; the scene a little darker (0.56).
- **The vents' blow** throws a column on each side of it, three curls at the neck.
- **The pool at the right place** shows it again upside down while the water has lifted it (blow and rest there): `render/fighters/false-naga-mirror.js`.
- **The leap.** Two small splashes where the tail goes in after it.
- **The end.** Its lights go out in four steps with the four clicks and it falls as cold grey metal (`lightsGone`, `false-naga-cold.js`). `x-end-c` would still be a finer dead hood, but nothing burns on it now.
- **The hero** when struck keeps his colours inside a white line, on the island only.

Bot fights as above, on the game as it is now: 54 of 54 won, 47.2 s on average (difficulty 1: beginner 55, middling 45, good 41; difficulty 2: 54, 44, 44), 54% of its health lost at rest, 91 health and 0.43 falls dead a fight. Most harm: wave 17, drones 15.5, columns 14.6, tail 9.8.

`snake-fight.jpg`: ten screens of the real game at 2 times. Each move was started by hand at a chosen place, so the clocks and health bars are not those of one fight; the hint of the controls is hidden.

Pixelize's review (6.8 cents, tail's blow and rest). Taken: the steam ran as a hard white line through the open vents (5). Not taken: plates on the tail, less orange on the hood, folded blades, tail's foot, front arm (1, 2, 3, 4, 6: nobody draws on the painting, and the lead keeps it as it is); the splash hides his feet (7: it is over in 24 ticks, and is the blow he must see).

## The mend after the fresh judge (26 December, 23:00). Where it differs from the lines above, this holds

- **The bank is no refuge.** Tail, wave, rest, shots, drones and columns reach it (`sim/bosses/false-naga-bank.js`, `sim/hazards/false-naga-dry.js`). `test/integration/sim/neak-pean-bank.test.js` holds it: a hero who stands still at 248, 270, 310 or 344 is hit within ten seconds.
- **Hot shots** go only the way it faces (`sim/hazards/false-naga-spots.js`).
- **The leap** keeps its bow and leaves the last drawing out. What burns on its dark shape is laid once more over the lake (`np-island/deep-light.js`), and the shape no longer ends on a ruler line.
- **Drones** come from one side at a time: the second string 156 ticks after the first, with a signal of its own. A drone has a hot line of one pixel only while it crosses before the snake (`drone.crosses`).
- **The slabs' carriers** go before the pier and are gone when the water closes over them. `isleBreach` has no water of its own, so no patch stands at the pier's end.
- **Bite, waking, overload** step over painted poses that were there already: the largest step is 20 to 25 px, it was 30 to 46.
- **Steam**: no outline, no gloss, four tones of the lake. It starts when the neck lies down. One wisp every 18 ticks.
- **Its splash** has the tones of its wave (`falseNagaSplash`).
- **The end.** From the left and the middle place it falls to the right, on bare stones, so the head lies free; the cold metal is lighter; "+5000" stands beside it.

Bot fights, on the game as it is now: 54 of 54 won, 48.5 s on average (difficulty 1: beginner 53, middling 47, good 44; difficulty 2: 56, 46, 45), 38 s the shortest, 75 s the longest; 51% of its health lost at rest, 94 health and 0.39 falls dead a fight. Most harm: wave 17, drones 16, columns 12, leap 11 and 10.

Pixelize's review (6 cents, the small pieces at true size). Taken: the wisp was a thick chip that jumped from a blob to a strip (4: thinner, six steps, it grows and parts where it is thinnest); the column had no light side (3: four tones of the painter's own light instead of three); the drone looked like a sticker (5: the hot line is there only where it crosses the snake).
Not taken: another second and a lower fifth step of the splash (1, 2: nobody draws on the painting, and each step stands for 3 ticks).
