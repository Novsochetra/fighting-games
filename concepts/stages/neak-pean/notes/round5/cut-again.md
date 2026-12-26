# The painter's second paintings, cut and set in the game

Before and after, in the game: `cut-again.jpg`. The four paintings that came were each better than what stood there, so all four are in.

| Picture (under `assets/`)           | What was wrong                                       | What was done                                                                                                                                                                                                           |
| ----------------------------------- | ---------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `dress/cw-poles.png`                | near-black gaps, a hero in black went lost before it | cut from `cw-poles-b`; gaps middle brown, six poles, two ropes, grey cloth; by hand: orange specks out of the cloth, two deep folds and its shade, rings in the logs' ends (one was a cross like a screw), a few splits |
| `dress/cw-lintel.png`               | a bowl-like patch in the opening                     | cut from `cw-lintel-b`; the opening is the painting's own stone in dark brown; by hand: the four flowers with five petals each, as painted, one of them chipped, loose moss specks out                                  |
| `sprites/lake/np-breakables.png`    | neat toy crate, twice on one screen                  | two old crates from `cw-crates-b` (roped, open); two more frames, the open crate has a kind of its own (`openCrate`)                                                                                                    |
| `dress/ed-crate.png`                | neat toy crate                                       | the third old crate, with straw                                                                                                                                                                                         |
| `dress/crate.png`                   | neat toy crate that nothing used                     | out                                                                                                                                                                                                                     |
| `dress/cw-mooring.png` (new)        | the ferry had no rope                                | cut from `cw-ferry-b`; the shore lies a step lower than the quay, so its peg is longer by its own wood                                                                                                                  |
| `dress/cw-crane-0..15.png`          | the load hung close over the sledge                  | wound up 5 px; every old repair moved with it                                                                                                                                                                           |
| `dress/cw-boathouse.png`            | two flat black ends                                  | the plank wall runs on into both, and the hollow over the water is brown                                                                                                                                                |
| `dress/cw-lotus-0..2.png`           | the brightest green, twice                           | in the turf's greens; the second one is out                                                                                                                                                                             |
| `cw-isle-1`, `-2` (only their pace) | the island's tower stood behind the lookout          | it does so for about a third less of the way: clear before hero offset 255 and from 330 on                                                                                                                              |
| `pool-bank.png`                     | the young tree melted into the great fig             | its crown and stem a step darker                                                                                                                                                                                        |
| `dress/pool-stone.png`              | the brown undercut read as a hole                    | old brick in the shade, from the bricks beside it; the roots hang before it                                                                                                                                             |
| `dress/cz-rootwall.png`             | its lit top was the palest thing                     | no paler than the hall's grey stone                                                                                                                                                                                     |

## Missing pictures, and exactly where each goes

ChatGPT paints again from 23:44 (the lead's notice in `chatgpt/rework/wanted/`). Till then today's picture stands in each place.

- `cw-sledge-b.png`: `np_zone_causeway_sledge.py` (it cuts today's): cut whole at one art pixel to one, about 58 x 40, and put its stone, wood and rope in the tones `STONE`, `POLES` and `HEMP` of `np_zone_causeway_covers.py` with `ramped`. Move `touch/backdrops__neak-pean__dress__cw-sledge.json` away first. Then `width`, `height` and `tuft` of `cw-sledge` in `25-neak-pean-causeway.js`.
- `o-silt-b.png`: `np_zone_pools_covers.py` (`HEAPS`): the left heap into `dress/pool-silt-cover.png`, about 46 wide, so that 12 px of paving stay bare before the little temple; the right one into `dress/pool-silt-low.png`, at most 34 wide, so that it stands whole between the scaffold's two pairs of legs (zone offset about 521 to 555). Move their two records in `touch/` away first; then `COVERS.poolSilt` and `poolLow` in `25-neak-pean-tells.js` and the two places in `25-neak-pean-pools.js`.
- `cw-crates-wreck.png`: `np_small_breakables.py`, frames 3 and 9 (`stove`), each about 26 wide and 12 high; take the records of those two frames (x 144 to 191 and 432 to 479) out of `touch/sprites__lake__np-breakables.json`. Till then the old stove-in crate stands there, its outline closed by hand, the second one broken otherwise.
- `o-creepers-b.png`: `np_zone_pools_roof.py`, `CREEPERS`, in place of the ones cut from `o-canopy.png`; 34 to 88 long, no two alike.
- `d-roof-hole.png`: a layer behind `dress/cz-stone`, zone 4 offset 390 to 450, over the flat dark top of `conduit-drain.png`.

## Seen in the game

A hero stood on the lookout (three places) and on the raft (three places): his feet are on the boards. Raiders stood and fought before the poles, the lintel and the sledge. Both crates were seen whole and broken.

## Pixelize's reviewer, one review

Taken: darker folds and a shade for the cloth, splits in the poles, a broken crate that is no mirror of the other, with boards in its dark. Not taken: near-black gaps in the poles (a hero in black must be seen), a brown crane, lintel and quay (they are the road's tones), the green foot of the boat house (it lies under the lake), a more olive lotus (it now has the turf's greens), the crane's load cut at the edge (only of the sheet sent).
