# Made: dressing of the Shrine Cave, the Deep and the Five Towers

Paths below are from `apps/web/games/steel-and-dust/` unless they start with `concepts/`.

The catalogue (every piece at 3x with name, size and frame count) is
`/private/tmp/claude-501/s/421406288540/scratchpad/work/dress-cave/catalogue.png`. Choose from it.

## Files

- Pictures: `assets/backdrops/phnom-banan/dress/` with prefixes `cv-` (both caves), `sh-` (Shrine
  Cave), `dp-` (Deep), `tw-` (towers); the seven `hide-*` covers and `bat-cluster`, `bat-burst` of
  these zones (they replace the stand-ins); 13 decks in `decks/`.
- Tables, written by the script, never by hand: `src/data/backdrops/phnom-banan-dress-{cave,shrine,
deep,towers}.js` (233 pieces; shrine spreads cave). Deck rows are in `-decks.js`.
- Test: `test/unit/data/phnom-banan-dress-cave.test.js`, helper `test/support/png-hues.js`.
- Scripts: `concepts/stages/phnom-banan/scripts/pb_dress_cave*.py`. Run `pb_dress_cave.py`, then
  Prettier on the four tables.

## Placing

`[offset, name]` stands on the ground, `'top'` on the deck over the spot, `'hang'` under the roof or
a ledge, `'behind'` behind the other pieces. A standing piece is anchored bottom centre, a hung one
top centre. `sink`, `behind` and `lit` are already in the tables.

- Hang: `curtain-32/48/72`, `fang-32/48/64`, `teeth-24/40`, `straws-28` (`sh-` and `dp-`),
  `sh-column-broken-top` (all of these drip, and so do not sway), `dp-roost-48/64/96` and
  `cv-bat-*`, `cv-crystal-*-hang-*`, `cv-bell-*`, `cv-root-24/48/80`, `cv-stub*`, `dp-hook-*`,
  `dp-pulley-*`, `dp-hung-tub`.
- Columns (`column-96/128/168`, `column-twin-128`, `column-twist-128`, cream and slate) have a flat
  top: it must meet a roof or leave the screen. `sh-column-broken-top` and `-foot` make one broken.
- Masses: `spire-24/40/56`, `mound-24/36/48`, `needles-48/72`, `flowfall-40/66`, `tooth-20/34`.
- Water: `sh-basin-wide/mid/small/tall` (4 frames) and `sh-basin-steps` (102 x 32, a terrace).
- Shrine and camp: `sh-niche` (129 x 85, 8 frames), candles and lamps (`sh-candle-*`, `sh-wax-*`,
  `sh-oil-cups`), offerings and vessels, `sh-tent`, `sh-stall`, `sh-tool-rack`, `sh-sack-stack`.
- Diggers: `dp-rail-32/64/96`, `dp-rail-bed`, `dp-trestle`, `dp-buffer`, `dp-cart-empty/-full`,
  `dp-prop-56/80`, `dp-prop-lantern-56/80`, `dp-torch-*`, `dp-lantern`, sacks, tubs, picks.
- Crystals: `cv-{aqua,honey,white}-{tiny,small,tall,giant,fan}`, 10 to 74 px high, and
  `cv-crystal-*` (`aqua-low/tall/spray/hang`, `honey-mid/hang`, `white-mid/big`).
- Falling roof: `sh-drop/-mid/-small`, `sh-drop-shadow`, `sh-shards`, `sh-crust*`. `-fx.js` already
  shatters on `sh-drop`.

## Not set in the specs (the scene builders')

- Shrine platforms can take `art: 'pbRockBridge128'` (at 24), `'pbBalcony64'` (at 37),
  `'pbArch112'` (at 48); tower stubs `'pbStubA32'` and `'pbStubB32'`.
- The Deep's raft is written `pbRaft64`, which is the day builder's picture. The cave one is
  `art: 'pbDeepRaft64'`.
- The dress lists of the three zones held none of these pieces when last checked.

## Paintings used

`concepts/stages/phnom-banan/chatgpt/`: `columns` (columns, spires, flowfall, re-laid on the cream
and slate ramps; its floating bowls are not used), `mine-rail`, `crystals`. The rest is cut from the
ordered tile, hide, lamp, summit and raider paintings, or drawn in code.

## Weak

- Seen in the game only as covers and as pasted on screenshots; placed pieces want a look in place.
- The drawn masses and curtains are smoother and more regular than the painted columns beside them.
- Drawn small life (bats, frogs, gecko, fish) is simple; the bats' eyes read as bright blocks.
- `hide-laterite`, `hide-cornice`, `hide-tub-sledge` and `hide-sacks` are still the dullest covers.
- `sh-fern` and `sh-roof-fern` are olive.
- No "hollow planks" deck of its own: `pbBoard64` is the low boardwalk, `sh-crust*` the thin crust.
- Some Python helpers take five or six arguments; lint does not reach them.
