# Made: the two rides

What plays, what every picture is cut from, and what is still open. The sheets before and after are `painted-rides.jpg` and,
for round 5, `round5/after-rides.jpg`;
what was touched in other parts' files stands in `changed-shared-files.md`.

## What plays

- **The hoist** (out of the Four Pools, down): the dredgers' cradle with its fire pot goes down their pit, past the
  floor of the pools and its thickness, old steps, silt with shells and a jar, a laterite wall with a carved panel and
  two galleries, red earth with a boat, a bell and roots, and out through the Conduit's broken vault. Two raiders jump
  across from the galleries, two more slide down the ropes, then the winch jams and drops a bucket of silt. 420 ticks
  and the fights. The timber dims to the hall's jade over its last fifth, and once every hero stands clear of the
  deck the cradle is wound up out of the picture.
- **The raft** (out of the Conduit, up): the sluice opens, the flood lifts the raft out of the round chamber, up the old
  well with its niches, through the roots under the island and over the rim. No fight, carp throw coins. 604 ticks.

## Which painting each picture is from (`chatgpt/rework/` unless another folder is named)

| Picture                                    | Painting                                                                         | Script                 |
| ------------------------------------------ | -------------------------------------------------------------------------------- | ---------------------- |
| `ride/np-hoist-shaft`, `-mouth`            | `o-shaft-a`, `o-shaft-b`, the galleries' wall, the first courses of the vault    | `np_rides_hoist`       |
| the galleries' wall in it                  | `o-wall-b`, `relief.png` (broken off), the vault of `o-pit`, `d-arches`, `d-kit` | `np_rides_gallery`     |
| `dress/pool-pit`, `ride/np-hoist-bed-0..3` | `o-pit`, `o-break`, `o-break-b`                                                  | `np_rides_pit`         |
| `ride/np-cradle-*`, `-rope`, `pool-gantry` | `o-hoist`                                                                        | `np_rides_craft`       |
| `ride/np-sack`                             | the bucket on its rope in `chatgpt/dredge-stage.png`                             | `np_rides_bucket`      |
| `ride/np-hoist-side-*`, `np-well-side-*`   | `d-sides`                                                                        | `np_rides_near`        |
| `ride/np-raft-*`                           | `d-raft`                                                                         | `np_rides_raft`        |
| `ride/np-well-shaft`, `-lap`               | `d-well-1` to `-4`, `d-wall`, the candle of `d-throat`                           | `np_rides_well`        |
| `ride/np-well-foot`, `-basin`              | `d-chamber`                                                                      | `np_rides_well`        |
| `ride/np-well-sluice`, `np-sluice-*`       | `chatgpt/hoist-gear.png` (the gate)                                              | `np_rides_sluice`      |
| `ride/np-well-throat`                      | `d-throat-b`, `d-throat`, `d-sides`                                              | `np_rides_throat`      |
| `ride/np-well-drum`                        | `d-head`                                                                         | `np_rides_drum`        |
| `fx/conduit-well-lip`, `-right`            | `d-kit`                                                                          | `np_zone_conduit_raft` |
| `ride/np-flame-*`                          | `d-fires`, as the pot's fire                                                     | `np_rides_flames`      |

By code, a few px or only light: torchlight and bloom, grit, the glow behind the gate (`np_rides_light`,
`np_rides_sluice`), a candle going out (`np_rides_water`). The rides' water is the water part's.

`PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python np_rides.py [pit hoist craft bucket well raft throat drum near flames
light water spills overflow flood]` from the scripts folder. A second run gives the same bytes. The lips are `np_zone_conduit_raft.build()`.

## Numbers that hang together

- The hoist's wall is 640 rows and stands 272 columns left of the Conduit's first one; the galleries' floor is its row 352. Move an exit, a camera or the Conduit's vault and `np_rides_hoist.py` moves with it: its last 40 rows are
  `np_zone_conduit_stone.crown()`, so **build `hoist` again when the vault changes**.
- The well is 860 rows. The candles stand on the sills at the wall's rows 308 and 541: `STANDS` in `np_rides_well.py`,
  `NICHES` in `neak-pean-well.js`.
- `np-flame-*` is a tongue without wax: its last row stands on the wick.
- The spout's fall breaks loose at tick 34 and comes down 9 rows a tick; a fall's picture is laid again under itself
  down to the water (`src/render/ride/shaft-water.js`).
- The flood's own water begins under the white of its front (`src/render/ride/shaft-surge.js`), so no edge of it shows.

## Round 5: how two paintings meet, and who keeps what

- `np_rides_edges.py` holds the joins (`ends_under`, `in_waves`, `outlined`) and `aged()`, a quarter less colour and a
  little less light, laid once over the well's wall, throat and drum.
- `np_rides_bed.py` is the lake's bed, `rework/e-beds`: its stones stand in the island's lake picture, its silt runs down
  between the paving's stones. If the island's lake changes colour, `SUNK` and `SEEN` follow it.
- `np_rides_chamber.py` reduces the lotus wall: `sharp()` takes the grain out at full size before it cuts 6 to 1, so the
  carving keeps its lines. `in_jade()` lays the hall's shade over the left pillar; it follows the Conduit's back wall.
- `np_rides_spills.py` cuts the pit's one spill and the bell's drip; both begin at a painted lip.
- A carrier with `flickers` in its backdrop keeps its last four looks once it has arrived (`shareOf` in
  `src/render/ride/exits.js`). An exit with `liftsOff` is wound up (`src/sim/stage/lift-off.js`, `lifted-off.js`).
- An exit with `guards: 2` lets a raider turn two blows in one guard and then swing, and says BLOCK once for the guard
  (`src/sim/combat/deck-guard.js`). No other ride asks for either.

## Open, for when pictures can be painted again

| Order                            | Priority | Place it fills                                         | Cut it into          |
| -------------------------------- | -------- | ------------------------------------------------------ | -------------------- |
| `wanted/rides-fires.md`          | 2        | the flames of fire pot, raft lamp, gallery and candles | `np_rides_flames.py` |
| `rides-d-throat-b` (cut in)      | 3        | the throat with a clear way for the raft               | `np_rides_throat.py` |
| `wanted/water-tide.md` (water's) | theirs   | the rising line of foam and the curtain over the rim   | `np_water_rides.py`  |
| `wanted/water-falls-b.md` (same) | theirs   | the well's spout and small falls                       | `np_water_rides.py`  |
| `wanted/conduit-light.md`        | 2        | the pool of light on the deck                          | `np_rides_light.py`  |

Cancelled: `wanted/rides-sack.md` (the bucket stays), `o-shaft-c` (request 6, no 19). `d-fires` is asked for in
`rides-fires.md` now, not in request 7.

## Weak

- The bricks of the galleries' wall come round again every 384 px, so once inside a screen's width.
- The two divers who slide down the ropes hold a pose of their old sheet, mirrored.
- The raft and a dark hero stand close in tone to the brown stones low in the well; the lamp and the water's white line
  carry them.
- No person with a pad has fought on the cradle since the new art; two heroes and two raiders on it are close.
- The rim's curtain (raft, about tick 555) and the spout's fall are still the older water; every flame has three tones.
- The upper well is bright behind the hero (0.54 at tick 330): it is the daylight the climb goes to, and he stands dark
  on it, but it is twice the Conduit.
