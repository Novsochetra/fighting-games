# Neak Pean, played from end to end (1)

Played on 2026-12-22, while other hands were still changing files of the game: a run
repeated later may differ a little. No file of the game was changed for this. Offsets are pixels
from a zone's left edge, R is height over the ground row, 60 ticks are a second.

## In short

- **Fair on the road, not yet at the end.** On Normal a run costs 151 health on the road and 102 at
  the boss, over 6.4 minutes. Banteay Srei costs 186 and 87 over 4.8, Koh Rong 153 and 39 over 4.6.
  The road asks what its neighbours ask; the boss asks more of a good player (84, against 47 and 23).
- **It can lock.** A raider struck while he still swims in hangs in the air for ever, and the hoist
  never opens. One road in 108 with one hero met it.
- **One raider breaks his own hint.** Whoever hits the Prow Bearer "as he swings" is parried and
  takes 20, the hardest blow of the whole road.
- **Too much quiet.** 80 s of a Normal run are stretches of over 4 s without a raider awake, against
  54 and 47 in the neighbours. The longest is 16 s.
- **New and good:** the raft chase, the limb with two raiders on it, divers who surface, the hoist
  boarders, the pool that empties, the wind in the drain. The kinds in the waves repeat too much.

## How it was played

- Own bots in the real simulation, headless, pressing only the buttons a player has: beginner
  (reacts after 24 ticks, jumps late, misses one blow in three), middling (14), good (8).
- Moss (the default), Antler (slow) and Firefly (fast), three seeds each, on Normal (what a new
  player gets) and Hard (the hardest): 54 roads. The same 54 on Banteay Srei and on Koh Rong. Six more
  roads a mission with two heroes, Moss and Ember. Together 180 roads.
- 54 more beginner, middling and good roads here only to look for raiders who hang on one spot.
- 178 of the 180 were cleared. The two that were not are both here, both in Pools wave 1, both on
  Hard: one is the lock below; the other (two heroes, a slinger left on the stage at 208) did not come
  back when played again, so it is **not explained**.
- The worst moments were then played by the same bot in the real game on port 9085, with a picture
  every 6 ticks before each hit.

A bot is not a person. It reads the game's state, not the picture, so it says nothing of what is hard
to see, and it does not learn. Trust the comparison with the two other missions more than any single
number. A fall counts as 10 health.

## Against the two earlier missions

One hero, nine runs a cell: minutes / health lost on the road / at the boss / deaths on the road / at
the boss / falls / health from food / coins / seconds of quiet in stretches over 4 s.

| mission      | difficulty | beginner                                            | middling                                           | good                                               |
| ------------ | ---------- | --------------------------------------------------- | -------------------------------------------------- | -------------------------------------------------- |
| Neak Pean    | Normal     | 7.1 / 269 / 149 / 1.44 / 1.33 / 3.6 / 70 / 161 / 77 | 5.9 / 88 / 72 / 0.11 / 0.33 / 1.6 / 62 / 176 / 78  | 6.0 / 96 / 84 / 0.00 / 0.56 / 2.6 / 73 / 203 / 85  |
| Neak Pean    | Hard       | 8.6 / 421 / 132 / 3.00 / 1.00 / 3.6 / 69 / 162 / 74 | 6.2 / 170 / 84 / 0.33 / 0.89 / 2.0 / 81 / 173 / 81 | 6.2 / 162 / 99 / 0.56 / 0.89 / 3.7 / 78 / 198 / 88 |
| Banteay Srei | Normal     | 5.3 / 271 / 151 / 1.56 / 1.22 / 0.4 / 78 / 130 / 52 | 4.5 / 143 / 62 / 0.44 / 0.56 / 0.2 / 74 / 146 / 53 | 4.5 / 145 / 47 / 0.44 / 0.11 / 0.6 / 79 / 152 / 57 |
| Banteay Srei | Hard       | 5.0 / 302 / 167 / 1.89 / 1.56 / 0.4 / 70 / 138 / 50 | 4.5 / 200 / 89 / 0.67 / 0.78 / 0.1 / 82 / 156 / 55 | 4.4 / 198 / 96 / 0.78 / 0.89 / 0.1 / 83 / 158 / 53 |
| Koh Rong     | Normal     | 5.1 / 248 / 76 / 1.11 / 0.67 / 0.6 / 88 / 150 / 40  | 4.3 / 125 / 19 / 0.00 / 0.11 / 0.2 / 83 / 150 / 51 | 4.3 / 85 / 23 / 0.00 / 0.00 / 0.7 / 61 / 152 / 51  |
| Koh Rong     | Hard       | 5.1 / 335 / 149 / 2.11 / 1.33 / 0.1 / 82 / 140 / 46 | 4.5 / 173 / 42 / 0.56 / 0.33 / 0.1 / 79 / 159 / 46 | 4.5 / 143 / 27 / 0.22 / 0.11 / 0.3 / 74 / 163 / 49 |

Zone by zone, all three skills together: seconds, health lost, deaths, health from food.

