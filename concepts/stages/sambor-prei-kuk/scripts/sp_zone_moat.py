"""The flying palace wall on the gate platform, drawn at the game's own size in the zone's bricks:

    dress/mo-palace-gate.png   four bays between pilasters under the laterite wall's low coping, as wide as
                               the platform (160). Nobody stands on it: it ends two rows under the raiders'
                               own stage (sp_zone_moat_stage.py). Two bays keep their flying palace, one was walled
                               up long ago, and through the hole in the last the wood behind is seen.
                               The sun comes over its left shoulder: every pilaster is lit on its left
                               and throws a cool shade into the bay on its right

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_zone_moat.py
"""
from pathlib import Path

import numpy as np
from PIL import Image

from sp_zone_moat_lib import GAME, RED, brickwork, lit_field, own_palette, rgb, save, weathered

DRESS = GAME / 'dress'
# the painted wall its coping is cut from is no piece of the game's own
SPARE = Path(__file__).resolve().parents[1] / 'spare/dress'
WIDE, TALL, COPING = 160, 55, 18
BAY_TOP, BAY_FOOT = 22, 48
PILASTERS = [0, 38, 77, 115, 153]
POST = 7
# the carving's own tones, from its cast shade to where the sun strikes it
CUT = ['#23343b', '#3a2a30', '#5c343a', '#743830', '#944937', '#b05f42', '#c87c54', '#dea077', '#efc8a0']
COOL = np.array((0.5, 0.66, 0.8))
CAST = np.array((0.62, 0.76, 0.92))
# the carving's pale tones as they are under that shade, which the bricks' own colours have none of
CUT_SHADED = ['#94958f', '#8a7a6d', '#7c6156', '#6b4c44', '#57413f']
STRAW = ['#9c9652', '#bcaa60', '#dfd39d']


def box(values, area, tone):
    left, top, right, bottom = area
    values[top:bottom, left:right] = (*rgb(CUT[tone]), 255)


def lit_box(values, area, tone):
    """a block of the carving: pale along its top, its right end and its foot in shade"""
    left, top, right, bottom = area
    box(values, area, tone)
    box(values, (left, top, right, top + 1), tone + 2)
    if bottom - top > 2:
        box(values, (left, bottom - 1, right, bottom), tone - 2)

    if right - left > 3:
        box(values, (right - 1, top + 1, right, bottom), tone - 2)


