"""The moat's tower shell: slim, bare, dark red brick with nothing carved on it, round shouldered with age and
split at its crown. It has stood in the damp for so long that its foot is black and grown with moss, and a fig
has let roots down it from the top.

`sp_topples.py shell` stands it, fells it and lays it over the water: all of them are this one wall.
"""
import numpy as np

from sp_mason import COURSE, FLAT, INSIDE, Look, Wall, rgb
from sp_mason_bricks import cored, laid
from sp_mason_growth import damp, moss, root
from sp_mason_wear import back_wall, cracked, crowned, knocked_out, putlogs, stained, steps, weathered

WIDE, TALL, STANDS = 36, 155, 130
SPARE = 118

FACE = ['#1c2f3a', '#2b434e', '#444049', '#5c343a', '#743830', '#944937', '#b05f42', '#c87c54', '#dea077', '#efc8a0']
CORE = ['#192833', '#2a3842', '#46343a', '#5c3432', '#713a30', '#804130', '#985238', '#b06c4a', '#c88c66', '#dcb08a']
LOOK = Look(
    face=FACE, core=CORE, length=(6, 9), fade=0.1, uneven=0.45, seed=23,
    sides=[(0.16, 0.96, 0.9), (0.64, 0.76, 0.56), (1.0, 0.42, 0.2)],
    down=[(0.16, 0.97, 0.9), (0.46, 0.78, 0.54), (1.0, 0.4, 0.14)],
)
CROWN = [(0, 0), (5, 4), (9, 12), (13, 30), (17, 22), (21, 15), (25, 22), (28, 40)]
BEHIND = [(0, 60), (10, 20), (14, 13), (18, 60)]
GRASS = [(3, 0, 6), (7, 4, 5), (23, 15, 6), (26, 22, 4), (29, 40, 4), (14, 30, 4), (10, 79, 4)]
RAGGED = [0, 0, 1, 1, 0, 0, 0, 2, 0, 0, 1, 0, 0, 0, 1, 1, 0, 2, 0, 0, 0, 1, 0, 0, 1, 0, 0, 2, 1, 0, 0]
# what bursts out from under it as it strikes, course by course from the foot
BURST = [0, 0, 0, 0, 3, 6, 14, 17, 19, 15, 9, 6, 12, 17, 21, 22, 20, 14, 8, 5, 3, 6, 4, 7, 4, 9, 14, 9, 4]
# bricks standing up out of its walk line, or gone from it, by course
UNEVEN = {3: 1, 6: -2, 7: -1, 11: 2, 14: -1, 17: 1, 18: 2, 21: -2, 24: 1, 26: -1}
# what it broke into where it struck the court's bank, on what is left of its crown: (x from the bank, row
# under its walk line, how long, the step of `FACE` it is lit at)
LANDED = [
    (-17, 31, 9, 1), (-7, 32, 9, 1), (3, 31, 7, 1), (-13, 26, 8, 2), (-4, 27, 8, 1), (4, 26, 6, 1), (-16, 21, 7, 2),
    (-8, 21, 8, 2), (1, 21, 7, 2), (-11, 16, 8, 4), (-2, 16, 7, 3), (-7, 11, 7, 6), (1, 11, 6, 5), (-3, 6, 7, 7),
]
# down, only its upper side is in the sun: (how far under it a brick's middle is, the step it is lit at there). Under a
# course and a half it lies in the water's own teal, so whoever wades before it stands out
LIT_DOWN = [(0, 8.6), (5, 7.4), (9, 4.0), (12, 2.7), (18, 1.6), (36, 1.0)]
# loose bricks on its walk, by the span's two ends: (from which, x from it, how long, the step it is lit at), then crumbs
LOOSE = [(0, 9, 7, 6), (0, 20, 4, 5), (1, -27, 5, 6), (1, -12, 7, 7), (1, -3, 4, 5)]
GRIT = [(0, 5), (0, 26), (0, 31), (1, -34), (1, -18), (1, 6)]

# what is left standing once it is down: two courses and a half, broken off in steps, its core showing
BROKEN_OFF = (15, [(0, 4), (5, 1), (9, 0), (14, 3), (18, 7), (22, 5), (26, 9), (31, 12), (35, 13)])
# the footing it stands in, brick by brick: (x from its right foot, row from its sole, how long, the step of
# `FACE` it is lit at), some of them over the coping, then what has crumbled off it either side
BED = [
    (-41, -2, 7, 6), (-37, 1, 8, 7), (-28, 2, 6, 6), (-34, -3, 7, 6), (-26, -2, 9, 6), (-20, 1, 7, 6), (-16, -3, 8, 5),
    (-11, 2, 7, 5), (-8, -2, 7, 4), (-1, -1, 7, 4), (3, 2, 6, 5),
]
CRUMBS = [(-46, 3, 7), (-43, 2, 6), (-31, 5, 6), (8, 1, 4), (11, 3, 5), (-3, 5, 4)]
# it slips off its footing as it goes over, and takes the bricks on that side along
SLIPS_AT = 20


def spans(first, edges):
    return {first - i: edge for i, edge in enumerate(edges)}


def shaded_edge(y):
    course = (TALL - 1 - y) // COURSE

    return WIDE - round(course * 0.2) - RAGGED[course]


