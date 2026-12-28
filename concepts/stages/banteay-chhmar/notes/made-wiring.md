# Made: wiring

The mission `banteayChhmar` from its first door to the west gate, in the game and in the lists that name every mission.

## Files

| What                | Where                                                                                                                                                   |
| ------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------- |
| The road            | `src/data/missions/specs/27-banteay-chhmar.js` (root), `-grid`, `-tells`, `-exits`, one per zone and a `-<zone>-dress` for its dressing and lights      |
| Colours             | `src/art/painted-themes/banteay-chhmar.js`                                                                                                              |
| The backdrop's join | `src/data/backdrops/banteay-chhmar.js`, `-scenes.js`, `-dress.js`, `-dress-make.js` (`still`, `playing`); what they join is each builder's              |
| Actors              | `types/{hive-titan,quarry-raiders,wall-soldiers}.js`, `boss-kits/hive-titan.js` in `src/data/enemies/`; the boats of `src/data/boats-banteay-chhmar.js` |
| Tests of its data   | `test/unit/data/banteay-chhmar.test.js`                                                                                                                 |
| Tests of its road   | `test/integration/sim/banteay-chhmar-route.test.js`, `-ways.test.js`, `-entries.test.js`                                                                |
| Announcer           | `assets/audio/announcer/mission-26-{start,complete}.mp3`; by `scripts/bc_announcer.py`                                                                  |
| Lists               | tests `missions`, `lakes`, `lake-obstacles`; `game.json`, `package.json` and `RELEASED` are not changed                                                 |

The file numbers `27-` are only names; no code or test of ours says the mission's number. In this branch it is the 26th.

## Sizes and places

| Zone      | Left | Grid pad | Way out                                                                    |
| --------- | ---- | -------- | -------------------------------------------------------------------------- |
| baray     | 300  | 4        | on foot, R 32                                                              |
| causeway  | 1752 | 8        | on foot, down to the quay, R 8                                             |
| moat      | 3204 | 12       | the boat, lake from `at(6)` to `at(65)`, then on foot up to R 16           |
| gallery   | 4656 | 0        | rope-way, deck 80 wide at `gallery(88)`, R 88; comes in at `yard(1)`, R 32 |
| yard      | 6492 | 4        | truck, deck 96 wide at `yard(65)`, R 32; comes in at `heart(0)`, R 48      |
| heart     | 7944 | 8        | on foot over the shields, R 32                                             |
| sanctuary | 9396 | 12       | the west gate, once the Hive Titan is beaten                               |

- `gridOf(pad).at(block)` is an offset from the zone's left wall; a rise is over the road's line (row 184).
- The road's first 300 px are level at R 0 by the terrain rules, so the way-in door stands at the foot of the bank: the hero goes up its outside
  in steps of 8 to R 48 and the plain opens before him there.
- Keep level ground under both ends of a ride; the route test lands a hero on each. The last 120 px of the sanctuary stay level: the door's steps.
- Gaps: 3 blocks at most, and what is landed on 3 blocks wide or more. The causeway's pier is `at(47)` to `at(50)`: with 2 blocks a jump went over it
  into the water.

## Two ways through

`banteay-chhmar-ways.test.js` walks eleven places both over and under, and every zone back to its start. It counts in blocks: change a zone's ground
and its row there together, and run it by file.

| Zone     | Over (deck)                                          | Under                                         |
| -------- | ---------------------------------------------------- | --------------------------------------------- |
| baray    | keel `at(20)` R 40, bridge `at(41)` R 64, carts R 40 | channel R -16, arch road R 8, the ford R 8    |
| causeway | paving `at(26)` R 64 and `at(34)` R 56               | the flat R 8                                  |
| gallery  | corbel roof R 80, two cutting stages R 80, beam R 48 | the plinth R 32, the same, the sunken bay R 0 |
| yard     | planks `at(25)` R 72 and `at(34)` R 64               | the lane R 16                                 |
| heart    | root `at(19)` R 72, shields `at(62)` R 40            | the hall R 16, the basin R 8                  |

## Names a spec uses

- Decks, `decks/<name>.png`, the width in the name: see `banteay-chhmar-decks.js`.
- Covers `hide-<name>` and what a raider needs behind them, `COVERS` in `-tells.js`. By day a myna sits on the one that hides somebody (`hideByDay`),
  under the bitten sun a gecko (`hideInDusk`). In the gallery, the yard and the heart one cover hides nobody.
- Waves: three a zone, two on the moat; `scratchpad/work/wiring/fightlog.mjs` lets the tour's autopilot fight and counts what it loses in each zone.

## Stand-ins still in place

- The way out's door is Banteay Srei's hall (`props/doors/banteay-chhmar.png`, `-out.png`, `banteayChhmarDoor` in `src/data/doors.js`).
- Both rides: `-ropeway.js`, `-incline.js` and `ride/stand-*.png`. The deck goes 236 px across the screen on the rope-way and 268 on the
  incline, and the shaft's wall goes with it (`drifts: 1`): a wall picture is at least 660 wide and lies at `x: -272`, or a strip of the plate shows
  at one side.
- The boat over the moat is the lake's `longboat`; the raiders come in `pdPunt` and `pdLongboat`.
- `glow-halo.png`, the soft round light under every lamp, is a copy of Neak Pean's.
- No file names these 21 pictures any more, so they can go: `stand-<zone>-plate.png`, `-far.png`, `-mid.png` in `assets/backdrops/banteay-chhmar/`, for
  each of the seven zones. The pictures of the dressing, the kits, the decks and the water that I made to stand in were saved over by their builders.

## To record later

- `scenario-pheh.json`: its run now goes on into this mission in place of "All clear"; its test fails until then.
- New runs for the mission and for the Hive Titan, through `test/support/late-scenarios.js`, once the boss and the waves are settled.
- At the join with missions 21 to 26: the announcer's clips (`bc_announcer.py <number> <word> <word before>`), the counts in `missions.test.js`,
  `game.json`, `index.html`, README and `docs/architecture.md`, and `entry` in the root spec, which must be the way out of the road before it.

## Weak

- The waves were chosen for the road and fought by the tour's autopilot (four heroes), not by a person. It loses most on the moat.
- The moat is short: a crossing is half a minute with both boats fought off.
