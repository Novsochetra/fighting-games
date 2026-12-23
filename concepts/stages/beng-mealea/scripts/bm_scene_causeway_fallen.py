"""How the far temple fell: the stepped edge where a tower broke off, course by course, its core in shade behind
it, and what came down, squared blocks in a heap with a long stone or two lying slantwise over them."""
import numpy as np

from bm_scene_causeway_ruin import CLEAR, MOSS, STONE


def broken(ruin, points, box, seed=1):
    """Everything right of a line through `points` (x, row) inside `box` is gone, in steps of whole stones: each
    course ends where its last stone does, its top lit, the wall's core dark behind its face."""
    left, top, right, foot = box
    random = np.random.default_rng(seed)
    rows, columns = [row for _, row in points], [x for x, _ in points]
    row = top
    while row < foot:
        tall = int(random.integers(3, 5))
        edge = round(np.interp(row, rows, columns) + random.integers(-3, 4))
        ruin.tone[row:min(foot, row + tall), max(left, edge):right] = CLEAR
        for y in range(row, min(foot, row + tall)):
            inside = slice(max(left, edge - 6), edge)
            part = ruin.tone[y, inside]
            solid = ~np.isnan(part)
            core = np.linspace(2.4, 0.4, len(part))
            part[solid] = np.minimum(part, core + (2.6 if y == row else 0))[solid]
            ruin.ink[y, inside][solid] = STONE

        row += tall


def block(ruin, x, y, wide, tall, tone, lean=0):
    """One squared stone, its foot on row `y`: the sun on its top and left, its joint dark on its right."""
    for up in range(tall):
        push = round(lean * up)
        left, right = x + push, x + wide + push
        ruin.row(y - up, left, right, tone)
        ruin.row(y - up, left, left + 1, tone + 1.4)
        ruin.row(y - up, right - 1, right, tone - 2)

    top = round(lean * (tall - 1))
    ruin.row(y - tall + 1, x + top, x + wide + top - 1, tone + 2)
    ruin.row(y + 1, x + 1, x + wide, 0.4)


def heap(ruin, points, foot, seed=2, mossy=0.2):
    """Fallen blocks piled under the outline through `points` (x, row), those behind first."""
    random = np.random.default_rng(seed)
    columns, tops = [x for x, _ in points], [row for _, row in points]
    left, right = columns[0], columns[-1]
    ruled = lambda x: np.interp(x, columns, tops)
    # nothing shows between the stones but their own shade
    for x in range(left + 2, right - 1):
        ruin.box(x, ruled(x) + 3, x + 1, foot + 1, 0.6)

    row = int(min(tops)) + 4
    while row <= foot:
        x = left + int(random.integers(0, 4))
        while x < right - 3:
            wide, tall = int(random.integers(4, 9)), int(random.integers(3, 5))
            if row - tall >= ruled(x + wide / 2) - 1.5:
                near = (row - min(tops)) / max(1, foot - min(tops))
                lean = random.choice((0, 0, 0, 0.5, -0.5))
                block(ruin, x, row + int(random.integers(-1, 1)), wide, tall, 2.6 + near * 0.7 + random.uniform(-0.6, 0.7), lean)
                if random.random() < mossy:
                    ruin.row(row - tall + 1, x, x + wide - 1, 4.4, MOSS)

            x += wide + int(random.choice((0, 0, 1)))

        row += 3


def slanted(ruin, start, end, thick=4, tone=3.4):
    """A long stone lying from `start` down to `end`, one end up on the others."""
    (x0, y0), (x1, y1) = start, end
    for x in range(min(x0, x1), max(x0, x1)):
        share = (x - x0) / (x1 - x0)
        y = round(y0 + (y1 - y0) * share)
        for down in range(thick):
            tones = 6 if down == 0 else tone if down < thick - 1 else 0.8
            ruin.row(y + down, x, x + 1, tones)

    ruin.box(min(x0, x1), (y0 if x0 < x1 else y1) + 1, min(x0, x1) + 1, (y0 if x0 < x1 else y1) + thick, tone + 1.6)


def mossed(ruin, share=0.42, reach=5):
    """Moss where rain lies: on what looks up, thickest in the worn places, running down a little."""
    solid = ~np.isnan(ruin.tone)
    up = np.zeros(solid.shape)
    for by in range(reach):
        above = np.zeros(solid.shape, bool)
        above[by + 1:] = ~solid[:-by - 1]
        up = np.maximum(up, np.where(above, 1 - by / reach, 0))

    lit = np.nan_to_num(ruin.tone) > 1.5
    on = solid & lit & (ruin.wear + up * 0.75 > 1 - share)
    ruin.ink[on] = MOSS
    ruin.tone[on] = np.clip(ruin.tone[on] - 0.4, 1, 5)
