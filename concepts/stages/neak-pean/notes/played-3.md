# Neak Pean, played from end to end (3): what would spoil it for a player

Played on 2026-12-26 by the bots of `played-1.md`. "Before" is a copy of the tree from the start of this round, "now" one with every cure below.
Offsets are pixels from a zone's left edge, R is the height over the water's ground line. A bot reads the state of the game and not the picture:
nobody has played these cures with a pad yet.

## In short

- **All 60 roads are cleared** (Moss, Antler, Firefly, three strengths, Normal and Hard, three seeds: 54; Moss and Ember together: 6).
- **Nine faults found and cured,** each with a test that failed first. The worst: with two heroes, one who fell for good held the other on the same
  screen in every zone, so the road could not be finished.
- **It costs a little more on the Causeway** (about 9 health a road), as late raiders now come sooner, and there is about one more fall into the
  Pools a road, as the round pool now stays full. The Conduit costs a little less.
- Every other mission plays as it did: 35 of the 39 recorded runs pass untouched. The four that differ are the lead's to record (below).

## Numbers per zone

The same 18 roads a row, before and now, one hero. Each cell: seconds, hits taken, health lost to them, falls into deep water, health from food, deaths.

| roads          | Edge                    | Gallop                     | Causeway                   | Pools                      | Conduit                  | boss                      |
| -------------- | ----------------------- | -------------------------- | -------------------------- | -------------------------- | ------------------------ | ------------------------- |
| Normal, before | 51, 2.7, 24, 0, 8, 0.00 | 60, 3.9, 34, 1.8, 26, 0.00 | 66, 4.1, 32, 0.1, 20, 0.22 | 77, 4.2, 37, 0.3, 23, 0.17 | 75, 3.2, 26, 0, 30, 0.17 | 73, 7.6, 73, 1.4, 3, 0.22 |
| Normal, now    | 53, 2.8, 25, 0, 7, 0.00 | 59, 3.6, 31, 1.3, 23, 0.00 | 63, 4.8, 41, 0, 18, 0.22   | 77, 4.5, 42, 1.3, 22, 0.33 | 67, 2.6, 21, 0, 31, 0.06 | 70, 7.3, 68, 2.0, 3, 0.33 |
| Hard, before   | 53, 3.1, 37, 0, 6, 0.00 | 60, 4.4, 49, 1.5, 24, 0.22 | 67, 3.9, 42, 0, 21, 0.17   | 80, 4.9, 61, 0.3, 22, 0.56 | 71, 3.4, 40, 0, 32, 0.17 | 75, 7.7, 97, 1.6, 2, 0.94 |
| Hard, now      | 53, 3.2, 38, 0, 6, 0.06 | 62, 4.7, 54, 1.1, 26, 0.17 | 60, 4.4, 51, 0, 18, 0.28   | 74, 4.5, 49, 0.8, 24, 0.39 | 67, 2.8, 31, 0, 35, 0.11 | 76, 7.7, 98, 1.8, 2, 1.00 |

18 roads a row is few: a difference in deaths of 0.1 to 0.2 is one to three deaths, so luck. Two heroes (three roads a cell, both heroes together):
Normal 5.2 min, 307 health, 0.67 deaths, 9 falls (before 5.5, 276, 0.67, 7.7); Hard 5.5 min, 373, 1.67, 7.3 (before 5.5, 358, 1.67, 6).
More than half of the blows they take are the boss's.

## What was tried

| what                                                                                        | roads or cases | result now                                                                         |
| ------------------------------------------------------------------------------------------- | -------------- | ---------------------------------------------------------------------------------- |
| a hero put into every deep place in seven states (walking, struck, juggled, down, dashing…) | every 6 px     | on land again at once; 72 ticks at most, after a juggle; costs 10, 5 at the island |
| heroes thrown into deep water at random, 36 to 55 times a road, one hero and two            | 18             | all cleared, nobody hung                                                           |
| a hero struck dead at random and going on, 39 to 94 times a road                            | 18             | 16 cleared, 2 out of time at the boss, killed every few seconds                    |
| one of two heroes down for good from each zone on, either of them                           | 120            | all cleared (before: stuck in every zone but the island)                           |
| one of two heroes who stops for 5 to 15 s, 20 to 28 times a road                            | 12             | all cleared; up to 372 apart; longest without going on 10 s, a fight               |
| her last blow with the heroes left, middle, right or over the water, in 18 states           | 144            | all reach her last scene, the chest, the loot and the door                         |
| the road with every raider taken away, to see what else hurts                               | 12             | only falls into deep water                                                         |
| the real page on 9085: first minute, a partner gone, Pools 3 for two, the jetty, the end    | 5 films        | as in the simulation                                                               |

