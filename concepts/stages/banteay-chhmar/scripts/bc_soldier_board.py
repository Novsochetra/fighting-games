"""One frame of a wall soldier: grids of tones laid over one another by their spots, a dark line where
one lies on another, and at the end one dark pixel round all of it."""
import numpy as np

from bc_soldier_cut import CLEAR

# (right, down)
SIDES = ((1, 0), (-1, 0), (0, 1), (0, -1))
# past the seven tones of stone: the outline, lichen, moss, and the light within
OUTLINE, RUST_DARK, RUST, MOSS_DARK, MOSS, EMBER, AMBER, WHITE_HOT = range(7, 15)


def shifted(mask, right, down):
    out = np.zeros_like(mask)
    high, wide = mask.shape
    out[max(down, 0) : high + min(down, 0), max(right, 0) : wide + min(right, 0)] = mask[
        max(-down, 0) : high + min(-down, 0), max(-right, 0) : wide + min(-right, 0)
    ]

    return out


def beside(mask):
    out = np.zeros_like(mask)
    for right, down in SIDES:
        out |= shifted(mask, right, down)

    return out & ~mask


class Board:
    def __init__(self, size, feet):
        self.cells = np.full((size[1], size[0]), CLEAR)
        self.feet = feet
        self.trail = []

    def place(self, grid, along=0, up=0):
        """The whole board's cells a grid covers when its spot stands `along`, `up` from the feet."""
        out = np.full_like(self.cells, CLEAR)
        top, left = self.feet[1] - up - grid.up, self.feet[0] + along - grid.ahead
        for (y, x), tone in np.ndenumerate(grid.tones):
            if tone != CLEAR and 0 <= y + top < out.shape[0] and 0 <= x + left < out.shape[1]:
                out[y + top, x + left] = tone

        return out

    def lay(self, grid, along=0, up=0, edge=True, darker=0):
        self.lay_cells(self.place(grid, along, up), edge, darker)

    def lay_cells(self, cells, edge=True, darker=0):
        solid = cells != CLEAR
        if edge:
            self.cells[beside(solid) & (self.cells != CLEAR)] = OUTLINE

        stone = solid & (cells < OUTLINE)
        self.cells[solid] = cells[solid]
        if darker:
            self.cells[stone] = np.maximum(cells[stone] - darker, 0)

    def outlined(self):
        out = self.cells.copy()
        out[beside(self.cells != CLEAR) & (self.cells == CLEAR)] = OUTLINE
        for x, y, ink in self.trail:
            if 0 <= y < out.shape[0] and 0 <= x < out.shape[1] and out[y, x] == CLEAR:
                out[y, x] = ink

        return out

    def smear(self, cells):
        """What a blow leaves in the air, behind all of him: (along, up, ink) from the feet."""
        self.trail += [(self.feet[0] + along, self.feet[1] - 1 - up, ink) for along, up, ink in cells]


def cut_air(middle, reach, now, before):
    """The thin arc an edge leaves behind it between two angles, `reach` from what it turns round:
    three pixels wide at the edge, one where it began."""
    out = []
    for quarter in range(int(min(now, before) * 4), int(max(now, before) * 4)):
        share = abs(quarter / 4 - now) / abs(before - now)
        angle = np.radians(quarter / 4)
        for inward in range(1 + round(3 * (1 - share))):
            along = middle[0] + (reach - inward) * np.cos(angle)
            out.append((int(np.floor(along)), int(middle[1] + (reach - inward) * np.sin(angle)), 6 if inward < 2 else 5))

    return out
