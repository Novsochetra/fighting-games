"""Lays stones of the two paintings (`pk_hall_painted_fall_stones.py`) on the wall of the fall: single ones, whole courses, and the
plain wall as it is painted. What comes later lies over what was there, stones over joints."""
import numpy as np

from pk_hall_painted_fall_plain import plain
from pk_hall_painted_fall_stones import KIND, KINDS, LIGHT, STONE
from pk_wall_painted_fitted import fitted
from pk_wall_painted_stones import moved

# a joint where no painted one is
JOINT = 12
# so much of the joint round a stone goes with it
RIM = 2
# a bare spot between two courses is no wider than twice this
SPECK = 3
# no joint is lighter than this in the dusk, and a dim stone deep in one no lighter than that
DIM, DIM_STONE = 0.85, 22


def bare(height, width):
    out = np.zeros((height, width, 3))
    out[..., LIGHT] = JOINT

    return out


def lifted(source, name, wider=0, higher=0, rim=RIM):
    """One stone with the joint round it, in a box of its own; the source may go round, as the plain wall does."""
    names = source[..., STONE]
    rows, columns = np.nonzero(names == name)
    height, width = names.shape
    if rows.max() - rows.min() > height * 0.7:
        rows = np.where(rows < height / 2, rows + height, rows)
    if columns.max() - columns.min() > width * 0.7:
        columns = np.where(columns < width / 2, columns + width, columns)
    down, across = [np.arange(one.min() - rim, one.max() + rim + 1) for one in (rows, columns)]
    piece = source[np.ix_(down % height, across % width)]
    piece = np.dstack([piece, (np.abs(piece[..., STONE]) == name) * 255.0])
    if wider or higher:
        piece = fitted(piece, wider, higher)

    return piece


def lay(on, piece, column, row):
    """`column`, `row`: of the stone's own first pixels, not of the joint round it."""
    own = (piece[..., STONE] > 0) & (piece[..., 3] > 0)
    top, left = row - own.any(1).argmax(), column - own.any(0).argmax()
    height, width = piece.shape[:2]
    y0, x0 = max(top, 0), max(left, 0)
    y1, x1 = min(top + height, on.shape[0]), min(left + width, on.shape[1])
    if y0 >= y1 or x0 >= x1:
        return on

    part, under = piece[y0 - top:y1 - top, x0 - left:x1 - left], on[y0:y1, x0:x1]
    there = part[..., 3] > 0
    stone = there & (part[..., STONE] > 0)
    joint = there & ~stone & (under[..., STONE] <= 0)
    under[stone | joint] = part[stone | joint][:, :3]

    return on


def dusk(layer, light, kinds=None, seed=11):
    """Every stone in the half shade: `light` is what its middle has, a little more or less from stone to stone. `kinds`: a
    stone's kind by its number, where it is not the painted one."""
    out = layer.copy()
    more = np.random.default_rng(seed).uniform(0.94, 1.07, int(np.abs(layer[..., STONE]).max()) + 1)
    for name in np.unique(layer[..., STONE][layer[..., STONE] > 0]).astype(int):
        own, joint = layer[..., STONE] == name, layer[..., STONE] == -name
        wanted = light * more[name]
        out[own, LIGHT] *= wanted / np.median(layer[own, LIGHT])
        out[joint, LIGHT] = np.minimum(layer[joint, LIGHT] * DIM, DIM_STONE)
        if kinds and name in kinds:
            out[own | joint, KIND] = KINDS.index(kinds[name])

    return out


def single(name, kind, light, wider=0, higher=0):
    """A stone of the plain wall, `-` before its number for one turned over."""
    piece = lifted(plain(), abs(name), wider, higher)
    own = piece[..., STONE] > 0
    piece[own, LIGHT] *= light / np.median(piece[own, LIGHT])
    piece[~own, LIGHT] = np.minimum(piece[~own, LIGHT] * DIM, DIM_STONE)
    piece[..., KIND] = KINDS.index(kind)

    return piece[:, ::-1] if name < 0 else piece


def without_specks(layer):
    """Between two courses that went to different sides a joint is as light as it is beside there, not bare and dark."""
    out, bare_yet = layer.copy(), layer[..., STONE] == 0
    for _step in range(SPECK):
        joints = np.where((out[..., STONE] <= 0) & ~bare_yet, out[..., LIGHT], 0)
        beside = np.max([moved(joints, step) for step in ((0, 1), (0, -1), (1, 0), (-1, 0))], 0)
        found = bare_yet & (beside > 0)
        out[found, LIGHT] = beside[found]
        bare_yet &= ~found

    return out
