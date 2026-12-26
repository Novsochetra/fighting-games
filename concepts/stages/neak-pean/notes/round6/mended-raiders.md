# The raiders mended (27 December, 01:20)

Board, before left and after right, from the running game: `mended-raiders.jpg`. The Prow Bearer strip by strip, at 3 times: `prow-before-after.jpg`. The judge's list is `judged-raiders.md`.
The moments on the board are picked, and before and after are not the same tick (the causeway not the same run either); the numbers below are the proof.

## The judge's faults that were ours

1. Dummies: much better, not gone. Raiders take turns to strike, the others come on and draw back, a light one leaps over the hero to his free side, throwers have a clock of their own. Never struck on a hero who stands still: 11 of 130, before 26 of 129. The Prow Bearer still strikes seldom there (8 of 15 not once in 700 ticks, as before).
2. One in another: better, not cured. 15.5 % of the fight on a hero who stands still, before 24.1 %; 8.9 % on one who fights, before 10.4 %. What is left: they pass through each other on the way, and on the pools' small plinths two stand close.
3. The swing: cured. Nine painted poses, the paddle goes up, over and down.
4. White trail line: cured for the whole crew on this road (`plainBlows`).
5. Swing in other colours than the walk: cured, one table of colours for all his strips.
6. The thrown knife: cured with a new painting, bright steel with a wooden grip that turns over.
7. The leap: cured with a new painting: he pushes off, flies with his feet up, lands low.
8. The charge: cured with new paintings: man and board lean into it, the feet run, dust where a foot is put down. With a cracked board he still runs and leaps with it upright (see "Not good yet").
9. Knocked down but alive: cured. Man, board and paddle fly each on its own arc, and lie before he gets up.
10. The falling board: cured. It stops at its lower corner, tips over and lies down.

4 and 5 are the Pools' artist's, 7 the Gallop's, 14 the Conduit's.

The divers' reeds: new painting, three stalks (hollow, bent, dry blade) in olive, none black.

## Measured

The untouched game against the game now, by the same script and seeds. A second is 60 ticks.

Hero stands still, every wave, 3 runs of 700 ticks:

|              | blows in 600 ticks | never struck       | longest wait, mean | stood at most |
| ------------ | ------------------ | ------------------ | ------------------ | ------------- |
| poler        | 1.38 -> 1.64       | 7 -> 1 of 33       | 386 -> 335         | 464 -> 151    |
| diver        | 2.35 -> 2.93       | 3 of 54 -> 0 of 55 | 312 -> 229         | 227 -> 201    |
| Prow Bearer  | 0.50 -> 0.65       | 8 -> 8 of 15       | 480 -> 482         | 136 -> 127    |
| oarsman      | 1.01 -> 1.31       | 5 -> 2 of 18       | 383 -> 364         | 294 -> 95     |
| fire thrower | 0.94 -> 2.81       | 3 -> 0 of 6        | 405 -> 209         | 468 -> 145    |
| slinger      | 3.28 -> 3.28       | 0 -> 0 of 3        | 182 -> 168         | 189 -> 62     |

He is struck 4.2 times a wave, before 3.2, and loses 35, before 26.

Hero fights (a script plays him), Edge, Causeway, Pools and Conduit, 16 runs each:

|              | blows in 600 ticks | never struck           | longest wait, mean |
| ------------ | ------------------ | ---------------------- | ------------------ |
| poler        | 1.41 -> 1.38       | 61 -> 58 of 191        | 289 -> 330         |
| diver        | 2.00 -> 2.40       | 95 of 342 -> 78 of 341 | 218 -> 214         |
| Prow Bearer  | 1.13 -> 1.07       | 28 -> 24 of 80         | 400 -> 429         |
| oarsman      | 1.23 -> 1.46       | 47 -> 21 of 144        | 382 -> 418         |
| fire thrower | 1.46 -> 1.70       | 13 of 31 -> 7 of 32    | 243 -> 284         |
| slinger      | 1.43 -> 2.09       | 8 -> 0 of 16           | 181 -> 184         |

- **Here the longest wait did not get shorter**, for five of the six it is a little longer.
- **The road is harder**: hits 205 -> 278, damage 1623 -> 2315 (+43 %), deaths 0 -> 1 in 64 runs. Gallop and Island: hits 179 -> 194, deaths 3 -> 3 in 32.
- One number turns it: `turns.takes` in `25-neak-pean-crew.js`, now 0.1. At 0.05: damage +21 %, no death, but 229 never struck instead of 188, and the poler slower (1.30) than before.
- Never more than two strike at once: 0 ticks, before 16 (and 14 in fewer runs of Gallop and Island). One who leapt out of hiding used to strike as he landed whatever the others did; on this road he now only lands if two strike already (`leap-down.js`).

## Pictures

| Picture                                      | What was wrong                                                                              | What it is now                                                                                                                                                |
| -------------------------------------------- | ------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `sprites/enemies/prow.png`, `packed/`, atlas | three poses in the swing, one hop pose, a crouch on rails, upright board, one falling board | plain cuts of `p-hop`, `p-rush-b`, `p-rush-b-2`, `p-board-c`; one light laid over a whole painting where its colours differed (`Pose.light`), nothing redrawn |
| `sprites/fx/npKnife.png`                     | a dull purple bar                                                                           | `np-knife-turn.png`                                                                                                                                           |
| `sprites/fx/npReed.png`                      | black strokes, one stalk for all                                                            | three stalks of `np-reed-tell.png`                                                                                                                            |

`p-rush-b` drew the lifted board too short, so its three lifted poses are from `p-rush-b-2`. `boarders.png` is as it was. Moved out, not deleted: `scratchpad/unused/r6-raiders/`. Untouched originals: `scratchpad/work/r6m-raiders/before/`.

## Pixelize's reviewer (one review, 7.1 cents, 7 points)

- 2, 3, 4, the paddle is grey in the leap: taken, the painting is warmed as a whole.
- 1 and 7, knife and reeds look coarse: not taken. It saw them at double size; in the game every shot lies on the one-pixel grid.
- 5 and 6, the paddle's shaft is short in the wind-up: right, not taken. It is the painter's drawing, and nothing is drawn on a raider; a new painting would cure it.

## Checks

433 tests by name: 429 pass. The 4 that fail are recorded runs that are to be recorded last: `neakPean`, `neakPeanCoop`, `falseNaga` (its pictures) and `pheh`, which differs from the moment it walks on into this road. The other 35 runs are the same tick for tick.

## Not good yet

- With a cracked board he runs and leaps with it upright: the leaning poses exist only with a whole board. Cure: `p-rush-b-2` and `p-hop` painted with the cracked and the split board.
- The Prow Bearer against a hero who stands still, and the crowd on the pools' plinths (above).
- The dust under his feet is code (a few pixels each): there is no painted puff of this road's sand.
- Not tried on a phone.