| mission, difficulty (runs) | zone 0           | zone 1           | zone 2            | zone 3           | zone 4           | boss              |
| -------------------------- | ---------------- | ---------------- | ----------------- | ---------------- | ---------------- | ----------------- |
| Neak Pean, Normal (27)     | 54, 26, 0.00, 7  | 58, 33, 0.11, 9  | 54, 32, 0.11, 19  | 74, 29, 0.19, 14 | 63, 30, 0.11, 17 | 78, 102, 0.74, 3  |
| Neak Pean, Hard (26)       | 54, 31, 0.04, 7  | 61, 64, 0.23, 11 | 59, 65, 0.38, 26  | 78, 47, 0.31, 15 | 62, 40, 0.27, 16 | 78, 109, 0.96, 3  |
| Banteay Srei, Normal (27)  | 54, 27, 0.00, 10 | 67, 36, 0.15, 18 | 62, 96, 0.52, 23  | 36, 27, 0.15, 11 | -                | 66, 87, 0.63, 15  |
| Banteay Srei, Hard (27)    | 54, 39, 0.11, 10 | 63, 46, 0.11, 20 | 59, 111, 0.74, 23 | 35, 38, 0.15, 8  | -                | 66, 118, 1.07, 16 |
| Koh Rong, Normal (27)      | 48, 28, 0.00, 11 | 52, 41, 0.07, 23 | 60, 37, 0.19, 22  | 60, 46, 0.11, 18 | -                | 54, 39, 0.26, 3   |
| Koh Rong, Hard (27)        | 51, 46, 0.15, 9  | 50, 51, 0.15, 23 | 60, 48, 0.19, 24  | 64, 72, 0.48, 19 | -                | 57, 73, 0.59, 3   |

Two heroes, three runs a cell: Neak Pean on Normal 5.3 min, 278 health, 1.33 deaths, 4.7 falls;
Banteay Srei 3.7 min, 223; Koh Rong 3.5 min, 149. The boss alone took 166 from the pair. On Hard 297
here, 323 and 219 there.

The road's shape is even: 26, 33, 32, 29, 30, then 102. Banteay Srei has a peak in its middle (96).
Here the peak only comes on Hard, in Causeway wave 2 (38 health, 0.19 deaths).

## Played again after the mending (2026-12-26)

The same bots, heroes, seeds and hands on the buttons: 54 roads with one hero, 6 with two, **all 60
cleared**. The tree has moved on since the first table (new pictures, new sheets, a new boss drawing), so
the road was also played as it stood just before these changes, with faults 1 to 4 already mended: that is
"before" here, and the fair row to compare with. A fall counts what it takes: 10, or 5 beside Sovanmacha.
Other builders were still at work, so the numbers are of a copy of the tree taken at 12:08.

One hero, nine runs a cell, in the order of the first table: minutes / health lost on the road / at the
boss / deaths on the road / at the boss / falls / health from food / coins / seconds of quiet over 4 s.

| Neak Pean      | beginner                                             | middling                                            | good                                                |
| -------------- | ---------------------------------------------------- | --------------------------------------------------- | --------------------------------------------------- |
| Normal, before | 7.2 / 334 / 130 / 2.00 / 1.11 / 2.8 / 82 / 169 / 82  | 6.0 / 127 / 84 / 0.11 / 0.56 / 3.8 / 89 / 163 / 79  | 5.9 / 88 / 69 / 0.00 / 0.11 / 3.7 / 76 / 200 / 79   |
| Normal, now    | 7.1 / 316 / 97 / 1.67 / 0.78 / 3.2 / 116 / 175 / 70  | 6.2 / 145 / 80 / 0.22 / 0.44 / 3.4 / 109 / 181 / 66 | 5.9 / 96 / 69 / 0.00 / 0.22 / 3.4 / 91 / 185 / 68   |
| Hard, before   | 7.2 / 446 / 161 / 3.00 / 1.56 / 2.6 / 80 / 156 / 82  | 6.1 / 169 / 111 / 0.22 / 1.33 / 4.1 / 88 / 171 / 78 | 6.0 / 144 / 91 / 0.22 / 0.78 / 3.4 / 81 / 198 / 84  |
| Hard, now      | 7.1 / 439 / 156 / 3.11 / 1.11 / 3.1 / 110 / 169 / 70 | 6.0 / 166 / 81 / 0.22 / 0.67 / 2.6 / 119 / 185 / 66 | 6.0 / 160 / 74 / 0.22 / 0.44 / 4.1 / 119 / 198 / 66 |

Zone by zone, all three skills: seconds, health lost, deaths, health from food.

| difficulty (27 runs each) | zone 0          | zone 1           | zone 2           | zone 3           | zone 4           | boss             |
| ------------------------- | --------------- | ---------------- | ---------------- | ---------------- | ---------------- | ---------------- |
| Normal, before            | 53, 27, 0.04, 7 | 60, 52, 0.11, 10 | 56, 43, 0.30, 22 | 72, 29, 0.15, 25 | 64, 33, 0.11, 15 | 77, 94, 0.59, 3  |
| Normal, now               | 51, 30, 0.04, 7 | 59, 53, 0.11, 26 | 58, 38, 0.15, 21 | 73, 36, 0.26, 20 | 67, 29, 0.07, 28 | 74, 82, 0.48, 3  |
| Hard, before              | 52, 43, 0.11, 7 | 61, 58, 0.30, 11 | 57, 57, 0.33, 23 | 74, 56, 0.30, 21 | 62, 39, 0.11, 18 | 80, 121, 1.22, 3 |
| Hard, now                 | 49, 44, 0.11, 4 | 58, 65, 0.19, 25 | 58, 51, 0.33, 24 | 73, 52, 0.26, 26 | 67, 43, 0.30, 35 | 75, 103, 0.74, 3 |

