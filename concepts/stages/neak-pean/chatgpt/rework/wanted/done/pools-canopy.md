Priority: 2 (the roof hangs over the whole zone; until then it is laid from single boughs of `edge-tree-bank.png` and `il-tree.png`, darkened: right in tone, but one bough comes back about every 110 px)

# Wanted by "pools": the roof of boughs and leaves over the four pools

`o-canopy.png`, 1536x1024, 4 px to a game px, magenta everywhere but the leaves. Input: `o-giant.png` (its pale sandy moss-grown bark is the bark of these boughs), `o-trees-a.png` (the leaves' manner), `refs/np-mock-pools.png` (the mood).

The underside of a giant strangler fig's crown as it hangs in at the top of the screen, seen flat from the side: heavy bunches of small leaves drawn leaf by leaf at their rims, dark deep jade inside, olive and sage where light from the upper left falls on them, a few lit yellow-green leaf edges; gnarled pale boughs run through them, thick to thin, and thin aerial roots and creepers hang below. No blue, no black, no flat blobs.

Four strips under each other, each cut flat along its top edge only (the top is the screen's edge), its lower rim ragged and never a line, magenta between them:
(a) 384 game px wide, 46 high: the dense roof with one long bough as thick as a man (12 game px) running through it a little below the middle from left to right, creepers 10 to 40 long hanging under it; its right edge joins its left edge.
(b) 230 wide, 44 high: the roof running out: dense at the left, at the right it ends in a few hanging leafy twigs and the bare tip of a bough.
(c) 230 wide, 44 high: the same the other way, a different one: twigs at the left, dense at the right (light still from the upper left).
(d) two loose things side by side: a leafy low bough 130 wide and 50 high that comes in from the right, forks, bends down and carries four small bunches of leaves; and a bundle of six single creepers hanging side by side with 10 px between them, 24, 34, 46, 58, 70 and 90 game px long, each with small leaves and a curled tip.

In the game it stands nearer than the road, so it is darker than what is behind it, but never black: nearly black leaves over the pale calm wood looked like a hole. The value was tried in the game on 26 December and fits like this: the deepest shade between the leaves is deep olive (26, 36, 25), the leaves' body (45, 55, 38) to (62, 70, 44), the leaves the light falls on (90, 98, 60) to (112, 118, 74) along their upper left rims, the boughs (66, 58, 38) with a lit upper side of (104, 92, 62). Nothing darker than (22, 30, 22), nothing lighter than (120, 124, 80).

For the cutter: `SHADE, LIFTED, LIT` in `scripts/np_zone_pools_leaves.py` hold this value for the stand-in roof (`out_of_black()`). If the painting comes darker than the numbers above, put it through the same step instead of a multiply; measured over all its leaves the grey should lie at about 36 for the darkest twentieth, 53 in the middle and 105 for the lightest twentieth, as `pool-canopy.png` has it now.
