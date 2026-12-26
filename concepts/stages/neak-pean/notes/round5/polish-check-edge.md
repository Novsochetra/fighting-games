# The hand repairs of edge, causeway, temple and ground, checked by a second pair of eyes (judge B)

Paths are under `assets/backdrops/neak-pean/` unless they say `sprites/`. Before, by hand, and as it is now:
`polish-check-edge.jpg`. All 286 changed pictures were compared before and after; the ones drawn on by hand enlarged, and the
six zones and both rides walked in the running game. Most of the work holds. No frame jumps, and no tile joins worse than it did.

## Better

- Edge: `dress/ed-dyke-a` (ruler lines gone), `-b` (grey stones break the one orange), `-c` (roots over the seam), `decks/npEdgeSluice128`,
  `decks/npEdgeHut96`, the roof of `dress/ed-pavilion`, `edge-grove`, `dress/ed-great-tree`, whole jars and baskets of `sprites/lake/np-breakables`.
- Gallop: `dress/gl-bank`'s left end, `dress/gl-kerb`, `dress/pale-lotus-low`. The calmest zone, and the best.
- Causeway: `dress/cw-gate`'s panels, `cw-shore-tree`, `cw-turf-*`, `cw-crane-*`'s feet, `cw-deep`, both arches' friezes, `island-temple`'s
  serpents and horse, the doors, the kit, fill and strip of `np-causeway`.
- Pools and Conduit: chapel and stone horse of `pool-stand`, `mat-np-pools`, `dress/cz-torch-*`, `cz-timbers`, `ride/np-raft-*`, `np-sluice-*`,
  `np-well-sluice`, `dress/pl-fern-wide`, `pl-lily-bloom`, `reeds-mid-*`.

## Worse, and mended (the painter's own pixels put back there, the rest of the repair kept)

- `pool-stand.png`, round sanctuary: the serpents' heads had become a striped fan and the lotus crown three onions. Heads and crown are
  the painter's again; an eye and a dark mouth on the heads.
- `decks/npDrainLintel96.png`: three lotuses had become scallop shells. Lotuses again; the new scrolls and the shaded turn stay.
- `decks/poolLotusLeft.png`, `poolLotusRight.png`: the lotus had become five teeth. Lotus again; two cracks, and no white shine on the cap.
- `decks/npPoolSlab28.png`: one bud and loose bits. The lotus is back.
- `dress/pale-dead-tree-nest.png`: a smooth bowl, cut off at the right. Its loose twigs stick out again round the new weave.
- `sprites/lake/np-breakables.png`: both broken jars had lost their dark inside. It is back, without the raw orange rim. The crate's
  teal black is dark brown, so it no longer looks colder than its neighbours.
- `dress/ed-dyke-d.png`: two even new steps with a full outline. Chipped, cracked, stained, a little moss.
- `dress/ed-pavilion.png`: six black ticks on the roof. Dark brown now; one is gone.
- `dress/cz-cover.png`: the great jar was in flat facets. Its stoneware is back; the broken jar's new wall stays.
- `dress/cz-bell.png`: glossy, with a row of teeth. Old bronze and petals again; the new rope and ring stay.

## Taken out

- `ride/np-hoist-mouth.png`, x 337 to 381: a black block with ruled sides that hung in the Conduit's roof hole (4:300). It was the end of
  the ride's wall, never made to be seen from the side. As the ride lands it was behind the score, so nothing jumps there.

No repair was lifted whole.

## Still bad

- `kit-`, `mat-`, `fill-np-dyke.png`, the bare walk before the Gallop (0:1200, 1:-20): red blocks with a ruled black top line stand beside
  pitted pink ones (`mat-np-dyke`, x 78 and 152), two paintings that do not meet. Under water it is one flat olive slab that stops on
  a straight upright line at the grass bank (world x 1600). By hand.
- `dress/ed-dyke-c.png`, foot under the two arches (0:570): a muddy brown mass, no stone to be read. New painting (`edge-tree-pools`).
- `ride/np-hoist-shaft.png`, top (3:1180, 3:1200): the pools' water ends on a ruler line right across the screen, over paving of another
  scale and hand. A broken lip or roots over the join, by hand.
- The well's head as the raft arrives (`ride/np-well-*`, 4:1400): a flat dark green rectangle with sawn sides under the raft. By hand.
- `dress/pl-lily-pads.png` (3:260, 3:740, 3:900): four leaves like a clover badge on a stem, the same copy many times, once on the dry
  floor. Take out, or a new painting.
- `dress/pl-fern.png` (3:-60, 3:100): a dark spiky star, twice on one screen. Take one out.
- `pool-canopy.png` (3:260): the leaves are nearly black over a pale calm wood. Tone, or the open order `pools-canopy`.
- `dress/cw-boathouse.png`, inside the arch (2:900): a dark cut picture. New painting (order open).
- `dress/cz-roots-40.png`, `cz-roots-64.png` (4:220, 4:300, 4:860): pale roots made of loose dashes, noise against the dark. By hand.
- The well's rock at the top (`np-well-lap`, 4:720, 4:860): a brown black slab hangs flat before the roof, no light on it. Tone.
- `dress/pl-moss*.png`: an even pineapple pattern. `dress/cz-block-a.png`, `-b`: flat fills, little form. Both small. By hand.

## For the other parts

- The dashes of light in one row on the lake (0:1200, y 160) read as a dashed ruler line; so does the white line at the far island's foot (0:900).
- The diver's reeds stand right before the lily's flower (3:740) and the bell (4:860). Placing, not drawing.
- The lime frog is half hidden behind the grass (0:900); the small gold butterfly reads as a "3".

## Checked

`np_touch.py check`: nothing missing. The eight unit files of the mission that read its pictures pass. No code was changed.