Over all 54 roads: health lost 326 to 313, deaths 1.83 to 1.52, food 83 to 111, falls 3.4 to 3.3, time 384 s
to 382 s. With two heroes, only three runs a cell and so mostly luck: Normal 328 to 247 health, Hard 416 to 480.

**What it says.** The boss and the quiet are better, food is right for the length, the road itself is as hard
as it was. Luck and other hands' work alone move a cell of nine runs by up to 20% on the road and 30% at the
boss: three copies of the tree with nearly the same numbers of mine gave 1.57, 1.48 and 1.52 deaths, and the
boss 89, 87 and 93 health. Trust the totals, not a single cell.

Wave by wave now, Normal and Hard and all skills together:

| wave                                             | seconds | awake mean / most | health lost | deaths | falls | food | coins | longest calm, s |
| ------------------------------------------------ | ------- | ----------------- | ----------- | ------ | ----- | ---- | ----- | --------------- |
| Baray's Edge, wave 1                             | 16      | 2.0 / 3           | 15          | 0.02   | 0.00  | 1    | 5     | 11              |
| Baray's Edge, wave 2                             | 16      | 1.8 / 3           | 11          | 0.00   | 0.00  | 1    | 2     | 0               |
| Baray's Edge, wave 3                             | 14      | 2.6 / 5           | 10          | 0.06   | 0.00  | 4    | 6     | 6               |
| The Gallop, wave 1                               | 16      | 2.2 / 3           | 11          | 0.00   | 0.39  | 4    | 7     | 13              |
| The Gallop, wave 2                               | 18      | 2.7 / 4           | 20          | 0.07   | 0.67  | 14   | 25    | 6               |
| The Gallop, wave 3                               | 15      | 2.5 / 4           | 28          | 0.07   | 0.39  | 1    | 3     | 7               |
| The Drowned Causeway, wave 1                     | 14      | 2.6 / 4           | 9           | 0.07   | 0.00  | 1    | 8     | 11              |
| The Drowned Causeway, wave 2 (new, one assassin) | 4       | 1.0 / 1           | 0           | 0.00   | 0.00  | 2    | 2     | 0               |
| The Drowned Causeway, wave 3                     | 17      | 3.3 / 5           | 24          | 0.13   | 0.00  | 9    | 7     | 10              |
| The Drowned Causeway, wave 4                     | 15      | 2.1 / 4           | 10          | 0.04   | 0.00  | 1    | 3     | 5               |
| The Four Pools, wave 1                           | 14      | 2.5 / 4           | 8           | 0.02   | 0.11  | 1    | 5     | 12              |
| The Four Pools, wave 2                           | 18      | 2.3 / 4           | 13          | 0.11   | 0.13  | 4    | 4     | 5               |
| The Four Pools, wave 3                           | 16      | 2.9 / 5           | 15          | 0.06   | 0.07  | 4    | 4     | 10              |
| The Four Pools, the lift                         | 19      | 1.4 / 2           | 8           | 0.07   | 0.00  | 2    | 4     | 7               |
| The Conduit, wave 1                              | 10      | 2.4 / 3           | 8           | 0.02   | 0.00  | 6    | 5     | 0               |
| The Conduit, wave 2 (new, one diver)             | 10      | 1.3 / 3           | 2           | 0.00   | 0.00  | 5    | 3     | 7               |
| The Conduit, wave 3                              | 18      | 2.3 / 4           | 15          | 0.07   | 0.00  | 2    | 2     | 7               |
| The Conduit, wave 4                              | 16      | 2.9 / 5           | 11          | 0.09   | 0.00  | 2    | 4     | 11              |
| The Conduit, the lift                            | 10      | 0.0 / 0           | 0           | 0.00   | 0.00  | 15   | 27    | 6               |
| The Island, Sovanmacha                           | 74      | 1.0 / 1           | 93          | 0.61   | 1.48  | 3    | 47    | 0               |

### What was done with each fault

