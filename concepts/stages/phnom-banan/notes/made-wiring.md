# Made: the mission's wiring

The mission plays from the river to the end of the road: `test/integration/dev/tour/phnom-banan-autopilot.test.js`
has the autopilot walk it, and fight it to the Bat Mother's bow. It takes about five minutes.

## Files

- Specs, `src/data/missions/specs/26-phnom-banan*.js`: the root; `-grid` (blocks to offsets: `at`, `floors`, `spans`);
  `-tells` (covers, `cover()`, `hide()`); `-exits` (the fall, the hoist); a file a zone; `-cliff-path`;
  `-shrine-roof`, `-deep-roof`; `-<zone>-dress` (the dressing, still empty where no scene builder has been).
- Theme `src/art/painted-themes/phnom-banan.js`, backdrop join `src/data/backdrops/phnom-banan.js`.
- Announcer: `assets/audio/announcer/mission-22-start.mp3`, `mission-22-complete.mp3`.
- Tests: `test/unit/data/phnom-banan.test.js`, `phnom-banan-props.test.js`; `test/integration/sim/phnom-banan-route.test.js`,
  `phnom-banan-ways.test.js`, `bridge-boats.test.js`, `basin-edge.test.js`; the autopilot's.

## Zones

| Scene    | Left | Width | Pad | Water                |
| -------- | ---- | ----- | --- | -------------------- |
| `river`  | 300  | 1152  | 4   | -12, and two basins  |
| `bridge` | 1752 | 960   | 8   | -12                  |
| `stair`  | 3012 | 1344  | 12  | one basin            |
| `shrine` | 4656 | 1152  | 0   | six basins, no river |
| `deep`   | 6108 | 1152  | 4   | -8                   |
| `towers` | 7560 | 384   | 8   | none                 |

A zone's `pad` puts its blocks on the world's grid: write `at(block)`, never a bare number.

## What is on the road

| What                                             | Where (block)                     | How it is written                             |
| ------------------------------------------------ | --------------------------------- | --------------------------------------------- |
| two raider boats, two aboard each                | bridge 33 (they lie at 30 and 37) | `berthIn(kinds, spots)`                       |
| the sagging span, two lengths                    | bridge 7 to 15                    | `fallingPlanks: [[at(9), 48, 'pbSpan'], ...]` |
| a laterite ball rolls down the last landing      | stair, let go at 57               | `boulders`                                    |
| the raiders' barricade on the plaza, three blows | stair -4                          | `fences`                                      |
| the cliff's plank walk, four lengths             | shrine -16 to 1                   | `CLIFF_PATH`                                  |
| three dripstones that come down                  | shrine 35, 39, 45                 | `fallingBlocks` with `hang`                   |
| a tub of guano on a rope, one blow               | deep 30                           | `timberProps`                                 |

## Pictures drawn here

| Picture                                          | Size                        | Anchor                                   | Script              |
| ------------------------------------------------ | --------------------------- | ---------------------------------------- | ------------------- |
| `sprites/boats/pb-raiders.png`                   | 112 x 40                    | deck from x 16, 80 wide, its top at y 20 | `pb_raider_boat.py` |
| `sprites/lake/pb-span.png`                       | 3 x 66 x 87                 | 33, 8 (the walk)                         | `pb_span.py`        |
| `dress/dp-tub-held`, `dp-tub-cut`, `dp-tub-down` | 45 x 112, 45 x 112, 45 x 45 | foot, middle                             | `pb_hung_tub.py`    |

The tub's first two pictures are as tall as the roof is over the ground at block 30: move the tub and `DROP` in the
script must follow (a test says so).

## Hurt taken by the autopilot, which fights plainly

Out of a hundred, the mean of four runs: river 43, bridge 22, stair 57, shrine 32, Deep 48, about 200 before the boss.
Banteay Srei costs it about 270 and Neak Pean about 490 (its gallop 230). A wave has at most four raiders in every
mission (`missions.test.js`), so more weight comes from who they are: a Brass Juggernaut stands in the last waves of
the shrine and the Deep, and in the stair's second.

## To record later (`npm run test:regression -- -u`, when the mission is done)

No scenario of this road is written into `test/support/late-scenarios.js` yet, as the first run would record it.
As `neak-pean-scenario.js` does, by theme:

- `phnomBanan` (seed 2626) and `phnomBananCoop` (seed 2627, partner `ember`), from the first zone,
- `batMother` (seed 2628), from the last zone, `renderEvery: 120`,
- `sound-bank.json`, if the live sounds are in it. The rest should not change: `campaign`, `taProhm`, `tonleSap` and
  `kohKer` still match with these hooks in.

## Weak

- This road is still a little kinder than its place asks. The numbers come from the autopilot, not from people's play:
  tune the waves by hand once the smoke and the stream are as they will stay.
- The raft bobs but does not drift between its posts. The toll bar of the river (`toll-bar-0` to `-3`) does not lift:
  no part plays it yet.
- The stair's bar gate (`bar-gate`, `bar-gate-broken`) does not bar the way: the last fight's right edge reaches it, and
  a raider who comes in behind a barricade stays behind it. The barricade is on the plaza instead, clear of any fight.
- The tub gives no sign that it can be struck down.
- The first raider boat's engine lies a little over the raft's end.
- Not tried on a phone, with a pad or by two players.
