# Dressing of the Dry Baray, the Causeway and the Moat

**The catalogue to choose from:** `/private/tmp/claude-501/s/080488854776/scratchpad/work/dress-morning/catalogue.png` (every piece at 3x with name,
size and frames, beside a hero of 30 w). 175 pieces: 118 `br-` (with `hide-boat`, `hide-cart`, `myna`), 41 `cw-` (with `hide-tarp`,
`hide-sledge`), 16 `mt-`. Any zone may set any of them.

Pieces no zone uses are not kept in the game, in its tables or its pictures: the cutters below can make them again.

Build (from `scripts/`, then run prettier on the three tables):
`PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python bc_dress_morning.py`. It writes `dress/`, `decks/`, the three sheets, the three
`-dress-*.js` tables and the catalogue; the other `bc_dress_morning_*.py` are its parts.

## Setting a piece

A piece is centred on its offset, its last row on the ground. Flames (`lit`), depth (`sink`) and `behind` are already in the tables.

| Want                         | Spec entry                                                                       |
| ---------------------------- | -------------------------------------------------------------------------------- |
| on the ground, or raised N   | `[offset, name]`, `[offset, name, N]`                                            |
| on a ledge or deck           | `[offset, name, 'top']`                                                          |
| hung under a block or hollow | `[offset, name, 'hang']` (draws nothing unless it ends 24 px clear of the floor) |
| behind the other pieces      | `[offset, name, 'behind']`                                                       |
| **on the moat's water**      | **not as dressing:** `flood.floats: [[offset, name, { sink, bob: 1 }]]`          |

**The moat's lake paints over dressing** (from `at(6)` to `at(65)`): only floats and `drowned` show there. Sinks that put each at the line:
`mt-lotus` 21, `mt-lotus-few` 19, `mt-lotus-tall` 23, `mt-duck` 2, `mt-turtle` 3, `mt-pads` 5, `mt-lily` 9, `mt-heron` 4, `mt-block*` 4.
The war boat is drawn over what floats, so leave the near water sparse.

## Focal pieces and what goes together

- **Baray:** `bz-prow` (270 x 141, the whole stranded boat, its silks `bz-prow-live`; `scripts/bc_stranded_boat.py`) set `'behind'` at `at(15) + 2`.
  Its lower left corner is empty, as the bank stands before it. `br-prow` is the old half boat, not used.
  Village: `br-house`, `br-house-dark`, `br-house-thatch`, `br-granary`, `br-kitchen`, `br-silk`, `br-palms`, the villagers, `br-oxen`,
  `br-oxen-ford`, `br-cook-fire`. `br-tree` (150 wide) leans left over what lies before it. `br-cart-axle` goes under the ford's middle
  plank at `at(68)`, on the ground.
- `br-bank-a/b/c` are undersides (roots, one with the swallows' nest): set them by a number so that the top row meets a ledge's lip, or `'hang'`.
- `br-arch-culvert`, `br-arch-road`, `br-arch-niche` are back walls for the hollows (the road arch's keystone is a lotus).
- **Causeway:** `cw-serpent-head` (west, its neck to the east), `cw-serpent-rail`, `cw-serpent-head-east`; `cw-crane` (the stone swings);
  `cw-tree`; the camp's crates, racks, tarps and sacks.
- **Holy things** (serpents, gate, lion, spirit house, shrine, offerings) stand behind the fight already.
- The water and life builder sets hens, ducks, the dog, egrets, doves, swallows and dragonflies in the air tables too: in one screen use
  his or ours, not both.

## Decks and sheets

`decks/`: `bcProwShelf64`, `bcKeel128` (the turned racing boat), `bcBarnFloor80` (walk 42: thatch and sacks over it), `bcTimberBridge96`
(walk 14: rail behind, a brace into the west bank), `bcCart48` (walk 8, its wheel to the left), `bcCraneStage64`. The `walk` rows are in
`banteay-chhmar-decks.js`.

`assets/sprites/lake/bc-breakables.png` (48 x 30 x 8: jar, crate, rice basket, sack, each whole and broken), `bc-fence.png` (44 x 40 x 3),
`bc-planks.png` (66 x 24 x 3), listed in `src/data/banteay-chhmar-sprites.js`.

## Checked

- `test/unit/data/banteay-chhmar-dress-morning.test.js` (16 colours, no plum or emerald, frames of one size, feet, flames, covers, decks, sheets).
- In the game on a trial layout of my own (the zones' dress specs were still empty): all three zones, and floats in the moat.

## What is weak

- Drawn by code and plainer than the painted pieces beside them: the decks, the sledge, the tarp, the crane, `br-boat-over`, the small creatures.
- `br-hide-hay` and `hide-tarp` read more as heaps than as what they are named.
- On the second bogged cart (`at(70)`) the wheel and mud overlap the bank's face a little.
