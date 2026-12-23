"""Packs her sheet tighter than tools/sheet_packing.py does: her frames are of every shape, and laid in
rows a tenth of the picture stays empty. Here the lowest gap is filled first, by the piece that fits it
best, and the best sheet of a few hundred is bettered a little at a time."""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / 'tools'))
from sheet_packing import blank, cut_frames, save_like, unique_pieces  # noqa: E402

WIDTHS = (420, 1300)
TRIES = 300
BETTERINGS = 5000
# hardly a piece is narrower than this
NARROW = 62
BESIDE_NOTHING = 10**6


class Skyline:
    """How low each stretch of the sheet still is, as runs of (left, right, how high it is filled)."""

    def __init__(self, width):
        self.runs = [[0, width, 0]]

    def lowest(self):
        """The first of the lowest runs, and how much lower it is than what stands beside it."""
        at = min(range(len(self.runs)), key=lambda i: self.runs[i][2])
        sides = [self.runs[i][2] for i in (at - 1, at + 1) if 0 <= i < len(self.runs)]

        return at, min(sides, default=BESIDE_NOTHING) - self.runs[at][2]

    def fill(self, at, wide, high):
        """Raises the left of a run, or the whole of it."""
        left, right, floor = self.runs[at]
        rest = [[left + wide, right, floor]] if left + wide < right else []
        self.runs[at : at + 1] = [[left, left + wide, floor + high], *rest]
        for i in (at + 1, at):
            if 0 < i < len(self.runs) and self.runs[i][2] == self.runs[i - 1][2]:
                self.runs[i - 1][1] = self.runs[i][1]
                del self.runs[i]


def fitting(sizes, liked, room, rise):
    """The piece for a gap: one that fills its width or evens out its height, or a big one, and never one
    that leaves a gap too narrow for any other; `liked` is how much each is wanted now, less than 0 once laid."""
    left = room - sizes[:, 0]
    worth = liked + (left == 0) * 60 + (sizes[:, 1] == rise) * 25 - ((left > 0) & (left < NARROW)) * left * 0.25
    worth[(left < 0) | (liked < 0)] = -np.inf
    best = int(worth.argmax())

    return best if np.isfinite(worth[best]) else None


def laid(sizes, width, wanted):
    """The spots of the pieces on a sheet this wide, and how high it gets."""
    skyline, spots, liked = Skyline(width), {}, wanted.copy()
    while len(spots) < len(sizes):
        at, rise = skyline.lowest()
        left, right, floor = skyline.runs[at]
        index = fitting(sizes, liked, right - left, rise)
        if index is None:
            skyline.fill(at, right - left, rise)
            continue

        wide, high = (int(side) for side in sizes[index])
        spots[index] = left, floor
        liked[index] = -1
        skyline.fill(at, wide, high)

    return spots, max(run[2] for run in skyline.runs)


def smallest(pieces):
    """The least sheet it finds: its area, width, height and the spots. The dice are the same each time, so
    the same frames give the same sheet."""
    sizes = np.array([piece.size for piece in pieces])

    def tried(width, wanted):
        spots, high = laid(sizes, width, wanted)

        return width * high, width, high, spots, wanted

    dice = np.random.default_rng(7)
    big = sizes @ (0.5, 0.35)
    tries = (tried(int(dice.integers(*WIDTHS)), big + dice.random(len(big)) * dice.choice((0, 10, 30, 60))) for _ in range(TRIES))
    best = min(tries, key=lambda one: one[0])
    for _ in range(BETTERINGS):
        width = int(np.clip(best[1] + dice.integers(-6, 7) * (dice.random() < 0.5), *WIDTHS))
        moved = (dice.random(len(big)) < 0.08) * dice.normal(0, 30, len(big))
        other = tried(width, np.maximum(best[4] + moved, 0))
        best = min(best, other, key=lambda one: one[0])

    return best[:4]


def pack(sheet, frame_size, path):
    """Writes the packed sheet and gives back the entries of its atlas and its size in pixels."""
    pieces, frames = unique_pieces(sheet, cut_frames(sheet, *frame_size))
    area, width, high, spots = smallest(pieces)
    packed = blank(sheet, (width, high))
    for index, spot in spots.items():
        packed.paste(pieces[index], spot)

    save_like(packed, sheet, path)

    return [[None if frame is None else [*spots[frame[0]], *pieces[frame[0]].size, frame[1], frame[2]] for frame in row] for row in frames], area