def missing(wall):
    top = TALL // COURSE
    cored(wall, spans(top - 6, [(15, 22), (12, 23), (12, 26), (14, 25), (17, 23)]))
    cored(wall, spans(top - 13, [(8, 13), (5, 16), (5, 14)]))
    cored(wall, spans(top - 17, [(22, 28), (18, 30), (20, 31), (23, 29)]))


def worn(wall):
    weathered(wall, seed=9, depth=0.5)
    top = TALL // COURSE
    knocked_out(wall, [(4, top - 9, 5), (23, top - 12, 5), (9, top - 20, 4)])
    putlogs(wall, [(20, top - 14), (6, top - 17)])
    stained(wall, [(8, 48, 3, 24), (18, 58, 3, 30), (24, 40, 2, 30), (12, 82, 3, 30)])
    cracked(wall, [(17, 24), (20, 34), (18, 48), (23, 60), (22, 74), (26, 88), (25, 104), (29, 150)])


def grown(wall):
    root(wall, [(11, 10), (9, 30), (11, 48), (9, 68), (12, 88)], seed=6)
    root(wall, [(22, 17), (24, 34), (23, 52), (26, 66)], seed=7, wide=2)
    root(wall, [(10, 40), (5, 52), (4, 64)], seed=8, wide=1)
    damp(wall, 44)
    foot = wall.height - 1
    moss(wall, [(0, foot, 36, 7), (0, foot - 10, 7, 4), (14, foot - 10, 9, 3), (4, foot - 20, 8, 3), (24, foot - 15, 8, 3),
                (17, foot - 25, 6, 2), (0, foot - 35, 6, 3), (10, foot - 40, 6, 2)], seed=2)


def wall(height=STANDS, lying=False):
    """the shell, `height` tall; `lying` with the sun as it falls on it once it is down"""
    shell = laid(Wall(LOOK, WIDE, TALL, shaded_edge, lying=lying))
    missing(shell)
    worn(shell)
    crowned(shell, steps(CROWN, WIDE))
    back_wall(shell, BEHIND, 18)
    shell.without(SPARE - (TALL - height), SPARE)
    grown(shell)

    return shell


def shaded_under(shell):
    """the light it has once it lies there, brick by brick: what was a wall's side is its dark underside now"""
    rng = np.random.default_rng(4)
    depths, steps_down = zip(*LIT_DOWN)
    for x0, x1, top in shell.laid:
        rows, columns = slice(max(0, top), max(0, top + COURSE)), slice(x0, x1)
        own = shell.kind[rows, columns] != 0
        if own.any():
            lit = np.interp((x0 + x1) / 2, depths, steps_down) + rng.normal(0, 0.4)
            part = shell.tone[rows, columns]
            part[own] += min(0, lit - float(np.median(part[own])))

    # what grows on it, and the raw core where it burst, go down with the bricks round them
    under = np.arange(shell.width) >= 12
    painted = (shell.kind == FLAT) & under[None]
    shell.flat[painted] *= (0.52, 0.66, 0.68)
    shell.tone[(shell.kind == INSIDE) & under[None]] -= 1.0
    shell.tone[:, 13:] = np.minimum(shell.tone[:, 13:], 3.4)


def one_brick(canvas, at, long, step):
    x, y = at
    tones = [rgb(FACE[min(9, step + 1)]), rgb(FACE[step]), rgb(FACE[step]), rgb(FACE[max(0, step - 3)])]
    for dy, tone in enumerate(tones):
        canvas[y + dy, x:x + long] = (*tone, 255)

    canvas[y:y + 4, x + long - 1] = (*rgb(FACE[max(0, step - 3)]), 255)
    canvas[y + 4, x:x + long] = (*rgb(FACE[0]), 255)


def bedded(canvas, foot, angle):
    """uneven courses under it and over the quay's lip, so its sole is never one line"""
    for x, y, long, step in BED:
        if angle < SLIPS_AT or x < -12:
            one_brick(canvas, (foot[0] + x, foot[1] + y - 1), long, step)

    for x, y, step in CRUMBS:
        canvas[foot[1] + y, foot[0] + x:foot[0] + x + 2] = (*rgb(FACE[step]), 255)
        canvas[foot[1] + y + 1, foot[0] + x:foot[0] + x + 2] = (*rgb(FACE[1]), 255)


def landed(canvas, bank):
    """a slope of its own bricks against the bank, where its crown ends short of it"""
    for x, y, long, _ in LANDED:
        canvas[bank[1] + y - 1:bank[1] + y + 6, bank[0] + x - 1:bank[0] + x + long + 2] = (*rgb(FACE[0]), 255)

    for x, y, long, step in LANDED:
        one_brick(canvas, (bank[0] + x, bank[1] + y), long, step)


def strewn(canvas, span):
    """a few of its own bricks lying loose on it, no bigger than those they broke from, each on its own shade"""
    *ends, walk = span
    for end, x, long, step in LOOSE:
        left = ends[end] + x
        for row, tone in ((3, min(9, step + 2)), (2, step), (1, step - 2)):
            canvas[walk - row, left:left + long] = (*rgb(FACE[tone]), 255)

        canvas[walk - 3:walk, left + long - 1] = (*rgb(FACE[step - 3]), 255)
        canvas[walk, left:left + long + 1] = (*rgb(FACE[3]), 255)

    for end, x in GRIT:
        canvas[walk - 1, ends[end] + x:ends[end] + x + 2] = (*rgb(FACE[7]), 255)
