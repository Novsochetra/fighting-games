# Made: wiring

The mission `neakPean` from its first door to its last, in the game and in the lists that name every mission.

## Files

| What              | Where                                                                                                                                      |
| ----------------- | ------------------------------------------------------------------------------------------------------------------------------------------ |
| The road          | `src/data/missions/specs/25-neak-pean.js` (root), `-grid`, `-tells`, `-exits`, one per zone                                                |
| Tests of its data | `test/unit/data/neak-pean.test.js`                                                                                                         |
| Tests of its road | `test/integration/sim/neak-pean-route.test.js`, `neak-pean-ways.test.js`                                                                   |
| Announcer         | `assets/audio/announcer/mission-21-{start,complete}.mp3`, `mission-20-complete.mp3` said again without "All clear!"                        |
| Lists             | `missions`, `lakes`, `lake-obstacles`, `moves` tests; `game.json`, `index.html`, the game's README, `docs/architecture.md`, version 1.29.0 |

The file numbers `25-` are only names; no code or test says the mission's number. In this branch it is the 21st.

## Sizes and places

| Zone     | Left | Grid pad | Way out                                                                  |
| -------- | ---- | -------- | ------------------------------------------------------------------------ |
| edge     | 300  | 4        | on foot, down to the landing                                             |
| gallop   | 1752 | 8        | the raft, lake from +104 to +1432                                        |
| causeway | 3588 | 12       | on foot                                                                  |
| pools    | 5040 | 0        | hoist, deck 80 wide at `pools(66)`, comes in at `conduit(1)`             |
| conduit  | 6492 | 4        | raft in the well, deck 96 wide at `conduit(64)`, comes in at `island(1)` |
| island   | 7944 | 8        | the door, once Sovanmacha yields                                         |

- `gridOf(pad).at(block)` is an offset from the zone's left wall; a rise is over the road's line (row 184).
- Keep level ground under both decks of a ride, and three blocks before them; the route test lands a hero on each.
- `driftOver` in the exits is when a ride goes across: only while the shaft fills the screen, or both zones slide.
- The island's first basin (`[at(1), at(9), null]`) is kept dry of the zone's water: the raft brings its own.

## Two ways through

`neak-pean-ways.test.js` walks each both ways: change a zone's ground there and run it by file. The pools' moats are spaced so
the jump clears them; the causeway's third pillar is 48 wide, or the route dips into the lake.

## Rides

Their pictures and `neak-pean-hoist.js`, `neak-pean-well.js` are the rides builder's now; my stand-ins are gone. Mine are only the
exits (`25-neak-pean-exits.js`) and the ground, gaps and basins the decks leave from and land on.

## To record later

- `scenario-pheh.json`: its run now goes on into this mission in place of "All clear"; all before that is the same. Its test fails until then.
- New runs for the mission and for Sovanmacha, through `test/support/late-scenarios.js`, once the boss and the waves are settled.
- At the join with the other missions both change again (`merge-as-25.md`).

## Weak

- The waves were chosen for the road, not yet tuned by playing: no one has fought it from end to end by hand.
- Boats from behind come only from the raft's second hold on: the jetty is too near before.
- The announcer's 21 is this branch's number; the calls for 25 lie ready in `../audio/`.