def roof(values, middle, row, half):
    """a tier's eaves: a pale edge turned up at its two ends, a gable over the door"""
    lit_box(values, (middle - half, row, middle + half + 1, row + 3), 5)
    values[row + 1, middle - half + 1:middle + half:2] = (*rgb(CUT[4]), 255)
    values[row + 2, middle - half + 1:middle + half] = (*rgb(CUT[2]), 255)
    for side in (-half - 1, half + 1):
        values[row - 1:row + 1, middle + side] = (*rgb(CUT[7 if side < 0 else 5]), 255)

    for step in range(3):
        box(values, (middle - 2 + step, row - 1 - step, middle + 3 - step, row - step), 7 - step // 2)

    values[row - 1, middle] = (*rgb(CUT[3]), 255)


def storey(values, middle, rows, half):
    top, bottom = rows
    lit_box(values, (middle - half, top, middle + half + 1, bottom), 4)
    doors = (-half + 2, half - 3) if half < 6 else (-half + 2, -1, half - 4)
    for door in doors:
        box(values, (middle + door, top + 1, middle + door + 3 - (half < 6), bottom), 0)
        values[top + 1:bottom, middle + door - 1] = (*rgb(CUT[7]), 255)


def flying_palace():
    """27 rows by 27: three storeys on a lotus, borne up"""
    values = np.zeros((27, 29, 4))
    middle = 14
    box(values, (middle, 0, middle + 1, 2), 7)
    roof(values, middle, 4, 4)

    storey(values, middle, (7, 10), 4)
    roof(values, middle, 11, 7)
    storey(values, middle, (14, 17), 6)
    roof(values, middle, 18, 10)
    storey(values, middle, (21, 24), 9)
    for i, left in enumerate(range(middle - 12, middle + 11, 4)):
        lit_box(values, (left, 24, left + 4, 27), 5)
        values[26, left] = values[24, left] = (*rgb(CUT[1]), 255)
        values[25, left + 1] = (*rgb(CUT[8 if i < 4 else 6]), 255)

    return values


def scroll(values, corner, turn):
    """leaves curling in a bay's upper corner"""
    x, y = corner
    for dx, dy, tone in ((0, 0, 6), (1, 0, 5), (2, 1, 6), (3, 1, 5), (4, 2, 4), (0, 1, 5), (1, 2, 6), (0, 3, 5), (1, 4, 4), (2, 3, 3), (3, 2, 2), (1, 1, 2)):
        values[y + dy, x + dx * turn, :3] = rgb(CUT[tone])


def onto_wall(values, carving, at):
    """set on the wall with the shade it throws down and to its right"""
    x, y = at
    solid = carving[..., 3] > 0
    height, width = solid.shape
    for dx, dy in ((1, 1), (2, 2), (3, 2)):
        part = values[y + dy:y + dy + height, x + dx:x + dx + width, :3]
        hit = solid[:part.shape[0], :part.shape[1]]
        part[hit] = np.minimum(part[hit], np.array(rgb('#3a2a30'), np.float64))

    target = values[y:y + height, x:x + width]
    target[solid] = carving[solid]


def recessed(values, left, right):
    """a bay stands back from its frame: cool under the cornice and beside the pilaster on its left"""
    values[BAY_TOP:BAY_TOP + 4, left:right, :3] *= COOL
    values[BAY_TOP + 4, left:right:2, :3] *= COOL
    values[BAY_TOP + 4:BAY_FOOT, left:left + 3, :3] *= COOL
    values[BAY_TOP + 5:BAY_FOOT:2, left + 3, :3] *= COOL
    values[BAY_TOP + 4:BAY_FOOT, right - 1, :3] *= (1.25, 1.14, 1.0)


# the raiders' stack of blocks stands against the wall as far as this column, and its top is at this row
STACK_END, STACK_TOP = 24, 19


def cast_shade(values, bays):
    """what stands out from the wall throws its shade down and to the right on it: the coping over the top third of every
    bay, each pilaster aslant from it, the raiders' stack across the first. Only its edge is stepped, brick by brick"""
    for left, right in bays:
        for x in range(left, right):
            past = (x - left) // 2 * 2
            edge = BAY_TOP + 7 + max(0, round((12 - past) * 1.5)) + (x // 5) % 2
            values[BAY_TOP:min(edge, BAY_FOOT), x, :3] *= CAST

    for y in range(STACK_TOP + 7, BAY_FOOT + 5):
        values[y, STACK_END:STACK_END + 7 + (y // 3) % 2, :3] *= CAST


def walled_up(values, left, right):
    """the panel filled with whatever brick there was: longer, shorter, chipped, some sunk or gone"""
    rng = np.random.default_rng(37)
    row = BAY_TOP + 4
    while row < BAY_FOOT:
        tall = int(rng.integers(3, 6))
        x = left + int(rng.integers(-6, 1))
        while x < right:
            long = int(rng.integers(5, 13))
            span = slice(max(left, x), min(right, x + long))
            tone = int(rng.integers(5, 9))
            values[row:row + tall, span, :3] = rgb(RED[tone])
            values[row, span, :3] = rgb(RED[min(11, tone + 2)])
            values[row + tall - 1, span, :3] = rgb(RED[tone - 3])
            if rng.random() < 0.1:
                values[row:row + tall, span, :3] = rgb('#3a2a30')
                values[row + tall - 1, span, :3] = rgb(RED[6])

            values[row:row + tall, min(right, x + long) - 1, :3] = rgb('#3a2427')
            x += long

        row += tall


# the hole's left and right side at each course down from its top, uneven as bricks fall out
HOLE_TOP = 33
HOLE = [(12, 21), (8, 24), (9, 27), (5, 26), (7, 28), (4, 27)]


def holed(values, left):
    """the carving's lower half fallen through the wall long since: bare day between broken courses,
    their cut ends lit where they look at the sun, dry grass seeded along its sill"""
    for i, (start, end) in enumerate(HOLE):
        top = HOLE_TOP + i * 3
        bottom = min(BAY_FOOT, top + 3)
        a, b = left + start, left + end
        values[top:bottom, a - 2:a, :3] = rgb('#3a2427')
        values[top:bottom, b:b + 3, :3] = rgb(CUT[6])
        values[top, b:b + 3, :3] = rgb(CUT[8])
        values[bottom - 1, b:b + 3, :3] = rgb(CUT[4])
        values[top:bottom, a:b] = 0
        values[top:bottom, a:a + 2] = (*rgb(CUT[1]), 255)

    for x in range(left + HOLE[0][0], left + HOLE[0][1]):
        values[HOLE_TOP, x] = (*rgb(CUT[0]), 255)
        values[HOLE_TOP - 1, x, :3] = rgb(CUT[3])

    rng = np.random.default_rng(41)
    for x in range(left + HOLE[-1][0] + 2, left + HOLE[-1][1]):
        blade = int(rng.integers(0, 5))
        tone = STRAW[int(rng.integers(0, 3))]
        values[BAY_FOOT - blade:BAY_FOOT, x] = (*rgb(tone), 255)


def pilaster(values, left):
    right = min(WIDE, left + POST)
    middle = values[BAY_TOP - 1:BAY_FOOT + 1]
    middle[:, left:left + 2, :3] = rgb(CUT[7])
    middle[:, left + 2:right - 2, :3] = rgb(CUT[5])
    middle[:, right - 2:right, :3] = rgb(CUT[3])
    middle[4::5, left:right, :3] = rgb(CUT[2])
    for row in (BAY_TOP - 1, BAY_FOOT - 3):
        lit_box(values, (max(0, left - 1), row, min(WIDE, right + 1), row + 3), 5)


def moulding(values, row, tone, tall):
    lit_box(values, (0, row, WIDE, row + tall), tone)
    for x in range(9, WIDE, 14):
        values[row:row + tall, x + (row * 5) % 7, :3] = rgb(CUT[2])


def dry(coping):
    """the painter's rosy blades to the straw the rest of the zone's grass is"""
    red, green, blue = (coping[..., i] for i in range(3))
    rosy = (coping[..., 3] > 0) & ((red - green > 60) | ((red - green > 40) & (blue > green - 30)))
    rosy[7:] = False
    light = coping[..., :3] @ (0.3, 0.59, 0.11)
    for floor, tone in ((0, STRAW[0]), (130, STRAW[1]), (165, STRAW[2])):
        coping[rosy & (light >= floor), :3] = rgb(tone)

    return coping


# how much of its right end has gone, five rows at a time from its coping down: the tower's side of it fell
# long before the tower does
GONE = [13, 11, 9, 6, 7, 4, 5, 2, 3, 0, 1]


def broken_end(values):
    for i, gone in enumerate(GONE):
        rows = slice(i * 5 + (4 if i else 0), i * 5 + 9)
        values[rows, WIDE - gone:] = 0
        raw = slice(max(0, WIDE - gone - 3), WIDE - gone)
        if i > 2:
            values[rows, raw, :3] = np.array(rgb(CUT[3 + i % 2]), np.float64)
            values[rows.start, raw, :3] = rgb(CUT[6])

        solid = values[rows, WIDE - gone - 1, 3] > 0
        values[rows, WIDE - gone - 1, :3][solid] = rgb(CUT[1])


def coping_of():
    coping = np.asarray(Image.open(SPARE / 'laterite-wall.png').convert('RGBA')).astype(np.float64)

    return dry(coping[:COPING, :WIDE].copy())


def coped(values):
    coping = coping_of()
    solid = coping[..., 3] > 0
    values[:COPING, :coping.shape[1]][solid] = coping[solid]


# the coping's rows that stay: the grass over it and the thick of its stone would reach the stage's boards
LOW_COPING = [6, 7, 14, 15]


def lowered(values):
    kept = [*LOW_COPING, *range(COPING - 2, TALL)]

    return values[kept]


def palace_gate():
    values = weathered(brickwork(lit_field(WIDE, TALL, sun=(1.05, 0.7), foot=0.7), seed=23, grey=0.05), seed=24, holes=0, cracks=1, creepers=0)
    values[:COPING - 2] = 0
    bays = [(left + POST, right) for left, right in zip(PILASTERS, PILASTERS[1:])]
    walled_up(values, *bays[0])
    for bay in bays:
        recessed(values, *bay)

    palace = flying_palace()
    for left, right in bays[1:]:
        middle = (left + right) // 2
        onto_wall(values, palace, (middle - 14, BAY_FOOT - 26))
        scroll(values, (left + 3, BAY_TOP + 3), 1)
        scroll(values, (right - 2, BAY_TOP + 3), -1)

    cast_shade(values, bays)
    holed(values, bays[2][0])
    moulding(values, COPING - 2, 5, 3)
    values[COPING + 1:BAY_TOP - 1, :, :3] *= COOL
    moulding(values, BAY_FOOT, 5, 3)
    moulding(values, BAY_FOOT + 3, 4, 4)
    for left in PILASTERS:
        pilaster(values, left)

    values[COPING:BAY_TOP + 3, :, :3] *= CAST

    coped(values)
    broken_end(values)
    # chips along its foot where the platform's grass has got in
    rng = np.random.default_rng(5)
    for x in rng.integers(0, WIDE - 8, 12):
        values[TALL - 2:TALL, x:x + 3, :3] = rgb(STRAW[int(rng.integers(0, 2))])

    return lowered(values)


if __name__ == '__main__':
    COPED = coping_of()
    TONES = np.unique(COPED[COPED[..., 3] > 0][:, :3].astype(int), axis=0)
    save(palace_gate(), 'mo-palace-gate', own_palette(CUT + CUT_SHADED + STRAW + ['#%02x%02x%02x' % tuple(tone) for tone in TONES]))
