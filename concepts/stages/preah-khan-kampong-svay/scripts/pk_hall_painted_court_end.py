"""Where the far row of pillars ends west of the fallen stretch: after its last whole bay a pillar stands alone, then a stump, low
bushes behind both. All of it is painted there, some columns further on; it is moved, as the split tower hides it on its own
screen and the door of the court would show it on another."""
import numpy as np

from pk_wall_painted_cut import lay_on

# columns of the layer: the last whole bay ends at the first, behind the left post of the court's door on its screen, and up to the
# second the row stood on
WEST_END, GONE = 262, 284
ROOF, SHORE = 89, 113
# the bay's broken side: from which row on, and the last column left
SIDE = ((ROOF, 262), (94, 263), (SHORE, 263))
# rows, columns as painted, first column here: the pillar's head, its shaft with the shade on its left, its foot; the stump
MOVED = (((95, 99), (265, 271), 263), ((99, 110), (265, 270), 263), ((110, SHORE), (265, 271), 263),
         ((102, 103), (277, 279), 273), ((103, 104), (277, 280), 273), ((104, 110), (276, 281), 272), ((110, SHORE), (276, 282), 272))
# their strokes on the water: columns here, and which ones they were
MIRRORED, HERE, THERE = 132, (256, 263, 269, 272, 278, 286), (256, 265, 271, 276, 282, 286)
# the wood behind: columns of `gal-far`, first column here, how many rows lower it stands. The second went on behind the row
BUSHES = (((66, 89), WEST_END, 20), ((176, 181), 279, 17))


def ended(layer, bushes):
    """`bushes`: each picture of `BUSHES` and its first row, by its first column."""
    out = layer.copy()
    out[:SHORE, WEST_END:GONE] = 0
    for first, (part, row) in bushes.items():
        lay_on(out, part, first, row)

    for (row, past), (below, _) in zip(SIDE, SIDE[1:]):
        out[row:below, WEST_END:past] = layer[row:below, WEST_END:past]
    for rows, (first, past), here in MOVED:
        out[slice(*rows), here:here + past - first] = layer[slice(*rows), first:past]

    columns = np.arange(HERE[0], HERE[-1] + 1)
    out[SHORE:MIRRORED, columns] = layer[SHORE:MIRRORED, np.interp(columns, HERE, THERE).round().astype(int)]

    return out
