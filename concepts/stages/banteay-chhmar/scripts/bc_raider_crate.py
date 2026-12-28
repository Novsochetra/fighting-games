"""The Crate Bearer's crate, his loading hook and his sack of stone, drawn a pixel at a time on the
frame. `harm` 0 is a sound crate, 1 one that is cracked, 2 one split and short of a plank."""
import numpy as np

from bc_raider_cut import OUTLINE
from bc_raider_draw import outlined, pixel_grid

WIDE, HIGH = 19, 37
# every colour is one of his own sixteen (bc_raider_inks.py)
FRAME = [(204, 140, 76), (156, 98, 52)]
PLANK = [(132, 80, 40), (132, 80, 40)]
SEAM = (86, 50, 30)
STRAW = [(240, 210, 120), (204, 140, 76)]
ROPE = [(240, 210, 120), (156, 98, 52)]
IRON = [(206, 208, 214), (130, 132, 146)]
WOOD = [(156, 98, 52), (86, 50, 30)]
SACKING = [(240, 210, 120), (204, 140, 76), (156, 98, 52)]
# straw bunched out of two corners: (across, down, step across, step down) from the crate's middle
TUFTS = [(8, -18, 1, -1), (7, -18, 0, -1), (9, -17, 1, 0), (9, -16, 1, -1), (9, 12, 1, 0),
         (9, 14, 1, 1), (8, 18, 0, 1), (7, 18, 1, 1)]
# cracks as runs of points, the first blow's and the second's
CRACKS = [[(-2, -18), (1, -12), (-1, -7), (3, -2), (2, 3)], [(9, 4), (5, 7), (6, 11), (1, 14), (2, 18)]]


def local(size, centre, tilt):
    """Every pixel as (across, down) the crate, which leans `tilt` degrees clockwise."""
    columns, rows = pixel_grid(size)
    radians = np.radians(tilt)
    dx, dy = columns - centre[0], rows - centre[1]

    return dx * np.cos(radians) + dy * np.sin(radians), -dx * np.sin(radians) + dy * np.cos(radians)


def near_line(part_x, part_y, start, end, wide):
    """The pixels within `wide` of the segment from `start` to `end`."""
    ax, ay = start
    bx, by = end
    length = max((bx - ax)**2 + (by - ay)**2, 1e-6)
    share = np.clip(((part_x - ax) * (bx - ax) + (part_y - ay) * (by - ay)) / length, 0, 1)

    return np.hypot(part_x - ax - share * (bx - ax), part_y - ay - share * (by - ay)) <= wide


def boards(part_x, part_y, colours):
    inside = (np.abs(part_x) <= WIDE / 2) & (np.abs(part_y) <= HIGH / 2)
    plank = np.floor((part_x + WIDE / 2) / 4).astype(int)
    colours[inside] = PLANK[0]
    colours[inside & (plank % 2 == 1)] = PLANK[1]
    colours[inside & (np.floor(part_x + WIDE / 2).astype(int) % 4 == 0)] = SEAM
    brace = near_line(part_x, part_y, (-7, 15), (7, -15), 1.3) & inside
    colours[near_line(part_x, part_y, (-6, 16), (8, -14), 0.8) & inside] = SEAM
    colours[brace] = FRAME[1]
    rim = inside & ((np.abs(part_x) > WIDE / 2 - 3) | (np.abs(part_y) > HIGH / 2 - 3))
    colours[rim] = FRAME[1]
    colours[rim & ((part_x < -WIDE / 2 + 2) | (part_y < -HIGH / 2 + 2))] = FRAME[0]
    inner = inside & ~rim & ((np.abs(part_x) > WIDE / 2 - 4) | (np.abs(part_y) > HIGH / 2 - 4))
    colours[inner] = SEAM
    for across in (-1, 1):
        for down in (-1, 1):
            nail = near_line(part_x, part_y, (across * 7.5, down * 16.5), (across * 7.5, down * 16.5), 0.8)
            colours[nail] = IRON[0]

    return inside


