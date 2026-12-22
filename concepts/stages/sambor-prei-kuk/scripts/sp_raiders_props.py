"""What the raiders hold and swing, drawn by hand: a brick, a rope, a grappling hook, a swing's streak."""
import numpy as np

from sp_raiders_cell import turned

BRICK = """
.ooooooooooo.
olllllllllldo
olffffffsfffd
offsfffffffdd
offfffffsffdd
offffffffdddo
.ooooooooooo.
"""
BRICK_COLOURS = {'o': (74, 22, 24), 'l': (250, 180, 98), 'f': (230, 106, 40), 's': (190, 74, 34), 'd': (142, 48, 30)}


def baked_brick():
    """one brick at the sheet's own pixel size, lit from the upper left"""
    rows = BRICK.split()
    art = np.zeros((len(rows), len(rows[0]), 4))
    for y, row in enumerate(rows):
        for x, mark in enumerate(row):
            if mark != '.':
                art[y, x] = (*BRICK_COLOURS[mark], 255)

    return art


def arc(cell, middle, reach, sweep, tones):
    """the streak a swung thing leaves in the air: a crescent, thin where the swing began. `tones` are
    (how much of its thickness, colour), the widest first"""
    ys, xs = np.mgrid[0:cell.shape[0], 0:cell.shape[1]]
    far = np.hypot(xs - middle[0], ys - middle[1])
    angle = np.degrees(np.arctan2(ys - middle[1], xs - middle[0]))
    start, end = sweep
    along = (angle - start) / (end - start)
    outer, thick = reach
    for tone, (width, colour) in enumerate(tones):
        inner = outer - thick * width * np.clip(along, 0, 1) ** 1.4
        cell[(along > 0.06 + 0.12 * tone) & (along < 1) & (far <= outer) & (far > inner)] = (*colour, 255)


def rope(cell, points, tones=((214, 160, 92), (150, 98, 56))):
    """a rope one pixel wide run smoothly through `points`, its strands showing as darker pixels"""
    points = [np.array(point, float) for point in points]
    ends = [2 * points[0] - points[1], *points, 2 * points[-1] - points[-2]]
    laid = []
    for before, start, end, after in zip(ends, ends[1:], ends[2:], ends[3:]):
        for t in np.linspace(0, 1, 60):
            at = 0.5 * (2 * start + (end - before) * t + (2 * before - 5 * start + 4 * end - after) * t * t
                        + (3 * start - before - 3 * end + after) * t ** 3)
            spot = tuple(np.round(at).astype(int))
            if spot not in laid:
                laid.append(spot)

    for i, (x, y) in enumerate(laid):
        if 0 <= x < cell.shape[1] and 0 <= y < cell.shape[0]:
            cell[y, x] = (*tones[1 if i % 4 == 3 else 0], 255)


# the grappling hook, its shaft from (0, 0) along x and three prongs curling back from its crown
SHAFT_END, PRONG = 8, 4.6


def grapple_lines():
    crown = np.array((SHAFT_END, 0.0))
    turns = np.radians(np.linspace(0, 150, 14))
    lines = [np.stack([np.linspace(0, SHAFT_END + 1, 12), np.zeros(12)], axis=1)]
    for side in (-1, 1):
        bend = np.stack([np.sin(turns) * PRONG * 0.9, side * (1 - np.cos(turns)) * PRONG * 0.72], axis=1)
        lines.append(crown + bend)

    lines.append(np.stack([np.linspace(SHAFT_END, SHAFT_END + 5, 6), np.zeros(6)], axis=1))

    return lines


def grapple(cell, at, points, ink=(30, 32, 48)):
    """the hook drawn whole at any turn: steel two pixels thick, lit from the upper left, in ink"""
    height, width = cell.shape[:2]
    ys, xs = np.mgrid[0:height, 0:width]
    near, tip = np.full((height, width), 99.0), np.zeros((height, width))
    for line in grapple_lines():
        for i, spot in enumerate(line @ turned(points).T + np.array(at, float)):
            far = np.hypot(xs - spot[0], ys - spot[1])
            tip = np.where(far < near, i / len(line), tip)
            near = np.minimum(near, far)

    steel = near < 0.95
    around = np.zeros_like(steel)
    for dx, dy in ((0, 1), (1, 0), (0, -1), (-1, 0)):
        around |= np.roll(steel, (dy, dx), axis=(0, 1))

    above = np.roll(steel, 1, axis=0)
    cell[around & ~steel] = (*ink, 255)
    cell[steel] = (128, 138, 152, 255)
    cell[steel & ~above] = (222, 230, 232, 255)
    cell[steel & (tip > 0.86)] = (246, 250, 248, 255)
