"""The edges of a kit, each of whole rounded stones: the sides' quoins, the corners, the lone block, thin
courses for a ledge and an underside, and grass or sand that hangs over an end.
"""
import numpy as np

from pk_sheet import clear, light, solid
from pk_sheet_runs import CELL, LIP, over, shadowed
from pk_sheet_stones import INK, SUN, framed, is_dark, mixed, rounded, toned
from pk_sheet_wall import Wall, lay_thin

SIDE_CELLS = 8


def quoin(mason, stone, hand, size, inset=0):
    """A corner stone in a cell of its own, its outer corners round, its outer line on the cell's edge."""
    width, tall = size
    outer = 'tl bl' if hand == 'l' else 'tr br'
    made = framed(rounded(rounded(mason.finished(stone, (width, tall)), 'tl tr bl br', (1,)), outer, (2, 1)))
    cell = clear(CELL, CELL)
    # its upper line is the joint of the stone over it
    shown = made[1:1 + CELL]
    left = inset if hand == 'l' else CELL - inset - shown.shape[1]
    cell[:len(shown), left:left + shown.shape[1]] = shown

    return cell


def side(mason, stones, hand, tall=CELL - 1):
    """Eight quoins down a side, wide and narrow in turn, each a pixel in or out of the last."""
    cells = []
    for i in range(SIDE_CELLS):
        stone = stones[i % len(stones)]
        inset = int(i % 3 == 1)
        width = min(CELL - 2 - inset, [14, 11, 13, 10][i % 4])
        cells.append(quoin(mason, stone, hand, (width, tall), inset))

    return np.concatenate(cells)


def foot_corner(mason, stone, hand, tall=13):
    return quoin(mason, stone, hand, (14, tall))


def snug(mat):
    """An end of the painter's grass, every column brought up to the walk line, so the line is whole to its end."""
    out = np.zeros_like(mat)
    for x in range(mat.shape[1]):
        column = mat[:, x]
        paint = np.flatnonzero(solid(column[None])[0])
        first = paint.min() if len(paint) else LIP
        gap = max(0, first - LIP)
        out[:len(mat) - gap, x] = column[gap:]

    return out


def drooped(mat, hand, tips=(2, 5, 8, 6, 7, 4), rise=(0, 1, 2)):
    """The mat's outermost blades hang down over the corner and stand no higher than it, so it is round there and never
    cut straight. `rise`: the rows left over the walk line, from the outermost column in."""
    out = mat.copy()
    for i, down in enumerate(tips):
        x = i if hand == 'l' else mat.shape[1] - 1 - i
        paint = np.flatnonzero(solid(mat[:, x][None])[0])
        last = mat[paint[paint >= LIP].max(), x].copy()
        for y in range(LIP, LIP + down):
            if not solid(out[y, x][None])[0]:
                out[y, x] = [*(last[:3] * (0.9 - 0.05 * (y - LIP))), 255]
        out[LIP + down:, x] = 0
    for i, rows in enumerate(rise):
        out[:LIP - rows, i if hand == 'l' else mat.shape[1] - 1 - i] = 0

    return out


def end_of(corner, mat):
    """A corner stone under the end of a mat: a cell of blades over a cell of stone."""
    stone = np.concatenate([clear(LIP, CELL), corner])

    return over(shadowed(stone, mat), mat)


def thin_course(mason, width, tall, first=0, rows=CELL):
    """A run of low stones on their own joint: the body of a ledge one course thick, or the foot of a mass. If there
    are rows left, broken cobbles hang under it: over a low cave that is all of the fringe there is room for."""
    wall = Wall(mason, width, 1)
    lay_thin(wall, (0, width - 1), first, tall)
    out = wall.canvas[:rows].copy()
    line = first + tall + 1
    out[line:] = 0

    return cobbled(mason, out, line - 1) if line + 3 < rows else out


def cobbled(mason, course, line):
    """Small broken stones under a course, each its own size, some gaps between them left in dusk."""
    out = course.copy()
    room = len(course) - line - 1
    out[line:line + 2] = [*INK, 255]
    x = 0
    while x < course.shape[1] - 6:
        size = int(mason.random.integers(6, 13))
        tall = int(mason.random.integers(2, room))
        if mason.random.random() < 0.82 and x + size + 2 <= course.shape[1]:
            stone = mason.short[int(mason.random.integers(len(mason.short)))]
            made = toned(mason.finished(stone, (size, tall), (x / course.shape[1], 0.5)), 0.84)
            hung = framed(rounded(made, 'bl br', (2, 1) if tall > 3 else (1,)))[1:]
            at = np.s_[line + 1:line + 1 + len(hung), x:x + size + 2]
            out[at] = over(out[at], hung[:len(out) - line - 1])
        x += size + 1

    return out


def crested(part, down=0):
    """A part of a broken underside with a joint for its first row and the sun on the upper edge of its stones,
    let `down` a row or two: the foot it hangs from shows over it, so its root is no ruled line."""
    out = part.copy()
    out[0, solid(out)[0]] = [*INK, 255]
    rock = ~is_dark(out)
    rock[2:] = False
    bright = rock & (light(out) >= 150)
    out[bright, :3] *= 0.82
    out = mixed(out, rock & ~bright, SUN, 0.3)

    return np.concatenate([clear(down, part.shape[1]), out])