| no.    | done                                                                                                                                                                                                                                 | what came of it                                                                                                                   |
| ------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | --------------------------------------------------------------------------------------------------------------------------------- |
| 1 to 4 | Mended and tested before this turn, checked again                                                                                                                                                                                    | No raider hung in 60 roads; blows sent back by the board 27 in the first 54 roads, now none                                       |
| 5      | Edge and Pools: the last wave starts at `at(50)` and `at(51)`. **`at(57)` was too late**: the raiders need 65 ticks to come, and a running hero covers 130 to 160 px in that time, so he was at the wall again (114 and 176 px left) | Time within 60 px of the wall: Edge 64% to 23%, Pools 85% to 27%. Held on one spot in 54 roads: Edge 16 times to 1, Pools 20 to 9 |
| 6      | He walks off both ends of the thatch and lands on the deck; the deck's own ends still stop him                                                                                                                                       | A test that failed before                                                                                                         |
| 7      | Beat 1 200 to 120 ticks, beat 3 210 to 130; Causeway `at(13)` to `at(9)`                                                                                                                                                             | Longest quiet 17 s to 13 s, all of it before the raft's first fight; before Pools wave 3 17 s to 10 s                             |
| 8      | Columns 12 to 9, her health 350 to 310, a fall in her pool 5 and not 10, four apples (20) on the raft down the well. **No ration on the island**: the paving is hers, and what lies on it is in her way                              | Boss 107 to 93 health, deaths 0.91 to 0.61. Her dance was still seen in 18 of 18 fights                                           |
| 9      | Called 190 px ahead, not 130; 12 health, not 18                                                                                                                                                                                      | See below                                                                                                                         |
| 10     | Slingers out of 4 waves; Pools wave 2 has two oarsmen, a diver and a bomber; one hidden assassin alone in the Causeway, one diver alone in the Conduit                                                                               | Thrown knives 13.2% to 8.3% of the loss                                                                                           |
| 11     | The second pair at 0.65. **Both divers stay on Normal**: one alone saved 1 to 4 health and no death, and waves here cannot differ by difficulty                                                                                      | Beginners on the hoist: 15 to 11 health on Normal, 31 to 26 on Hard                                                               |
| 12     | **Left.** The wall is a picture. The bomb measures 92 of 255 against 50 to 58 of the wall, red on teal, so it is seen; only its shape is poor (below)                                                                                | -                                                                                                                                 |
| 13     | Already so: the left end of her leap is `100`, clear of the roots. Looked at in the real game                                                                                                                                        | -                                                                                                                                 |
| 14     | Two apples and not a ration in the boy's gift                                                                                                                                                                                        | Food on the raft 10 to 25                                                                                                         |

- **The first table's unexplained road.** The slinger of Pools wave 1 stood on the ledge at 192 to 208, R40, and
  the bot jumped for ever at the stage over his head. The road was not shut; the bot was. A poler stands
  there now, and it has not come back in 240 roads.
- **The limb's number is the bot's.** It took 13 health a road before and takes 16 now, though each blow is a third
  lighter: since the raft got its new pictures the bot, safe under the thatch, runs out after the raiders'
  raft and jumps as the limb goes over. Told to stay under till it is past, he is struck 9 times in 24 roads,
  against 7 on the older raft. Whoever does as he is told is not hit.
- **Beginners** still die 0.22 times a road in Pools wave 2 and 0.22 on the hoist (0.28 before). Not eased further:
  the zone's 44 health is under the Gallop's 59.
- **Her pool** still takes 1.5 falls a fight, mostly from her own blows and not from a missed jump. They cost half.
- **Her slap** reaches 40 px since her new drawing, not 56 (in the numbers above). It still takes 7 health a fight on
  Normal and 11 on Hard, so it stays as it is.

### Still weak

- No person has played this. A bot reads the game's state and not the picture.
- The fire pot that raiders throw is a square of 7 px drawn by code in `src/render/fx/enemy-shots.js`, shared by every
  mission, while the bomber holds a round clay pot. It wants a painted one.
- A black dash of 6 by 2 px is painted into the hoist's wall (`np-hoist-shaft.png`, at 263, 528).

## Zone by zone (first time)

b / m / g is beginner / middling / good on Normal. Seconds with a raider awake, the mean of raiders
awake and the time are Normal; "most", falls, food, coins, the longest quiet and the shares count
Normal and Hard together. "On Hard" is the mean of all three skills.

### Zone 0, Baray's Edge

| wave   | seconds b / m / g | with a raider awake, s | awake mean / most | health lost b / m / g | on Hard, all three | deaths b / m / g (Hard) | falls a run | food | coins | longest calm, s | what hit him, share of the loss                                  |
| ------ | ----------------- | ---------------------- | ----------------- | --------------------- | ------------------ | ----------------------- | ----------- | ---- | ----- | --------------- | ---------------------------------------------------------------- |
| way in | 5 / 5 / 5         | 0                      | 0.0 / 0           | 0 / 0 / 0             | 0                  | 0.0 / 0.0 / 0.0 (0.00)  | 0.00        | 0    | 4     | -               | -                                                                |
| 1      | 21 / 15 / 15      | 13                     | 1.8 / 3           | 24 / 6 / 3            | 11                 | 0.0 / 0.0 / 0.0 (0.00)  | 0.00        | 2    | 5     | 7               | thrown knife 44%, pole jab 30%, knife stab 19%, knife lunge 5%   |
| 2      | 23 / 18 / 20      | 15                     | 1.7 / 3           | 14 / 4 / 7            | 11                 | 0.0 / 0.0 / 0.0 (0.04)  | 0.00        | 5    | 4     | -               | bomb 31%, fire 27%, assassin cut 12%, prow charge 11%            |
| 3      | 14 / 9 / 10       | 9                      | 2.6 / 4           | 18 / 1 / 2            | 10                 | 0.0 / 0.0 / 0.0 (0.00)  | 0.00        | 1    | 9     | 8               | diver rush 36%, oar sweep 33%, diver spear 16%, thrown knife 14% |

