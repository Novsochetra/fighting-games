"""A long seamless texture out of a short painting: pieces of it laid over each other, each joined to what lies
there along the line where the two are most alike, which is mostly a crack both have (after Kwatra's graph cut
textures). Pixels are chosen, never mixed. The cloth runs round both ways.
"""
from collections import deque

import numpy as np

from pk_sheet import solid

FOREVER = 10 ** 9


class Flow:
    """The cheapest cut between two sides of a net (Dinic)."""

    def __init__(self, size):
        self.edges = [[] for _ in range(size)]
        self.ends, self.room = [], []

    def join(self, one, other, room, back):
        for start, end, size in ((one, other, room), (other, one, back)):
            self.edges[start].append(len(self.ends))
            self.ends.append(end)
            self.room.append(size)

    def levels(self, source):
        level = [-1] * len(self.edges)
        level[source] = 0
        queue = deque([source])
        while queue:
            at = queue.popleft()
            for edge in self.edges[at]:
                if self.room[edge] > 0 and level[self.ends[edge]] < 0:
                    level[self.ends[edge]] = level[at] + 1
                    queue.append(self.ends[edge])

        return level

    def step(self, at, level, tried):
        """The next open edge a level down, or None."""
        while tried[at] < len(self.edges[at]):
            edge = self.edges[at][tried[at]]
            if self.room[edge] > 0 and level[self.ends[edge]] == level[at] + 1:
                return edge
            tried[at] += 1

        return None

    def push(self, source, sink, level):
        tried = [0] * len(self.edges)
        path, at = [], source
        while True:
            edge = self.step(at, level, tried)
            if edge is not None:
                path.append(edge)
                at = self.ends[edge]
            elif at == source:
                return
            else:
                at = self.ends[path.pop() ^ 1]
                tried[at] += 1
            if at == sink:
                least = min(self.room[edge] for edge in path)
                for edge in path:
                    self.room[edge] -= least
                    self.room[edge ^ 1] += least
                path, at = [], source

    def side_of(self, source, sink):
        """Which nodes stay with the source."""
        level = self.levels(source)
        while level[sink] >= 0:
            self.push(source, sink, level)
            level = self.levels(source)

        return np.array(level) >= 0


def taken(unlike, old, new):
    """Which pixels the new piece takes: `old` and `new` are bound, the rest fall either side of the cheapest seam."""
    height, width = unlike.shape
    source, sink = height * width, height * width + 1
    flow = Flow(sink + 1)
    for y in range(height):
        for x in range(width):
            at = y * width + x
            for beside, inside in ((at + 1, x + 1 < width), (at + width, y + 1 < height)):
                if inside:
                    cost = int(unlike[y, x] + unlike[divmod(beside, width)]) + 2
                    flow.join(at, beside, cost, cost)
            if old[y, x]:
                flow.join(source, at, FOREVER, 0)
            elif new[y, x]:
                flow.join(at, sink, FOREVER, 0)

    return ~flow.side_of(source, sink)[:source].reshape(height, width)


def rim_of(paint):
    """The outermost pixels of a piece, where what lies there already has to stay."""
    padded = np.pad(paint, 1)
    inside = np.logical_and.reduce([np.roll(padded, step, axis) for step in (1, -1) for axis in (0, 1)])

    return ~inside[1:-1, 1:-1]


class Quilt:
    def __init__(self, width, height):
        self.width, self.height = width, height
        self.canvas = np.zeros((height, width, 4))

    def at(self, x, y, piece):
        rows, columns = piece.shape[:2]

        return np.ix_((np.arange(rows) + y) % self.height, (np.arange(columns) + x) % self.width)

    def unlike(self, x, y, piece):
        """How far each pixel is from what lies there, and where the two overlap."""
        below = self.canvas[self.at(x, y, piece)]

        return np.abs(below[..., :3] - piece[..., :3]).sum(-1) / 3, solid(below) & solid(piece)

    def cost(self, x, y, piece):
        unlike, both = self.unlike(x, y, piece)

        return (unlike * both).sum() / max(1, both.sum())

    def lay(self, x, y, piece, core=0.4):
        """`core`: the share of the piece's middle that is laid whatever it covers."""
        paint = solid(piece)
        unlike, both = self.unlike(x, y, piece)
        rows, columns = np.indices(paint.shape)
        height, width = paint.shape
        heart = (np.abs(rows - (height - 1) / 2) < height * core / 2) & (np.abs(columns - (width - 1) / 2) < width * core / 2)
        old = (both & rim_of(paint)) | ~paint
        new = paint & (~both | (heart & ~old))
        mine = (taken(unlike, old, new) & paint) | (paint & ~both)
        at = self.at(x, y, piece)
        self.canvas[at] = np.where(mine[..., None], piece, self.canvas[at])
