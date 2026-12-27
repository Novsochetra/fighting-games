"""Lets whole stones settle against each other, as a mason does who tries one after another: only `pk_wall_painted_find.py`
uses it, and prints where they came to lie."""
import numpy as np

from pk_wall_painted_cut import FIRST, HIGH, WIDE, lay, sheet, solid
from pk_wall_painted_stones import grown
from pk_wall_painted_tones import stone

# how far a stone may go until it lies, and how far it gives way
LOOSE, AWAY = 6, 14


def free(taken, piece, place, gap):
    """Whether a stone has its joint all round it there."""
    height, width = piece.shape[:2]
    x, y = place[0] - FIRST, place[1]
    around = grown(np.pad(solid(piece), gap), gap)

    return not (taken[y - gap:y + height + gap, x - gap:x + width + gap] & around).any()


def settled(taken, piece, place, edge, gap):
    """A stone goes on until its joints are even: down onto what lies there, then to the left, but not past the band's own
    edge. `place`: its column and its first row."""
    at, first = place
    for _ in range(AWAY):
        if free(taken, piece, (at, first), gap):
            break
        first -= 1
    for aside, down in ((0, 1), (-1, 0), (0, 1)):
        for _ in range(LOOSE):
            if at + aside < edge or not free(taken, piece, (at + aside, first + down), gap):
                break
            at, first = at + aside, first + down

    return at, first


def coursed(lines, gap):
    """`lines`: (column, top row, height, rows of stones), the lowest band first: it lies on its own foot, each next one on
    what lies there. Gives (number, column, row) of every stone."""
    taken, found = np.zeros((HIGH, WIDE), bool), []
    _column, top, height, _rows = lines[0]
    taken[top + height + gap:] = True
    edges = {top: min(line[0] for line in lines if line[1] == top) for _column, top, *_rest in lines}
    for column, top, height, rows in lines:
        for step, row in enumerate(rows[::-1]):
            at = column
            for number in row:
                piece = stone(number)
                first = top + height - len(piece) if step == 0 else top
                place = settled(taken, piece, (at, first), edges[top], gap)
                taken |= solid(lay(sheet(), piece, *place))
                found.append((number, *place))
                at = place[0] + piece.shape[1] + gap

    return found
