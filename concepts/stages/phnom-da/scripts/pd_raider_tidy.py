"""What a shrink leaves behind is put right on the grid of inks, before the outline goes round it."""
import numpy as np

from pd_art import labelled
from pd_raider_cut import CLEAR

BESIDE = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]


def around(grid, y, x):
    """The inks of the eight pixels round one, without the clear ones."""
    high, wide = grid.shape
    near = [grid[y + down, x + along] for down, along in BESIDE
            if 0 <= y + down < high and 0 <= x + along < wide]

    return [ink for ink in near if ink != CLEAR]


def clusters(mask):
    labels, count = labelled(mask)

    return [labels == label for label in range(1, count + 1)]


def without_crumbs(grid, least=9):
    """No loose bits: a frayed end or a charm on a string shrinks to a blot beside the figure."""
    out = grid.copy()
    for cluster in clusters(grid != CLEAR):
        if cluster.sum() < least:
            out[cluster] = CLEAR

    return out


def without_spurs(grid):
    """A single pixel that sticks out of a level edge is the painter's soft rim, not the figure's."""
    pad = np.pad(grid, 1, constant_values=CLEAR) != CLEAR
    out = grid.copy()
    for turn in range(4):
        side = np.rot90(pad, turn)
        above = side[:-2, :-2] | side[:-2, 1:-1] | side[:-2, 2:] | side[1:-1, :-2] | side[1:-1, 2:]
        under = side[2:, :-2] & side[2:, 1:-1] & side[2:, 2:]
        out[np.rot90(side[1:-1, 1:-1] & under & ~above, -turn)] = CLEAR

    return out


def commonest(grid, cluster, inks):
    """The ink that touches a cluster most, leaving out the clear, the dark and the cluster's own."""
    found = [ink for y, x in zip(*np.nonzero(cluster)) for ink in around(grid, y, x)]
    found = [ink for ink in found if not inks.dark[ink] and ink not in set(grid[cluster])]

    return max(set(found), key=found.count) if found else None


def without_strays(grid, inks, ink, partner, least=5):
    """An ink that belongs to one thing (a krama's red, a gourd's gold) is taken out where it lies
    alone on another: a cluster of it with its partner must hold both and `least` pixels."""
    out = grid.copy()
    for cluster in clusters((grid == ink) | (grid == partner)):
        mine = cluster & (grid == ink)
        lone = cluster.sum() < least or not (grid[cluster] == partner).any()
        if lone and mine.any():
            instead = commonest(grid, mine, inks)
            out[mine] = out[mine] if instead is None else instead

    return out


def whole_cloth(grid, inks, not_cloth):
    """Skin or straw that shows through the krama's checks is its red."""
    out = grid.copy()
    cloth = {inks.red, inks.red + 1}
    for y, x in zip(*np.nonzero(np.isin(grid, not_cloth))):
        if sum(ink in cloth for ink in around(grid, y, x)) >= 5:
            out[y, x] = inks.red

    return out


def mended(grid, spot, box, swap):
    """`box` is (from, to, low, high) round the feet, x ahead and heights up; `swap` maps inks."""
    ahead, up = spot
    left, right, low, high = box
    part = (slice(max(up - high, 0), up - low), slice(max(ahead + left, 0), ahead + right))
    out = grid.copy()
    for old, new in swap.items():
        out[part][grid[part] == old] = new

    return out


def shaded(grid, ink, shade):
    """A flat blade takes a line of shade down the edge away from the light, on its right and under."""
    pad = np.pad(grid, 1, constant_values=CLEAR)
    edge = (pad[1:-1, 2:] == CLEAR) | (pad[2:, 1:-1] == CLEAR)
    out = grid.copy()
    out[(grid == ink) & edge] = shade

    return out
