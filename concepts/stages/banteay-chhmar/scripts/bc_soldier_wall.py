"""A soldier in his wall: carved flat, the light that runs round him, half out of the stone, and the
pale shape he leaves."""
import numpy as np

from bc_art import grown
from bc_soldier_board import AMBER, EMBER, OUTLINE, WHITE_HOT, beside, shifted
from bc_soldier_cut import CLEAR
from bc_soldier_frames import board

SEAM_FRAMES = 8
# what each tone of the round figure is while he is still flat in the wall, and half out of it
FLAT = [1, 1, 2, 3, 4, 4, 5]
HALF = [0, 1, 1, 2, 3, 4, 5]
WAIST = 34
CHISEL = np.random.default_rng(8).random((32, 32))
AROUND = [(x, y) for x in (-1, 0, 1) for y in (-1, 0, 1) if x or y]


def toned(cells, ramp):
    out = cells.copy()
    stone = (cells >= 0) & (cells < OUTLINE)
    out[stone] = np.array(ramp)[cells[stone]]

    return out


def halved(cells):
    """In the wall's own pixels, each two of his by two: a crease that crosses one wins it."""
    high, wide = cells.shape[0] // 2, cells.shape[1] // 2
    out = np.full((high, wide), CLEAR)
    for y in range(high):
        for x in range(wide):
            block = cells[2 * y : 2 * y + 2, 2 * x : 2 * x + 2].ravel()
            solid = block[(block != CLEAR) & (block < OUTLINE)]
            if len(solid) >= 2:
                out[y, x] = solid.min() if (solid <= 1).sum() >= 2 else solid.max()

    return out


def doubled(cells):
    return np.repeat(np.repeat(cells, 2, 0), 2, 1)


def carved(board):
    """Asleep: the wall's pixels and its few tones, lit along his edge toward the light, in shade on
    the other side."""
    cells = toned(halved(board.cells), FLAT)
    solid = cells != CLEAR
    out = cells.copy()
    out[solid & ~(shifted(solid, 1, 0) & shifted(solid, 0, 1))] = 5
    out[(shifted(solid, 1, 0) | shifted(solid, 0, 1) | shifted(solid, 1, 1)) & ~solid] = 0

    return doubled(out)


def half_out(board):
    """Rising out of the stone: his own pixels now, dark only on the side away from the light."""
    cells = toned(board.cells, HALF)
    solid = cells != CLEAR
    out = cells.copy()
    for right, down in ((1, 0), (0, 1), (1, 1), (2, 1), (2, 0)):
        out[shifted(solid, right, down) & ~solid] = 0

    out[beside(solid) & (out == CLEAR)] = 1

    return out


def shape_of(board):
    """His outline as the mason would cut it, in the wall's pixels: the gaps between legs, shaft and
    kilt are part of it, the neck is not."""
    solid = halved(board.cells) != CLEAR
    closed = ~grown(~grown(solid, 1), 1)
    closed[: (board.feet[1] - WAIST) // 2] = solid[: (board.feet[1] - WAIST) // 2]

    return closed


def hollow(board):
    """The place he left: his shape sunk into the wall and paler than it, in the shade of its own
    upper edge, with the marks of the chisel."""
    solid = shape_of(board)
    out = np.full(solid.shape, CLEAR)
    out[solid] = 5
    for y, x in zip(*np.nonzero(solid)):
        if CHISEL[y % 32, x % 32] < 0.2:
            out[y, x] = 4

    out[solid & ~(shifted(solid, 2, 0) & shifted(solid, 0, 2))] = 3
    out[solid & ~(shifted(solid, 1, 0) & shifted(solid, 0, 1))] = 0
    out[(shifted(solid, 1, 0) | shifted(solid, 0, 1)) & ~solid] = 5

    return doubled(out)


def edge_way(board):
    """Every cell of his outline with how far round it lies from his feet, 0 there and 1 at the end."""
    solid = doubled(shape_of(board))
    edge = beside(solid)
    rows, columns = np.nonzero(edge)
    start = np.argmax(rows * 1000 - np.abs(columns - board.feet[0]))
    far = {(rows[start], columns[start]): 0}
    front = list(far)
    while front:
        ahead = []
        for y, x in front:
            for right, down in AROUND:
                cell = (y + down, x + right)
                if cell not in far and 0 <= cell[0] < edge.shape[0] and 0 <= cell[1] < edge.shape[1] and edge[cell]:
                    far[cell] = far[y, x] + 1
                    ahead.append(cell)
        front = ahead

    longest = max(far.values())

    return {cell: way / longest for cell, way in far.items()}


def seam(board, frame):
    """The light on its way round him, from both his feet up to the crown; at the end all of it burns."""
    reach = (frame + 1) / (SEAM_FRAMES - 1)
    out = np.full_like(board.cells, CLEAR)
    for (y, x), way in edge_way(board).items():
        if way > reach:
            continue

        behind = reach - way
        out[y, x] = WHITE_HOT if behind < 0.1 or reach > 1 else AMBER if behind < 0.45 else EMBER

    return out



def wake(soldier, landing):
    """Out of the stone: half of him, all of him, he leans out over the edge, steps, comes down heavily
    and gets up."""
    pose = soldier.poses['rest']
    leaning = board()
    leaning.lay(pose.turned(-9, (pose.at, pose.floor)), 1)

    return [half_out(soldier.posed('rest')), soldier.posed('rest', 1), leaning, soldier.stride(3), landing,
            soldier.posed(soldier.walks, breath=(2, 3)), soldier.posed(soldier.walks)]


def wall_rows(soldier, landing, shape=None):
    asleep = soldier.posed('rest', look='asleep')
    shape = shape or asleep

    return {
        'wall': lambda: [carved(asleep), hollow(shape)],
        'seam': lambda: [seam(shape, frame) for frame in range(SEAM_FRAMES)],
        'wake': lambda: wake(soldier, landing),
    }
