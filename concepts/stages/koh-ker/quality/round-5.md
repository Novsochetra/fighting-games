# Koh Ker (mission 17): quality round 5

Reviewer: the same independent Fable reviewer. Date 2026-12-09. Build: worktree
`.claude/worktrees/koh-ker`, played in the real game on port 8885 in a new tab, its art loaded
past the cache. A short round: the round-4 bug, every zone join, the rides once, and the Upper
Tiers scored again. Shots are in `round-5/`.

## Verdict: passed

Every zone and the rides are at 8 or more on all six marks. Nothing cut off, floating or broken
was found.

## Final table (round 4 in brackets where a mark moved)

| Zone        | Environment | Composition | Visual effects | Lighting | Colour grading | Tile map and terrain |
| ----------- | ----------- | ----------- | -------------- | -------- | -------------- | -------------------- |
| Jungle Road | 8.5         | 8           | 8              | 8        | 8              | 8                    |
| The Moat    | 9           | 8.5         | 8              | 8        | 8.5            | 8                    |
| Lower Tiers | 8           | 8           | 8              | 8        | 8              | 8                    |
| Upper Tiers | 8.5 (8)     | 8 (7)       | 8              | 8        | 8 (7.5)        | 8                    |
| The Summit  | 8.5         | 8           | 8.5            | 8        | 8              | 8                    |
| Three rides | 8           | 8           | 8              | 8        | 8              | 8                    |

Known exceptions, noted and not scored against: the boss, the Lurker and the Porter are stand-in
sprites; the announcer clips are stand-ins; the grade jumps at the zone swap on a ride.

## What was checked

| Check                                                     | Result                                                                                                                       | Shots                                                                             |
| --------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------- |
| Round 4's bug: Lower Tiers' far layers in the Upper Tiers | gone: storm sky and the bleached wall only, on arrival, over the bridge and at the mast                                      | `z4-live-arrive`, `z4-live-350`, `z4-live-560`, `cam-4656`, `cam-4950`            |
| Jungle Road, first and last camera, and the way out       | clean; the forest stops behind the first forest giant, the pyramid's pale tip shows once more through the last gap before it | `cam-0000`, `cam-0300`, `cam-0876`, `cam-1000`, `cam-1100`, `z1-live-exit-1300`   |
| Road → Moat                                               | clean at every camera across the join                                                                                        | `cam-1180`, `cam-1260`, `z1-live-exit-1400`, `z2-live-1560`                       |
| The Moat, first and last camera                           | clean; the pyramid's wall and towers behind the hoist                                                                        | `cam-1560`, `cam-2520`, `z2-live-last`                                            |
| Moat → Lower Tiers (hoist ride)                           | clean from the first tick to the landing; no moat water on the first terrace                                                 | `ride1-hoist-020` … `-416`, `-end`, `z3-live-arrive`, `z3-live-first`, `cam-3204` |
| Lower Tiers, last camera                                  | clean                                                                                                                        | `cam-3972`, `z3-live-last`                                                        |
| Lower → Upper Tiers (pedestal ride)                       | clean, the pedestal's top flush with the paving at the open edge                                                             | `ride2-pedestal-020` … `-416`, `-end`                                             |
| Upper Tiers, last camera                                  | clean                                                                                                                        | `cam-5240`, `cam-5424`, `z4-live-last`                                            |
| Upper Tiers → Summit (last ride)                          | clean                                                                                                                        | `ride3-last-100`, `-205`, `-214`, `-end`, `z5-live-arrive`, `cam-6108`            |

Not looked at again this round, their marks carried over from rounds 2 to 4: the hide ambushes,
the mast's bolt, the boss in both phases, and the Lower Tiers' shadows.

## For later, not blocking

- Terrain is at 8, not above: outside the set pieces most screens are one walk line with
  perches. A 9 would need two walkable levels on one screen for longer stretches.
- Each forest giant at the Road → Moat join hides the hero for about 25 px; no fight happens
  there.
