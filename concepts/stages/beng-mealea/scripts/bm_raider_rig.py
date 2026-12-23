"""A raider's frame, and his parts cut from his pictures or drawn by hand set down on it.

Places are told from his feet: x ahead of them, y up from the floor, so (0, 0) is the pixel his anchor
stands on.
"""
from dataclasses import dataclass

import numpy as np
from PIL import Image, ImageDraw

from bm_raider_inks import CLEAR, OUTLINE
from bm_raider_layers import moved, onto, rim_of, without_crumbs


@dataclass(frozen=True)
class Stage:
    """A raider's frame: its size, the pixel his feet stand on, and his inks."""

    size: tuple
    feet: tuple
    inks: object

    def empty(self):
        wide, high = self.size

        return np.full((high, wide), CLEAR)

    def spots(self):
        """Every pixel's middle, as x ahead of his feet and y up from the floor."""
        wide, high = self.size
        down, along = np.mgrid[0:high, 0:wide]

        return along - self.feet[0] + 0.5, self.feet[1] - down - 0.5

    def stood(self, shrunk):
        """A shrunk pose on the frame, its feet on his anchor. Nothing of it may fall outside."""
        grid, (ahead, up) = shrunk
        rows, columns = np.nonzero(grid != CLEAR)
        down, along = rows - up + self.feet[1], columns - ahead + self.feet[0]
        out = self.empty()
        inside = (down >= 0) & (down < self.size[1]) & (along >= 0) & (along < self.size[0])
        out[down[inside], along[inside]] = grid[rows[inside], columns[inside]]

        return out

    def area(self, *corners):
        """The pixels inside a many-cornered shape, its edge with them."""
        points = [(self.feet[0] + x, self.feet[1] - 1 - y) for x, y in corners]
        sheet = Image.new('1', self.size)
        ImageDraw.Draw(sheet).polygon(points, fill=1, outline=1)

        return np.asarray(sheet)

    def box(self, left, low, right, high):
        """The pixels from (left, low) to (right, high), both with them."""
        return self.area((left, low), (right, low), (right, high), (left, high))

    def stroke(self, *corners):
        """The pixels of a line one thick through these places."""
        sheet = Image.new('1', self.size)
        ImageDraw.Draw(sheet).line([(self.feet[0] + x, self.feet[1] - 1 - y) for x, y in corners], fill=1)

        return np.asarray(sheet)

    def cut(self, layer, where, only=None):
        """What of a layer lies `where`, of some inks alone if they are named."""
        kept = where & (np.isin(layer, [self.inks.at[name] for name in only]) if only else True)

        return np.where(kept, layer, CLEAR)

    def without(self, layer, *where):
        out = layer.copy()
        for place in where:
            out[place] = CLEAR

        return out

    def drawing(self, rows, key):
        """A part drawn by hand, a letter a pixel, as a small grid of his inks."""
        lines = [row.strip() for row in rows.strip('\n').split('\n')]

        ink = {letter: self.inks.at[name] for letter, name in key.items()} | {'.': CLEAR}
        wide = max(map(len, lines))

        return np.array([[ink[letter] for letter in line.ljust(wide, '.')] for line in lines])

    def placed(self, small, left, top):
        """A small grid on the frame, its left top pixel at (left, top)."""
        out = self.empty()
        rows, columns = np.nonzero(small != CLEAR)
        out[self.feet[1] - 1 - top + rows, self.feet[0] + left + columns] = small[rows, columns]

        return out

    def painted(self, rows, left, top, key):
        return self.placed(self.drawing(rows, key), left, top)

    def longer(self, layer, where, row, by):
        """What of a leg lies `where` and under `row` goes down by `by`, the row itself running on."""
        out = self.without(layer, where)
        high = self.feet[1] - 1 - row
        part = np.where(where, layer, CLEAR)
        low = moved(part, 0, -by)
        low[: high + by] = CLEAR
        part[high:] = CLEAR
        for step in range(by):
            part[high + step] = np.where(where[high], layer[high], CLEAR)

        return onto(out, np.where(low != CLEAR, low, part), line=False)

    def leaning(self, layer, still, over, by):
        """A layer bent by whole rows: still at the row `still`, `by` pixels ahead at the row `over`, each row between
        them its share. A chest bends up from the belt, a leg down from the hip."""
        out = self.empty()
        up = self.spots()[1][:, 0]
        share = np.floor(np.clip((up - still) / (over - still), 0, 1) * by + 0.5).astype(int)
        for step in np.unique(share):
            rows = share == step
            out[rows] = moved(layer, int(step), 0)[rows]

        return out

    def picture(self, layer, light=None):
        """The finished frame: his one dark outline round everything, outside it, and `light` in the air behind that,
        which has none."""
        layer = without_crumbs(layer)
        solid = layer != CLEAR
        if solid[0].any() or solid[-1].any() or solid[:, 0].any() or solid[:, -1].any():
            raise ValueError('a pose reaches the edge of its frame')

        out = np.zeros((*layer.shape, 4), np.uint8)
        out[solid] = np.column_stack([self.inks.colours[layer[solid]], np.full(solid.sum(), 255)])
        out[rim_of(solid)] = (*OUTLINE, 255)
        if light is not None:
            bare = (light != CLEAR) & (out[..., 3] == 0)
            out[bare] = np.column_stack([self.inks.colours[light[bare]], np.full(bare.sum(), 255)])

        return Image.fromarray(out)