def harmed(part_x, part_y, colours, solid, harm):
    for crack in CRACKS[:harm]:
        for start, end in zip(crack, crack[1:]):
            colours[near_line(part_x, part_y, start, end, 0.75) & solid] = OUTLINE
            colours[near_line(part_x, part_y, (start[0] + 1, start[1]), (end[0] + 1, end[1]), 0.5) & solid] = FRAME[0]
    if harm > 1:
        # a corner broken off, ragged, and the straw coming out of it
        gone = solid & (part_x - part_y * 0.7 > 12 + (np.floor(part_y).astype(int) % 3))
        solid &= ~gone
        for point in [(5, -12), (6, -9), (4, -14), (7, -8)]:
            straw = near_line(part_x, part_y, point, (point[0] + 3, point[1] - 3), 0.7)
            colours[straw] = STRAW[0]
            solid |= straw

    return solid


def crate(size, centre, tilt=0, harm=0):
    part_x, part_y = local(size, centre, tilt)
    colours = np.zeros((*part_x.shape, 3), np.uint8)
    solid = boards(part_x, part_y, colours)
    for place, (across, down, step_x, step_y) in enumerate(TUFTS):
        straw = near_line(part_x, part_y, (across, down), (across + step_x * 2, down + step_y * 2), 0.8) & ~solid
        colours[straw] = STRAW[place % 2]
        solid |= straw
    solid = harmed(part_x, part_y, colours, solid, harm)

    return outlined(solid, colours)


def handle(size, centre, tilt=0):
    """The rope grip on the crate, which his fist closes round: drawn over the crate."""
    part_x, part_y = local(size, centre, tilt)
    colours = np.zeros((*part_x.shape, 3), np.uint8)
    points = [(-1, -10), (2, -8), (2.5, -3), (2.5, 3), (2, 7), (-1, 9)]
    solid = np.zeros(part_x.shape, bool)
    for place, (start, end) in enumerate(zip(points, points[1:])):
        rope = near_line(part_x, part_y, start, end, 0.9)
        colours[rope] = ROPE[place % 2]
        solid |= rope
    for eye in (points[0], points[-1]):
        iron = near_line(part_x, part_y, eye, eye, 1.2)
        colours[iron] = IRON[1]
        solid |= iron

    return outlined(solid, colours)


def hook(size, grip, angle):
    """A loading hook: an iron shaft in a wooden grip, its beak turned down at the far end."""
    part_x, part_y = local(size, grip, angle)
    colours = np.zeros((*part_x.shape, 3), np.uint8)
    wood = near_line(part_x, part_y, (-7, 0), (6, 0), 1.1)
    colours[wood] = WOOD[1]
    colours[wood & (part_y < 0)] = WOOD[0]
    iron = near_line(part_x, part_y, (6, 0), (13, 0), 1.1)
    for start, end in [((13, 0), (16, 1)), ((16, 1), (16.5, 4)), ((16.5, 4), (15, 6)), ((15, 6), (12, 6))]:
        iron |= near_line(part_x, part_y, start, end, 1.0)
    colours[iron] = IRON[1]
    colours[iron & ((part_y < 0) | (part_x > 16.4))] = IRON[0]

    return outlined(wood | iron, colours)


def sack(size, centre, turn=0):
    """A small sack of stone, tied at the neck."""
    part_x, part_y = local(size, centre, turn)
    colours = np.zeros((*part_x.shape, 3), np.uint8)
    body = (part_x**2 / 28 + (part_y - 1)**2 / 19) <= 1
    neck = (np.abs(part_x) <= 1.0) & (part_y >= -4.5) & (part_y < -2)
    # the two ears of the cloth over the knot, which is what makes it a sack and not a jar
    ears = near_line(part_x, part_y, (-3.5, -7), (0, -4), 0.8) | near_line(part_x, part_y, (3, -6.5), (0, -4), 0.8)
    colours[body | neck | ears] = SACKING[1]
    colours[body & (part_x + part_y < -2)] = SACKING[0]
    colours[body & (part_x + part_y > 3)] = SACKING[2]
    colours[near_line(part_x, part_y, (-2, -3), (2, -3), 0.6)] = SEAM
    colours[near_line(part_x, part_y, (-1, 2), (1, 3), 0.6)] = SACKING[2]

    return outlined(body | neck | ears, colours)
