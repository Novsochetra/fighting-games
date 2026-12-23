# Wishes of the ground kits bank, cause, heap, deck and rubble (2026-12-22)

**The kits are painted for their road now.** `fill-bm-*.png` and `fringe-bm-*.png` of `deck`, `rubble` and `heap` are
one picture of the ground as the zones lay it: the moss on a walk line, the slabs under it, the blocks that hang
through a ceiling and the raiders' posts lie at their own columns and come once. So whenever the ground, a hollow or
a material of the crossing's far stage, the Rubble Field, the first columns of the Passages or the sanctuary moves,
run this from the worktree root, or moss lies inside a wall and a new top is bare:

    node concepts/stages/beng-mealea/scripts/bm_kit_grounds.mjs
    python concepts/stages/beng-mealea/scripts/bm_kits.py deck rubble heap
    python concepts/stages/beng-mealea/scripts/bm_kit_grounds_sheet.py     # the sheets, to look at

`bank` and `cause` keep the road of c-19 to c61 as it was before `moat-road` (`bm_kit_grounds_moat.json`), columns at
uneven gaps and all; the game shows only the bank's first eleven blocks of them. Things set by hand (ferns, leaves,
roots, straw, creepers) are in `bm_kit_<kit>_plan.py` in the world's own columns; one whose floor is gone is left out.

What still gives a walk line its tall life lies in `dress/` as `<zone>-kit-*.png`, to be set by hand at uneven
distances and never twice on a screen. `sink` is given where a piece hangs over the edge.

## Naga Causeway (`moat-kit-*`)

1. Bank: `moat-kit-shag-0` (sink 14) at c-15.4, `moat-kit-shag-2` (sink 17) at c-6.2, `moat-kit-shag-1` (sink 12) at
   c-1.7 and `moat-kit-clod` (sink 5) at c-10.6. Should the bank's water ever start on an upright line again,
   `moat-kit-bank-foot` (70 x 28, a front layer: `standing('dress/moat-kit-bank-foot', 1, x, { offsetY: 188 })`) is
   the shore of fallen laterite that hides it.
2. Kerb: `moat-kit-moss-1` (sink 8) at c4.7, `moat-kit-chip-0` (sink 5) at c8.2, `moat-kit-tuft-1` (sink 5) at c11.6,
   `moat-kit-moss-2` (sink 8) at c16.4, `moat-kit-tuft-0` (sink 4) at c20.1, `moat-kit-chip-2` (sink 8) at c30.4,
   `moat-kit-moss-0` (sink 6) at c35.7, `moat-kit-tuft-2` (sink 6) at c42.6, `moat-kit-moss-1` turned over at c50.6,
   `moat-kit-chip-1` (sink 6) at c55.3.
3. Columns, `raise` from the walk line over each: `moat-kit-collar-0` on c33 at -27, `moat-kit-collar-1` on c18 at -26,
   `moat-kit-drum` (a split drum as wide as the shaft) on c37 at -38. `moat-kit-column-0` to `-2` are whole and
   broken columns to stand on the terrace or by it.

## The Rubble Field (`field-kit-*`)

1. **The hollows' back walls** are flat olive panes, as the tone laid over them (`bmRubbleBack` #939255 at 0.42, then
   the hollow's shade) leaves them no contrast. Three pictures as big as the hollows: name them in the tiles'
   `backTextures` and in `backs` as `[42, 45, 24, 0, 'dress/field-kit-back-low']`, `[48, 51, 16, PIT,
'dress/field-kit-back-vault-lit']`, `[52, 55, 16, PIT, 'dress/field-kit-back-vault']`. The first two have
   amber on their stones: a lamp belongs in front of it, 33 px in from the left at c42 and 14 px in at c48. If that
   is not wanted, `bmRubbleBack` '#3b5e41' and `backShade` 0.18 for `rubble` show the wall's own stones.
2. **The ends of the raiders' ramp**, where timber meets stone on an upright line: `field-kit-baulk-ends` centred on
   the line at c3 (offset 62) with `raise` -32; `field-kit-post-32` at offset 158, on the ground of c9. The same
   `field-kit-baulk-ends` at offset 1118 with `raise` -72 at the scaffold's foot (c69).
3. **Timber against the gallery's blue stone** at c73: `field-kit-post-88` centred on offset 1180, its foot on the
   screen's foot (`raise` -88). Its top stands two rows over the last tread.
4. Walk line: `field-kit-lip-0` (sink 12) at c-3.4, `field-kit-lip-2` (sink 12) at c28.6, `field-kit-lip-1` (sink 11) at
   c38.2, `field-kit-lip-0` turned over at c47.3, `field-kit-lip-1` at c59.8; ferns `field-kit-fern-1` at c12.7,
   `field-kit-fern-2` at c25.4, `field-kit-fern-0` at c40.6, `field-kit-fern-3` at c55.9 (sink 5 each, fern-1 8); leaves
   `field-kit-leaves-1` at c30.8, `field-kit-leaves-0` at c17.2, `field-kit-leaves-2` at c50.1 (sink 1);
   `field-kit-root` (sink 32) at c33.3.
5. `bmDeck` in `src/art/painted-themes/beng-mealea.js`: '#2d2a1c' instead of '#3b2417', the outline of the boardwalk
   beside it, so the foot of the ramp is the same timber as its treads.

## The Fallen Sanctuary (`heap-kit-*`)

1. `backShade` 0.25 for `heap` in `beng-mealea-kits.js`, should a hollow of it ever show its own back wall again.
2. The kit's own straw only hangs over the edges; what stands is `heap-kit-straw-0` at c0.7, `heap-kit-straw-3` at c9.2, `heap-kit-straw-1` at
   c11.4, `heap-kit-straw-4` at c15.2, `heap-kit-straw-2` at c18.1 (sink 1 each); moss over the edges:
   `heap-kit-moss-2` at c5.1, `heap-kit-moss-0` at c12.4, `heap-kit-moss-1` at c20.3 (sink 4, 5 for moss-2).
3. For the dark under the hoist: `heap-kit-root` (hang, 3 rows up into the ceiling), `heap-kit-stone` and
   `heap-kit-glint` on its floor.
4. The court's great slabs, its loads of blue stone and the warm stones by the lamps are `PLACED`, `BLUE` and `WARM` in
   `bm_kit_heap_plan.py`: if the zone moves sideways they have to move with it.