**Reads as:** a lone poler over the pools with a knife and a slinger; then an ambush from the boat
with fire; then divers out of the last pool. Three different fights, the third the best.

- Wave 1: the knife from the right walks into the sluice channel (372 to 384, R0, under the R56 sill)
  and runs on the spot against its left wall. **12 of 12 traced roads, 6.1 s on average**; in 6 of the
  54 roads of the scan over 10 s. A raider hops 48 and the sill is 56 up. It is in plain sight.
- Wave 3 starts at 1076, 76 px before the right wall. The hero fights at screen x 340 to 366 of 384
  and divers come up on top of him; the bots were held on one spot there 6 times in 27 runs. Banteay
  Srei's last waves leave 152 to 352 px, Koh Rong's 200 to 272.
- The jar seen past the right wall is no fault: it stands on the path to the raft and is reached once
  the gate is open. My bots ran at it too early, which adds a little to the quiet counted here.

### Zone 1, The Gallop

| wave   | seconds b / m / g | with a raider awake, s | awake mean / most | health lost b / m / g | on Hard, all three | deaths b / m / g (Hard) | falls a run | food | coins | longest calm, s | what hit him, share of the loss                                     |
| ------ | ----------------- | ---------------------- | ----------------- | --------------------- | ------------------ | ----------------------- | ----------- | ---- | ----- | --------------- | ------------------------------------------------------------------- |
| way in | 9 / 9 / 8         | 0                      | 0.0 / 0           | 0 / 0 / 0             | 0                  | 0.0 / 0.0 / 0.0 (0.00)  | 0.00        | 0    | 3     | -               | -                                                                   |
| 1      | 16 / 17 / 15      | 9                      | 2.2 / 3           | 6 / 5 / 10            | 16                 | 0.0 / 0.0 / 0.0 (0.04)  | 0.47        | 4    | 6     | 13              | a fall 41%, pole jab 33%, oar sweep 21%, pole vault 5%              |
| 2      | 22 / 17 / 17      | 11                     | 2.5 / 4           | 19 / 3 / 5            | 25                 | 0.1 / 0.0 / 0.0 (0.15)  | 0.19        | 2    | 28    | 8               | thrown knife 26%, prow swing 14%, prow charge 12%, prow counter 11% |
| 3      | 17 / 13 / 14      | 12                     | 2.4 / 4           | 31 / 6 / 14           | 23                 | 0.2 / 0.0 / 0.0 (0.04)  | 0.23        | 3    | 5     | 8               | limb 48%, oar sweep 14%, assassin cut 12%, a fall 11%               |

**Reads as:** the best idea of the road. Raiders on their own raft astern, then boarders from the water,
then the limb with two of them on it. No wave here is like one before.

- 10.4 s on average (12.8 at most) without a raider between the end of zone 0 and the first one here,
  then 7.2 and 7.9 s between waves. The chase loses its breath three times.
- The limb is 10.0 of the 17.3 health of wave 3 on Normal, 48% on both. It costs 18, is called 65 ticks
  ahead (130 px), and a beginner takes 0.89 of them a road. On the thatch, where he fights the
  perched pair, he has the least time to get down.
- Both ends of the thatch (R44) are walls nobody sees: he runs on the spot and must jump. My first
  bot, which only walked off edges, stood there for ever on 6 of 22 roads. `wadesIn`
  (`src/sim/fighters/terrain-motion.js`) sees a drop of more than a step over a lake and stops him,
  though the raft's own deck lies under it.
- Wave 1 costs 0.47 falls: he jumps at the raft astern and lands short. 10 health each, put back
  amidships at once. Fair, but it is the good bot that falls most.
- Food gives 9 against 33 lost (11 against 64 on Hard), the thinnest of the road.
- Coins: 27 in wave 2, well placed.

### Zone 2, The Drowned Causeway

| wave   | seconds b / m / g | with a raider awake, s | awake mean / most | health lost b / m / g | on Hard, all three | deaths b / m / g (Hard) | falls a run | food | coins | longest calm, s | what hit him, share of the loss                              |
| ------ | ----------------- | ---------------------- | ----------------- | --------------------- | ------------------ | ----------------------- | ----------- | ---- | ----- | --------------- | ------------------------------------------------------------ |
| way in | 10 / 10 / 10      | 0                      | 0.0 / 0           | 2 / 1 / 0             | 1                  | 0.1 / 0.0 / 0.0 (0.00)  | 0.09        | 8    | 2     | -               | a fall 100%                                                  |
| 1      | 14 / 15 / 14      | 10                     | 2.2 / 3           | 8 / 5 / 2             | 7                  | 0.1 / 0.0 / 0.0 (0.00)  | 0.00        | 5    | 6     | 12              | diver rush 36%, diver spear 29%, pole jab 25%, pole vault 6% |
| 2      | 17 / 12 / 15      | 12                     | 2.9 / 5           | 24 / 6 / 18           | 38                 | 0.0 / 0.0 / 0.0 (0.19)  | 0.00        | 8    | 10    | 7               | bomb 30%, thrown knife 21%, fire 12%, prow swing 7%          |
| 3      | 20 / 14 / 14      | 14                     | 2.1 / 4           | 24 / 4 / 4            | 19                 | 0.1 / 0.0 / 0.0 (0.19)  | 0.00        | 1    | 3     | 5               | thrown knife 43%, oar sweep 28%, pole jab 13%, fire 4%       |

