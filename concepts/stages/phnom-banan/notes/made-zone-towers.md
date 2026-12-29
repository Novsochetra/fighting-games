# The Five Towers (zone 5) and both rides

Paths are from `apps/web/games/steel-and-dust/`; pictures in `assets/backdrops/phnom-banan/`; scripts in
`concepts/stages/phnom-banan/scripts/`. Draw them again from there, in this order after a change of the hoist's wall:

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python pb_rides.py fall hoist
    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python pb_zone_towers.py

`pb_zone_towers.py` cuts the head of `pb-hoist-wall` to the steps of the paving and takes the well's back from it.

## The screen, from the back

| What                               | Picture, layer                                                                   | Script                               |
| ---------------------------------- | -------------------------------------------------------------------------------- | ------------------------------------ |
| evening sky, first stars           | `evening-sky` (plate)                                                            | `pb_zone_towers_sky.py`              |
| clouds lit from below              | `evening-clouds`, 0.04                                                           | `pb_zone_towers_sky.py`              |
| the plain, the river's shine       | `evening-plain`, 0.06; its bends lie between the towers                          | `pb_zone_towers_sky.py`              |
| five towers, trees, their terrace  | `evening-five`, 0.3; middles at 19, 72, 142, 212, 270                            | `pb_zone_towers_five.py`             |
| a lamp in each doorway, afterwards | `fx/tower-lamps-0..3` (`afterBoss` in `-air-towers.js`)                          | `pb_zone_towers_lamps.py`            |
| the paving's whole face            | `dress/tw-paving`, columns 0 to 392                                              | `pb_zone_towers_paving.py`, `_green` |
| three fires                        | `fx/fire-tower`, `fx/flame-tower`, `fx/flame-altar`                              | `pb_zone_towers_fire.py`             |
| two stubs, two low stones          | `decks/pbStubTower32`, `pbStubBroken32`, `dress/hide-tower-cornice`, `-laterite` | `pb_zone_towers_stones.py`           |
| the hoist's well                   | `ride/pb-well-back`, `-lip`, `-face`, `-crane`, `-bowl-0..7`                     | `pb_zone_towers_well.py`, `_fire`    |

Ground: landing 32 (0 to 112), step 24, court 16 (136 to 248), step 24, the gate's floor 32 (from 264). Fires at 102, 186
and 364; stubs from 28 and 220 (she lands on the second); low stones round 54 and 232, for the lee only: no raider hides here.

## The hoist

- It waits in its well until the Bat Mother comes. 34 ticks later the bats shake it: it creaks for 26 ticks, falls out of
  sight, and dust comes up behind the paving's edge. Then the first two towers stand free for the fight.
  `src/render/ride/hoist-drops.js`; the times are `carrier.drops` in `phnom-banan-hoist.js`.
- On the way up the paving's edge and the first bowl pass before the platform (`front` layers `pb-well-lip`,
  `pb-well-bowl`). The lip is cut from the paving itself, so nothing changes as he steps off.
- The bats pour out earlier and are gone by the landing (`outpour.at` 258). The counterweight's rope ends on a wheel in the
  wall, under what is seen from the paving.

## The fall

- `pb_rides_fall_hollows.py`: a grotto with a pool and light behind its columns, two bowls that run over, a pocket of amber
  crystals, mint crystals on a shelf; all in the plain limestone between rows 250 and 510.
- `ride/pb-fall-brow` (`pb_rides_brows.py`) stands before the straight joint under the Shrine Cave, clear of the hole; the
  hole's own rows go dark towards it.
- The joints with the Deep (`dp-join-fall`, `dp-join-hoist`) are the Deep's.

## Traps

- A cover's offset is its middle, a stub's its left end.
- The first bowl's loop on the ride is set two frames on, so that its flame goes on without a jump at zone 5's own beat.
  That holds for a bowl at 102 only.
- The boss's landing place is the last of `platforms`; keep the right stub last.

## No longer used

`towers-sky`, `towers-plain`, `towers-five`, `towers-near` (`pb_layers_cave_towers.py`), `hide-cornice`, `hide-laterite`,
`pbStubA32`, `pbStubB32`. Their files and list entries are still there; they can go. `pb-hoist-head`, `-open` and `-curb` are gone.

## Weak

- The hoist's fall makes no sound of its own.
- The gate tower is warmer and finer in its grain than the five towers behind it.
- In the ride's last second the platform's frame still stands before the first two towers.
- The well's back wall is dim stone with moss, and says little.
- Not tried on a phone or with two heroes on the hoist.
