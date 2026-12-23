"""How a zone's ground lies, for a kit whose wall is painted for its road and not tiled: the walk lines,
the sides and the undersides of `bm_kit_road.json` (written by bm_kit_road.mjs from the game's own
layout), in pixels from the road's first column."""
import json
from dataclasses import dataclass
from itertools import groupby
from pathlib import Path

import numpy as np

from bm_kit_atlas import CELL, HALF

FILE = Path(__file__).with_name('bm_kit_road.json')
TALL = 256
# how the game cuts the strip under a low roof (bm_kit_fringe_run.py)
ROOT, CLEAR, TIPS = 5, 40, 8


@dataclass(frozen=True)
class Edge:
    """A level edge: a walk line or an underside. `ends` is what is past each end of it: `open` air, or
    the `wall` of ground that goes on up (past a walk line) or down (past an underside)."""
    y: int
    left: int
    right: int
    ends: tuple
    room: int = 0


@dataclass(frozen=True)
class Side:
    """An upright edge at the column `x`; `hand` is the side the air is on. `phase` is the row of the
    atlas's own 32 rows its first row takes."""
    x: int
    top: int
    foot: int
    hand: str
    phase: int
    under_roof: bool
    on_floor: bool


def runs(marks):
    """The stretches of true marks as (first, past the last)."""
    at = 0
    for is_on, group in groupby(marks):
        long = len(list(group))
        if is_on:
            yield at, at + long

        at += long


class Road:
    """The grid of a kit's stretch of road, half a block to a row, and solid stone past its end, so the
    picture is `width` wide and closes on itself."""

    def __init__(self, kit, width):
        laid = json.loads(FILE.read_text())[kit]
        self.first, self.width = laid['first'] * CELL, width
        rows = np.array([[mark == '#' for mark in row] for row in laid['rows']])
        self.span = rows.shape[1] * CELL
        self.solid = np.pad(rows, ((0, 0), (0, width // CELL - rows.shape[1])), mode='edge')

    def is_solid(self, row, column):
        if row < 0:
            return bool(self.solid[0, column % self.solid.shape[1]])

        return row >= len(self.solid) or bool(self.solid[row, np.clip(column, 0, self.solid.shape[1] - 1)])

    def level(self, row, is_edge, past):
        for first, last in runs([is_edge(column) for column in range(self.span // CELL)]):
            ends = tuple('wall' if self.is_solid(past, column) else 'open' for column in (first - 1, last))
            yield first * CELL, last * CELL, ends

    def tops(self):
        """Every walk line, the highest first."""
        out = []
        for row in range(1, len(self.solid)):
            starts = lambda column: self.is_solid(row, column) and not self.is_solid(row - 1, column)
            out += [Edge(row * HALF, *run) for run in self.level(row, starts, row - 1)]

        return out

    def undersides(self):
        out = []
        for row in range(len(self.solid) - 1):
            ends = lambda column: self.is_solid(row, column) and not self.is_solid(row + 1, column)
            for left, right, past in self.level(row, ends, row + 1):
                room = min(self.room_under(row, column) for column in range(left // CELL, right // CELL))
                out.append(Edge((row + 1) * HALF, left, right, past, room + ROOT))

        return out

    def room_under(self, row, column):
        rows = 0
        while not self.is_solid(row + 1 + rows, column):
            rows += 1

        return max(TIPS, rows * HALF - CLEAR)

    def sides(self):
        out = []
        for column in range(self.span // CELL):
            for hand, beside in (('l', column - 1), ('r', column + 1)):
                if 0 <= beside < self.span // CELL:
                    out += self.sides_of(column, beside, hand)

        return out

    def sides_of(self, column, beside, hand):
        marks = [self.is_solid(row, column) and not self.is_solid(row, beside) for row in range(len(self.solid))]
        for first, last in runs(marks):
            top = first
            while top > 0 and self.is_solid(top - 1, column):
                top -= 1

            x = (column + (hand == 'r')) * CELL
            yield Side(
                x, first * HALF, last * HALF, hand, HALF * (top % 2), top < first, self.is_solid(last, column),
            )

    def laid(self, picture):
        """A picture of the road rolled onto the world's own columns, as the game tiles it."""
        return np.roll(picture, self.first % self.width, 1)