**Reads as:** wading slows him and the divers use it; then the boat house with fire and blades; then the
weir with a blade out of hiding. With 19 to 26 health in food it is the best fed zone.

- Wave 2 is the road's peak: five awake, 16 health on Normal, 38 on Hard, 0.19 deaths. A good peak.
- 12 s of quiet before wave 1.
- A few falls in the way in on the raft's last stretch (0.09), nothing to change.

### Zone 3, The Four Pools

| wave     | seconds b / m / g | with a raider awake, s | awake mean / most | health lost b / m / g | on Hard, all three | deaths b / m / g (Hard) | falls a run | food | coins | longest calm, s | what hit him, share of the loss                                 |
| -------- | ----------------- | ---------------------- | ----------------- | --------------------- | ------------------ | ----------------------- | ----------- | ---- | ----- | --------------- | --------------------------------------------------------------- |
| way in   | 9 / 9 / 10        | 0                      | 0.0 / 0           | 0 / 0 / 0             | 0                  | 0.0 / 0.0 / 0.0 (0.00)  | 0.00        | 3    | 2     | -               | -                                                               |
| 1        | 13 / 10 / 15      | 9                      | 2.4 / 4           | 4 / 2 / 6             | 14                 | 0.0 / 0.0 / 0.0 (0.04)  | 0.13        | 3    | 4     | 14              | diver spear 21%, thrown knife 18%, a fall 15%, assassin cut 15% |
| 2        | 22 / 20 / 21      | 12                     | 2.4 / 4           | 22 / 13 / 12          | 18                 | 0.1 / 0.0 / 0.0 (0.23)  | 0.30        | 5    | 6     | 4               | a fall 18%, pole jab 17%, prow counter 15%, prow swing 11%      |
| 3        | 12 / 10 / 12      | 9                      | 2.3 / 4           | 7 / 1 / 2             | 7                  | 0.1 / 0.0 / 0.0 (0.00)  | 0.06        | 1    | 3     | 16              | thrown knife 35%, oar sweep 31%, pole jab 15%, a fall 11%       |
| the lift | 24 / 17 / 18      | 11                     | 1.5 / 2           | 14 / 2 / 4            | 8                  | 0.3 / 0.0 / 0.0 (0.04)  | 0.00        | 2    | 3     | 5               | oar sweep 47%, diver spear 27%, diver rush 24%, boulder 2%      |

**Reads as:** divers by the first pool; a climb down into the empty pool with prow and fire; a crowd at
the hoist; then the ride. The emptied pool works: it is another room with other rules.

- **It locks here** (see below): pool 1, wave 1.
- Wave 2 is again a hidden assassin, prow and bomber, as in zone 0 wave 2, with a poler added.
- Wave 3 starts at 1040, 112 px before the wall, after up to **16.3 s without a raider**, the longest
  quiet of the road. The bots were held on one spot 11 times in 27 runs, nearly always at 1140. Over the
  whole road that happens 39 times, in Banteay Srei 37: not more often, but 17 of ours are at these two
  walls.
- Falls: 0.5 a road over three pools. Windows for the jump, right / left in px: 25/25, 27/25, 28/30,
  32/19. Good both ways.
- The hoist: 3 of 27 Normal roads end there, all beginners. The deck is 80 px, the oarsman's sweep
  (47% of the loss) reaches 29 px before him, so with two aboard there is little room to step back, and
  the second pair jumps at 0.585 of the way, soon after the first (0.5).

### Zone 4, The Conduit

| wave     | seconds b / m / g | with a raider awake, s | awake mean / most | health lost b / m / g | on Hard, all three | deaths b / m / g (Hard) | falls a run | food | coins | longest calm, s | what hit him, share of the loss                                     |
| -------- | ----------------- | ---------------------- | ----------------- | --------------------- | ------------------ | ----------------------- | ----------- | ---- | ----- | --------------- | ------------------------------------------------------------------- |
| way in   | 2 / 2 / 2         | 0                      | 0.0 / 0           | 0 / 0 / 0             | 0                  | 0.0 / 0.0 / 0.0 (0.00)  | 0.00        | 1    | 0     | -               | -                                                                   |
| 1        | 18 / 17 / 15      | 12                     | 2.0 / 3           | 11 / 12 / 3           | 10                 | 0.0 / 0.1 / 0.0 (0.12)  | 0.00        | 12   | 7     | 9               | thrown knife 56%, prow counter 19%, knife stab 10%, prow charge 7%  |
| 2        | 25 / 19 / 15      | 17                     | 2.2 / 4           | 30 / 8 / 2            | 19                 | 0.2 / 0.0 / 0.0 (0.08)  | 0.00        | 3    | 3     | -               | bomb 41%, fire 25%, oar sweep 20%, pole jab 7%                      |
| 3        | 16 / 14 / 14      | 11                     | 2.9 / 5           | 13 / 9 / 3            | 11                 | 0.0 / 0.0 / 0.0 (0.08)  | 0.00        | 1    | 3     | 7               | prow counter 28%, thrown knife 25%, diver spear 22%, diver rush 14% |
| the lift | 10 / 10 / 10      | 0                      | 0.0 / 0           | 0 / 0 / 0             | 0                  | 0.0 / 0.0 / 0.0 (0.00)  | 0.00        | 0    | 27    | 5               | -                                                                   |