In the 120 roads of two matrices heroes fell into deep water 569 times: 10 health each, 5 at the island. Twice a hero was in again within a second, in the
Pools; never in the Gallop, where he is put back on the raft.

## Faults and cures

1. **A hero down for good locked the other in** (two heroes, every zone but the island): the camera kept both in the picture. He is now left behind
   where he lies, and gets up beside the other once the boss is beaten. Asked for by `leavesFallen` in this mission. `neak-pean-fallen.test.js`
2. **A ride stood a fallen hero up with no health.** It now waits until he goes on, or carries him lying. Same switch, same test.
3. **Raiders did not strike the second hero while the first was in the air** (no blow in 900 ticks): two brains looked at player one only. The
   river crew now looks at the hero before it. `river-crew-two-heroes.test.js`
4. **The raft left with one hero still on the jetty**, who was dragged into the water (10 health). Balaha now waits for both, 6 s at most.
   `neak-pean-gallop.test.js`
5. **Late raiders walked after a hero who ran on.** One more than 30 outside the picture now comes in at the edge the hero runs to, or behind him
   where that is barred. Longest time with nobody in sight: Pools 2 7.7 to 2.5 s, Conduit 1 4.3 to 1.2 s, Conduit 3 2.1 to 1.5 s, Causeway 3 2.1 to 1.4 s.
   Raiders standing inside each other for over 1.5 s: 30 cases to 3. `river-crew-keeps-up.test.js`
6. **After the boss a hero on the high slab ran on the spot for ever** (x 200) and never reached the door. He now hops when held up.
   `neak-pean-ending.test.js`
7. **The round pool ran dry in Pools 3.** The wave was called over the pool's bed, and a basin drains for a wave called over its bed, so heroes and
   raiders fell into a pit of 44 with hardly a way out (5 of 48 roads with a partner gone ran out of time there). It is called two blocks on now, on
   the second lotus, and the pool stays full, as its comment always said. This answers the pools painter's question too. `neak-pean-pool.test.js`
8. **The first Prow Bearer was not met alone**: in 10 of 24 roads the diver under the dugout, who belongs to the next fight, leapt out behind the
   hero. He stays hidden now while a raider who is met `alone` stands. A blow into the dugout still throws him out, dazed. `neak-pean-fights.test.js`
9. **The Oar Brute's guard was explained as "bulwarks block light hits"**, and there is no bulwark on this road. He has his own hint now, once a
   save, like the Prow Bearer. `river-raiders.test.js`

## What is left

- Nobody in sight for a little over 2 s, still: the raft's third wave 2.5 s (the drowned tree with two men on it is coming in meanwhile), Pools 2 up
  to 2.5 s, Edge 2 2.2 s (he was juggled off the screen), Conduit 2 2.1 s (the last diver lurks under water).
- Three cases in 72 of two raiders inside each other for more than 1.5 s: Causeway 1 at 439, Pools 2 at 450 and 460.
- The boss is still where most players will fall: 0.9 deaths a road on Hard, and about 175 health for two heroes. Not touched, as she is another part.
- A dead hero can lie on the bed of a pool that has filled again, until he goes on; then he is out at once.
- An idle second hero still holds the picture, as on every road for two: the first cannot go further than one screen from him.
- Faults 1 to 3 are on every other road for two heroes as well. They were not switched on there, so that those roads stay tick for tick: `leavesFallen`
  in a mission's data cures 1 and 2; 3 is cured by `heroFaced` for a mission with a `crew`.

## The recorded runs

Not recorded again. `neakPean`, `neakPeanCoop`, `sovanmacha` (pictures only) and `pheh` differ. `pheh` walks on into this road: against the committed
recording its play is the same until tick 3150, when it is already here, and all 27 of its pictures up to tick 3120 were compared call by call:
the one difference in Banteay Srei is that its boss is titled "Boss" and no longer "Final boss", as a road follows.
