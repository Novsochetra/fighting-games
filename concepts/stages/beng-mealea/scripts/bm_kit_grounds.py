"""The grounds of the kits bank, cause, deck, rubble and heap as the zones lay them, so each kit is one
picture painted for its own road: every slab, root and tuft has its place in the world and comes once.

    ground = Ground('rubble', skip=112)
    ground.tops, ground.undersides, ground.sides    # its edges, in the picture's own columns and rows
    ground.fill(art), ground.fringe(art)            # what the game wants, cut from that one picture

`bm_kit_grounds.json` is written by bm_kit_grounds.mjs from the game's own layout; `bm_kit_grounds_moat.json` is
the whole of the bank and the causeway as the kits were painted for them.
"""
import json
from dataclasses import replace
from pathlib import Path

import numpy as np
from PIL import Image

from bm_kit_atlas import CELL, HALF
from bm_kit_road import ROOT, TALL, Road

FILES = [Path(__file__).with_name(f'bm_kit_grounds{part}.json') for part in ('_moat', '')]
# past its ends a stretch goes on for as far as the stones of its neighbour reach into it
OVER = 8


class Stretch(Road):
    """One stretch of a kit, and a column of its neighbour's ground on each side of it."""

    def __init__(self, laid, width):
        rows = np.array([[mark == '#' for mark in row] for row in laid['rows']])
        # a stretch over open water begins where its ground does
        bare = int(np.argmax(rows[:, 1:-1].any(0)))
        self.first, self.width, self.solid = (laid['first'] + bare) * CELL, width, rows[:, bare:]
        self.span = (self.solid.shape[1] - 2) * CELL

    def is_solid(self, row, column):
        if row >= len(self.solid):
            return True

        return bool(self.solid[max(row, 0), np.clip(column + 1, 0, self.solid.shape[1] - 1)])

    def sides(self):
        out = []
        for column in range(self.span // CELL):
            for hand, beside in (('l', column - 1), ('r', column + 1)):
                out += self.sides_of(column, beside, hand)

        return out


def laid_of(kit):
    """The stretches of a kit, as they are written down."""
    return {name: laid for file in FILES for name, laid in json.loads(file.read_text()).items()}[kit]


def width_for(stretches):
    """The narrowest picture that shows every stretch in columns of its own, clear of the others by more than a
    neighbour's stones reach."""
    for width in range(6 * 64, 3000, 64):
        taken = np.zeros(width, int)
        for one in stretches:
            columns = np.arange(one.first - OVER, one.first + one.span + OVER)
            if len(columns) <= width:
                taken[columns % width] += 1
            else:
                taken[:] = 9

        if taken.max() == 1:
            return width

    raise ValueError('no width keeps the stretches apart')


class Ground:
    def __init__(self, kit, skip=0):
        laid = laid_of(kit)
        width = width_for([Stretch(one, 1) for one in laid])
        self.stretches = [Stretch(one, width) for one in laid]
        self.width, self.skip, self.size = width, skip, (width, TALL - skip)
        self.solid = np.ones((TALL, width), bool)
        self.used = np.zeros(width, bool)
        for one in self.stretches:
            self.lay(one)

        self.solid = self.solid[skip:]
        self.tops, self.undersides, self.sides = (self.placed(kind) for kind in ('tops', 'undersides', 'sides'))

    def lay(self, stretch):
        pixels = stretch.solid[:, 1:-1].repeat(HALF, 0).repeat(CELL, 1)
        pixels = np.pad(pixels, ((0, 0), (OVER, OVER)), mode='edge')
        columns = np.arange(stretch.first - OVER, stretch.first + stretch.span + OVER) % self.width
        self.solid[:, columns] = pixels
        self.used[columns[OVER:-OVER]] = True

    def placed(self, kind):
        """A kind of edge of every stretch, its columns the picture's (`left` may be past its width)."""
        out = []
        for one in self.stretches:
            by = one.first % self.width
            for edge in getattr(one, kind)():
                rows = {name: getattr(edge, name) - self.skip for name in ('y', 'top', 'foot') if hasattr(edge, name)}
                across = {name: getattr(edge, name) + by for name in ('x', 'left', 'right') if hasattr(edge, name)}
                out.append(replace(edge, **rows, **across))

        return out

    def at(self, world):
        """The picture's column of a column of the world."""
        return world % self.width

    def beside(self, edges, world, row):
        """The row of the edge over or under a column of the world that lies nearest to `row`, None if there is
        none within a man's height: the road may have moved since."""
        at = self.at(world)
        rows = [edge.y for edge in edges if edge.left <= at < edge.right or edge.left <= at + self.width < edge.right]
        near = min(rows, key=lambda one: abs(one - row + self.skip), default=None)

        return near if near is not None and abs(near - row + self.skip) < 30 else None

    def fill(self, art):
        """The wall: solid all over, as a tile is, its unseen rows the lowest ones again."""
        rows = np.concatenate([art[-self.skip:], art]) if self.skip else art
        if self.skip > len(art):
            raise ValueError('more rows skipped than painted')

        out = rows.copy()
        out[..., 3] = 255

        return out

    def fringe(self, art, seen):
        """What hangs under every underside, where it is `seen`, cut so that the game sets it back where it was
        painted."""
        art = np.where(seen[..., None], art, 0).astype(np.uint8)
        deep = {edge: self.depth_of(art, edge) for edge in self.undersides}
        tall = max(deep.values())
        out = np.zeros((tall, self.width, 4), np.uint8)
        for edge in self.undersides:
            rows = min(tall, edge.room)
            columns = np.arange(edge.left, edge.right) % self.width
            first = edge.y - ROOT
            out[tall - rows:, columns] = art[first:first + rows, columns]

        return Image.fromarray(out)

    def depth_of(self, art, edge):
        columns = np.arange(edge.left, edge.right) % self.width
        first = edge.y - ROOT
        painted = np.flatnonzero((art[first:first + edge.room, columns, 3] > 0).any(1))

        return painted[-1] + 1 if len(painted) else 1
