"""What lies before the far forest of the Outer Wall, out of `wall-far-3`: a dike with its sugar palms, no two groups alike,
and the dry fields."""
import numpy as np

from pk_wall_painted_cut import LUMA, flip, lay_on, painting
from pk_wall_painted_sky import AROUND, FAR, RISE, golden, raised

# the dike's rows, the first row of the fields
DIKE, FIELDS = (158, 168), 168
# a palm is so much darker than the mist it stands in, and no palm is higher
STANDS_OUT = 16
# each palm's own box, and where it stands on the layer, mirrored or not: one group as painted, then never the same again
PALMS = {'low': (42, 146, 55, 160), 'high': (54, 139, 67, 159), 'thin': (67, 146, 79, 160), 'far': (173, 146, 185, 160)}
GROVES = [('low', 206, False), ('high', 219, False), ('thin', 232, False), ('high', 338, True), ('far', 424, False),
          ('low', 441, True), ('high', 520, False), ('far', 536, True), ('thin', 648, False)]
SHORE_WIDE = 706
# the fields go round by bands of rows, each from a column of its own, and a band may leave out some columns: the pond that
# shines under the painting's sun, which would lie far from it as he walks
BANDS = [(168, 178, 90, None), (178, 187, 0, (162, 313)), (187, 197, 310, None), (197, 216, 200, None)]
PLAINS_WIDE = 768


def palm(name):
    x0, y0, x1, y1 = PALMS[name]
    art = painting(FAR)
    mist = np.median(art, 1) @ LUMA
    piece = art[y0:y1, x0:x1]

    return np.dstack([piece, (piece @ LUMA < mist[y0:y1, None] - STANDS_OUT) * 255.0])


def shore():
    """The dike as it goes round, and the palms on it."""
    art = painting(FAR)[:, np.arange(SHORE_WIDE) % AROUND]
    top, foot = DIKE
    light = art @ LUMA
    dike = np.zeros(light.shape, bool)
    # darker than half way between the mist and its own foot
    dike[top:foot] = light[top:foot] < (np.median(light[top - 2]) + np.median(light[foot - 2])) / 2
    dike = np.logical_or.accumulate(dike, 0)

    out = np.dstack([art, dike * 255.0])
    for name, column, mirrored in GROVES:
        piece = palm(name)
        height = np.flatnonzero(dike[:, column + piece.shape[1] // 2])[0] + 2
        lay_on(out, flip(piece) if mirrored else piece, column, height - len(piece))

    return golden(raised(out)[:FIELDS - RISE])


def plains():
    art = painting(FAR)
    out = np.zeros((*art.shape[:1], PLAINS_WIDE, 4))
    for top, past, first, gone in BANDS:
        columns = [i for i in range(AROUND) if not gone or not gone[0] <= i < gone[1]]
        out[top:past, :, :3] = art[top:past][:, np.take(columns, np.arange(first, first + PLAINS_WIDE), mode='wrap')]
    out[FIELDS:, :, 3] = 255

    return golden(raised(out))
