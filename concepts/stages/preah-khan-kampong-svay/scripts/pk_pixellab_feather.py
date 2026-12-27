"""Krut's great feather, painted by PixelLab at every slant (`pixellab/feather`), at the density of his own sheet, two pixels to one of the world's:
`krutFeather`, in the air, tip first, a frame for each 15 degrees from straight down by level to straight up; `krutFeatherStuck`, which quivers on its quill and
stands; and `krutKeepsake`, the one he leaves at the end, which rocks down, lies, and has the sun run over its tip. The small ones are
pk_pixellab_plumes.py's.

    ~/flux3-env/bin/python pk_pixellab_feather.py
"""
import numpy as np

from pk_pixellab_strips import coloured, inks, packed, painted, without_specks
from pk_wall_painted_cut import solid

# the colours of his wings on his sheet
WING = inks('#0c0a1e', '#340e18', '#721718', '#922019', '#b02e1c', '#cc4422', '#de963a', '#f6bc52', '#fbdc82', '#fef3c4')
# PixelLab leaves the paper in a cut of the vane now and then; nothing of a feather is so white
PAPER = 225
SPECK = 4
GOLDEN = 180
# the tip is where the old one's was, a hair short of what strikes (`TIP` in sim/hazards/krut-feathers.js)
FLIGHT, SLANTS, REACH = (88, 88), range(-90, 91, 15), 37
# four times it leans, the last two less, then it stands; so many rows of the quill are in the stone
STANDS, ROOT, SUNK = (56, 76), 28, 3
# so far down are the rows by which a leaning one is held to its place
HELD = 6
# the lowest pixel of the one that rocks stays on one row, so that it is lifted at each end of its swing and never goes into the floor
KEEPSAKE, LOW, ROCKS = (72, 52), 41, 16
# the painted swing begins level, going down; the game's begins level, going up
BEGINS = 9
SUNLIT = range(1, 4)


def feather(name):
    raw = painted(f'feather/{name}')
    if not name.startswith('lies'):
        raw[raw[..., :3].min(-1) > PAPER] = 0

    return without_specks(coloured(raw, WING), SPECK)


def put(piece, size, at):
    """The piece moved by whole pixels, so that its point `at[0]` comes on `at[1]`; both x, y."""
    (from_x, from_y), (to_x, to_y) = at
    out = np.zeros((size[1], size[0], 4))
    ys, xs = np.nonzero(solid(piece))
    rows, columns = ys + round(to_y - from_y), xs + round(to_x - from_x)
    # numpy would lay what is over the top or the left edge at the other one
    if min(rows.min(), columns.min()) < 0:
        raise ValueError(f'it stands out of its cell of {size}')

    out[rows, columns] = piece[ys, xs]

    return out


def ends(piece):
    """The end of the quill and the tip, which is golden."""
    ys, xs = np.nonzero(solid(piece))
    points = np.stack([xs, ys], 1).astype(float)
    way = np.linalg.svd(points - points.mean(0), full_matrices=False)[2][0]
    golden = points[piece[ys, xs, 1] > GOLDEN].mean(0) - points.mean(0)
    along = points @ (way if golden @ way > 0 else -way)

    return points[along < along.min() + 1.5].mean(0), points[along > along.max() - 1.5].mean(0)


def struck_from(piece):
    """The point the game flies it by: so far behind its tip, whatever its length."""
    quill, tip = ends(piece)

    return tip - (tip - quill) / np.hypot(*(tip - quill)) * REACH


def slanted(degrees):
    """One that dives is one that climbs, turned by a quarter; the light stays on its upper side."""
    if degrees == 90:
        piece = np.rot90(feather('turn-0'))
    elif degrees < 0:
        piece = np.rot90(feather(f'turn-{degrees + 90}'), -1)
    else:
        piece = feather(f'turn-{degrees}')

    return put(piece, FLIGHT, (struck_from(piece), (FLIGHT[0] / 2, FLIGHT[1] / 2)))


def quivering(number):
    piece = feather(f'quiver-{number}')
    bottom = np.nonzero(solid(piece))[0].max() - SUNK
    piece[bottom + 1:] = 0
    held = np.nonzero(solid(piece)[bottom - HELD:bottom + 1])[1].mean()

    return put(piece, STANDS, ((held, bottom), (ROOT, STANDS[1] - 1)))


def on_its_lowest(name):
    piece = feather(name)
    canvas = piece.shape[1] / 2

    return put(piece, KEEPSAKE, ((canvas, np.nonzero(solid(piece))[0].max()), (KEEPSAKE[0] / 2, LOW)))


if __name__ == '__main__':
    packed('krutFeather', [slanted(degrees) for degrees in SLANTS])
    packed('krutFeatherStuck', [quivering(number) for number in range(5)])
    rocking = [f'rock-{(BEGINS + step) % ROCKS}' for step in range(ROCKS)]
    packed('krutKeepsake', [on_its_lowest(name) for name in [*rocking, 'lies-0', *(f'lies-{number}' for number in SUNLIT)]])