**Reads as:** the prow with a knife and a slinger in the drain; bombs in the root hall; the cistern with five
awake. Then ten seconds of raft and coins to breathe.

- Bombs and their fire are 9.4 of the 13.1 health of wave 2 on Normal, 66% on both.
- Dark on dark: Moss measures 48 of 255 in mean brightness, the wall behind him 65 and to his right 46.
  On the Edge it is 90 before 192. The small dark red bomb has the same trouble until it flashes.
- The first wave gives 12 health, the raft lift only coins.
- Squeeze, wind, drops and the lift stopped no bot.

### Zone 5, The Island

| wave       | seconds b / m / g | with a raider awake, s | awake mean / most | health lost b / m / g | on Hard, all three | deaths b / m / g (Hard) | falls a run | food | coins | longest calm, s | what hit him, share of the loss                  |
| ---------- | ----------------- | ---------------------- | ----------------- | --------------------- | ------------------ | ----------------------- | ----------- | ---- | ----- | --------------- | ------------------------------------------------ |
| Sovanmacha | 90 / 73 / 71      | 53                     | 1.0 / 1           | 149 / 72 / 84         | 109                | 1.3 / 0.3 / 0.6 (0.96)  | 1.36        | 3    | 38    | -               | water column 19%, carp 16%, wave 14%, a fall 13% |

**Reads as:** a fair duel with clear calls and the finest picture of the road. 42 to 93 s long, 58 s on
average (Banteay Srei 53, Koh Rong 42).

- The bots come to her with 53 / 82 / 73 health on Normal (beginner, middling, good) and 59 / 44 / 71 on
  Hard. Nothing to eat stands before her; Banteay Srei gives 11 there.
- **Falls: 1.37 a fight on Normal, none in either neighbour's boss fight**, 13.7 health. All 72
  falls of the 54 roads in this zone are in the 64 px gap (200 to 264). Going right the
  window for the jump is 20 px. Going back left, from R32 up to R48, it is **7 px** (264 to 270), and
  whoever falls right of the middle is put back at 274, just before that very jump.
- Water columns are the greatest cost (22 a fight, 12 each), then carp (17) and the wave (14).
- The slap (red lane) and the leap over the bridge (gold shape, ring, 66 ticks of circling) are well
  called. The leap at the left end is not: see the pictures.

## What locks, and what does not

**A lock, proven.** On Hard, beginner, seed 2, a slinger still coming in was struck over pool 1. He has
hung there since, in `juggle`, at 343, R28. One raider may be left behind, so waves 2 and 3 ran; but
the last wave needs nobody standing. All others were beaten at tick 17040, the camera stood at 768 to
1152, and at tick 30000, 216 s later, the hoist was still shut. Only leaving the mission helps.

Why: `swimIn` (`src/sim/hazards/flood.js`) sets `y` to the swimming depth on every tick for whoever is
still `entering`, whatever happens to him. Struck and in the air, he never lands, so his entrance never
ends, so he swims for ever. Set up by hand with a slinger in the air at 300: with `entering` true he
hangs at R28 after 799 ticks and has 28 health; with it false he drowns within 30, as he should.

Seen on 1 of 108 roads with one hero. A person who likes to throw raiders into the pools may meet it more often.

**No lock:** the other camera stops, both lifts, the door to the drain, the well, the emptied pool while
it fills, and the wind. 107 of 108 roads with one hero passed them all; one of these was cut off by my own
tick limit in the last second of the boss.

## The Prow Bearer's parry

`prow-probe.mjs` struck him from the front in each tick of his moves. In all 5 striking ticks of his
swing and all 30 of his charge, light, low and heavy blows alike are parried: gold star, "PARRY!", the
hero reels for 30 ticks and a "Counter" of 20 (27 on Hard) follows. The hint on the screen at that
moment says: "The prow board stops light hits: jump over it, or hit as he swings".

It is a clash of names. `isParrying` (`src/sim/bosses/guard-counter.js`) asks for any `move.guard`; that
was the ox boss's `guard: { glintAt: 14 }`. The prow's `guard: 20` and `guard: true` mean "the board is
up". So he borrows the ox's counter, drawn as a curved gold slash that does not look like his board.

32 counters in 60 roads, 752 health, 4.6% of all; first in Pools wave 2 on Normal, and 28% of Conduit
wave 3. No other blow of a common raider in the three missions is over 14 on Normal.

## The ten worst moments, looked at in the real game

Pictures are in `work/play/film/`.

