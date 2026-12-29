# Made: the tile kits of the open zones (bank, bridge, stair) and two back walls

The kits in the game are cut from paintings by `pb_painted_kit.py` and `pb_bridge_kit.py`. The first ones,
drawn in code, are gone with their scripts; what follows is how the kits are laid out and used.

## Pictures, in `assets/backdrops/phnom-banan/`

| Pictures                        | Size                 | What                                                                             |
| ------------------------------- | -------------------- | -------------------------------------------------------------------------------- |
| `kit-pb-<bank, bridge, stair>`  | 128 x 176            | the atlas the strip drawer reads                                                 |
| `mat-pb-<...>`                  | 512 x 96             | long runs of tops, undersides and sides                                          |
| `fill-pb-<...>`                 | 512 x 272            | the wall, tied to the screen's own rows (wet from R -4 down, waterline at R -12) |
| `fringe-pb-<...>`               | 512 wide, up to 46   | what hangs under every underside                                                 |
| `pb-bank-back`, `pb-stair-back` | 384 x 208            | walls for the back of hollows, last row on the wall's foot                       |
| `dress/trestle-<span>-<rise>`   | span + 16, rise + 32 | what stands under a span of the bridge (36 pictures)                             |

Joined in `phnom-banan-kits.js` (kits and `PHNOM_BANAN_BACK_TEXTURES`), `phnom-banan-dress-trestles.js`
(the table of trestles) and one line in `phnom-banan-dress.js`.
Tests: `phnom-banan-kits.test.js` (all six kits, back walls), `phnom-banan-trestles.test.js`.

## How to use the bridge

The deck is **8 px thick**. Its air comes from hollows, so give each span a hollow whose underside is
**8 under the walk line**: `[from, to, rise - 8]`. The ground left standing between two hollows, one
block wide, is drawn as a pair of brown poles that go down into the water, wet and green at its line.

- Leave one block standing between spans and wherever the ground steps. Spans of 3 to 7 blocks look best.
- A hollow deeper than 8 also works (a second beam comes under the deck) but is heavier, and where such a
  deck meets a taller post a small teal patch shows at the joint. With 8 it does not.
- Ground with no hollow is a crib: poles and leaning braces over deep teal. Right for stairs of 8, one to
  three blocks; not for a long run.

Then stand a trestle in each span, by the **middle** of the span: `['trestle-112-56', at(-12) + 56]`. The
name is the span's width (32, 48, 64, 80, 96, 112) and the rise of its deck (24, 32, 40, 48, 56, 64). It
hangs from the deck by itself and lies behind the posts. No trestle for decks under R 24. Leave a span or
two without one, so they do not all look alike.

For the road as it stood on 22 December (same answer from `solidPictureProblems` as the hollows there now):

    const HOLLOWS = [
      [-19, -13, 40], [-12, -5, 48], [-4, 1, 40], [2, 6, 40], [8, 14, 0], [16, 20, 8], [21, 24, 8],
      [28, 30, 32], [33, 37, 16], [38, 40, 16], [48, 51, 32], [52, 54, 32],
    ];
    // in BRIDGE_DRESS, offsets as at(block)
    ['trestle-96-56', at(-16)], ['trestle-112-56', at(-8.5)], ['trestle-80-48', at(-1.5)],
    ['trestle-64-48', at(4)], ['trestle-32-40', at(29)], ['trestle-64-24', at(35)],
    ['trestle-48-40', at(49.5)], ['trestle-32-40', at(53)],

## How to use the back walls

`backs: [[from, to, top, bottom, 'pb-bank-back']]`, 4 px past the hollow on each side. The best of both
walls lies 20 to 80 rows over the wall's foot, so run them down to R -32 where the hollow is open to the
screen's foot. The foot of `pb-bank-back` is wet, so over a dry floor put the wall's foot 24 rows under it.
Leave hollows over the river without a wall: the air there is what makes the bank light.

## Shades wanted from the theme

The six the theme has now (`pbBank`, `pbBridge`, `pbStair` and their `Back`) suit the pictures.

## What is weak

- Bridge: the teal patch where a deck 16 or more thick meets a taller post (the engine draws only the
  wall there). Use decks 8 thick.
- Stair: every step's lip is one picture; only the riser under it has two. A long stair shows it.
- The end cells of a bank (its turf over a corner) are the same at every corner of a side.
- Bank and bridge: a side comes round every 128 rows, so the wet foot at the river's line shows again on
  open sides between R 95 and R 130. Keep the ground of both under R 95.
- The shoulders of the bank where a pillar meets the clay over a hollow show a straight joint in places.
- The back walls were looked at in the strip drawer only: no zone named one yet.