| moment                                       | can he see what hit him                                                                                                                                                                             | picture                         |
| -------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------- |
| Prow's counter on the bamboo deck, 20        | He sees it, and it is not what he was told: a gold star, then a curved blade out of nowhere                                                                                                         | `crop3.png`, rows 1, 2          |
| The limb on the thatch, 18                   | Yes: large and pale, though before a light sky, and it comes at 2 px a tick while he fights the two on it                                                                                           | `crop3.png`, row 3              |
| Sovanmacha leaps out at the left roots, 14   | **Hardly.** Her shape under the arch is some 15 px of dull gold between lily leaves and the name bar, her ring is cut by the screen's edge, and the strip under his feet is dark red on brown roots | `crop2.png`                     |
| Water columns, 12                            | Yes: they rise one after the other and he sees them come                                                                                                                                            | `s5.jpg`, row 4                 |
| Carp over the reeds, 7                       | Yes, gold on blue; with his own green reeds before them less so                                                                                                                                     | `s5.jpg`, row 2                 |
| Her push, 8                                  | Yes, but close: she stands over him with little to see beforehand                                                                                                                                   | `s5.jpg`, row 1                 |
| Bombs in the root hall, 7 to 12              | The bomber yes, the bomb late: dark red on dark teal, about 7 px                                                                                                                                    | `crop1.png`, `s3.jpg`           |
| Prow's charge in the empty pool, 11 (Hard)   | Yes: he turns red before it                                                                                                                                                                         | `s6.jpg`, row 2                 |
| Two on the hoist, 12 and 15 (Hard)           | Yes, both turn red; there is just no room, and one hides the other                                                                                                                                  | `s6.jpg`, rows 4, 5             |
| Thrown knives on the Edge and in the pool, 8 | Yes                                                                                                                                                                                                 | `e1/sheet.jpg`, `s6.jpg`, row 1 |

The black assassin before the black Moss, under the thatch and on the horse, takes a moment to tell
apart; the green edges save it. In the frames looked at no figure, tree or wall ended on a ruler line or
floated, but this was a look at fights, not a search for cuts.

## Does each wave play differently

Three waves a zone against four in the neighbours, whose fourth is one hidden raider as a surprise; Neak
Pean has none. The ground makes the difference here, not the crowd: a hidden assassin, prow and bomber
come in zone 0 wave 2 and again in zone 3 wave 2, and a slinger in 10 of 15 waves. Thrown knives are
11.7% of all health lost, the most of any blow.

## Food and coins

Food gives 62 to 73 health a Normal road, against 61 to 88 in the neighbours, over a road a third longer.
It lies well in zones 2 to 4 and thin on the raft (9) and before the boss (0). Coins: 161 to 203, more than
the neighbours' 130 to 152, right for the length.

## The faults, worst first

| no. | weight | place                                     | change                                                                                                                                                                             |
| --- | ------ | ----------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 1   | high   | Pools, every raider who swims in          | In `swimIn`, only one who is not `airborne` and not struck swims; a struck one ends `entering` and `swims` and goes to `meetWater`. A regression test with a slinger struck at 300 |
| 2   | high   | Prow Bearer, everywhere                   | `isParrying` only for `move.guard?.glintAt !== undefined`; his board then blocks and nothing else                                                                                  |
| 3   | high   | Island gap, 200 to 264                    | Moat and basin `at(12)` to `at(15)`, 48 px, with the R40 step of the ground as the landing (the painted bank moves with it); put the fallen back at the bank he came from          |
| 4   | high   | Edge, sluice channel at 368 to 384        | Its floor from R0 to R16                                                                                                                                                           |
| 5   | middle | Edge wave 3, Pools wave 3                 | Edge `at(67)` to `at(57)`, divers at `at(61)` and `at(66)`; Pools `at(65)` to `at(57)`                                                                                             |
| 6   | middle | Both ends of the thatch                   | `wadesIn` lets him go where the floor under him is a deck                                                                                                                          |
| 7   | middle | Quiet on the raft and before Pools wave 3 | Beat 1 `ticks` 200 to 120, beat 3 210 to 130; Pools as in 5                                                                                                                        |
| 8   | middle | The boss's cost                           | Columns 12 to 9, a ration of 20 at the island's start; her health stays until 3 is played                                                                                          |
| 9   | middle | The limb                                  | `warns` 130 to 190, its own damage of 12                                                                                                                                           |
| 10  | middle | The waves' kinds                          | Pools wave 2: two oarsmen, a diver and a bomber; slingers out of 4 of the 10; one hidden lone raider each in zones 2 and 4                                                         |
| 11  | middle | Hoist                                     | The second pair at 0.65, and one diver on Normal                                                                                                                                   |
| 12  | middle | Root hall, 430 to 580                     | The wall behind the walk 25 to 30 lighter, a pale rim of 1 px and a longer spark on the bomb                                                                                       |
| 13  | low    | Her leap at the left roots                | The strip in the gold of her other mark, and no leap mark left of `at(5)`                                                                                                          |
| 14  | low    | Raft, food                                | One more ration of 15 in wave 2's crate                                                                                                                                            |

The changes are proposals from measured numbers. What was done with each, and what came of it, is in
"Played again after the mending" above.
