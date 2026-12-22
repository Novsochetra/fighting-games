"""Where a wall of the Old Moat has broken off: each course ends on a whole stone of its own, further out or further back
than the one under it, its end face in the shade, with a stone or two of it in the water below. And an old fish weir, its
burnt stakes standing in the open water between. Called by sp_zone_raft.py.
"""
import numpy as np

from sp_layers_west_kit import image, rgba
from sp_zone_raft_plants import SEDGE, blade
from sp_zone_raft_rubble import COURSE, ends, stone

SHADE = np.array((30.0, 52.0, 62.0))
STAKE = [(28, 38, 44), (58, 52, 48), (96, 80, 62), (150, 124, 88)]
GLINT, DEEP = (214, 232, 220), (62, 96, 102)


def outermost(solid, row, x, side, reach=16):
    # the last stone of this course as the wall broke
    columns = np.arange(x - reach, x + reach)
    there = columns[solid[row, x - reach:x + reach]]

    return int(there.max() if side > 0 else there.min()) if len(there) else x


def shaded(block, side, deep=4):
    # its end turned from the sun, when it is the right one
    values = rgba(block)
    if side > 0:
        for row in range(values.shape[0]):
            columns = np.nonzero(values[row, :, 3])[0][-deep:]
            values[row, columns, :3] += (SHADE - values[row, columns, :3]) * np.linspace(0.3, 0.75, len(columns))[:, None]

    return image(values)


def ended(picture, whole, broken, voids, foot, seed=6):
    """`whole`: the walls before they broke, `broken`: after. Gives the picture and what of it is stone now"""
    rng = np.random.default_rng(seed)
    for side in (-1, 1):
        for x, top, last in ends(whole & ~voids, side):
            if voids[top:last + 1, x + side].any():
                continue

            for number, row in enumerate(range(last + 1, top + COURSE - 2, -COURSE)):
                out = outermost(broken & ~voids, row - COURSE // 2, x, side) + side * int(rng.integers(0, 4))
                # its foot runs on under the water it stands in, further out than what it carries
                out += side * int(rng.integers(3, 7)) if not number and last >= foot - 1 else 0
                block = stone(int(rng.integers(11, 17)), COURSE + int(rng.integers(0, 2)), int(rng.integers(-4, 5)), seed=int(rng.integers(1, 90)))
                block = shaded(block.crop(block.getbbox()), side)
                left = out - block.width + 1 if side > 0 else out
                seen = min(block.height, foot + 1 - (row - block.height))
                block = block.crop((0, 0, block.width, seen))
                picture.alpha_composite(block, (left, row - block.height if seen == block.height else foot + 1 - seen))

    return picture, (np.asarray(picture)[..., 3] > 0) & ~voids


def tufted(picture, places, lead):
    # dry grass over a wall's lowest corner
    out = np.asarray(picture).copy()
    rng = np.random.default_rng(12)
    for x, foot in places:
        for _ in range(9):
            lean = rng.uniform(-5, 5)
            blade(out, x + lead + round(lean * 0.6), foot, int(rng.integers(5, 11)), lean, SEDGE)

    return image(out.astype(float))


# the weir: (columns along it, rows its foot stands nearer the eye, how tall, how far its head leans over)
STAKES = [(0, -1, 15, -2), (6, 1, 23, 1), (11, 0, 11, 2), (18, 3, 26, -1), (25, 1, 17, 3), (31, 4, 21, 1), (40, 2, 9, -2), (47, 5, 19, 4)]


def weir(picture, left, water):
    """no two of its stakes as tall or as straight, each one's foot in the water by itself: two pale dashes where the water
    parts round it and a short dark piece of it given back below"""
    out = np.asarray(picture).copy()
    for number, (along, nearer, tall, lean) in enumerate(STAKES):
        foot, x = water + nearer, left + along
        for i in range(tall):
            column = round(x + lean * i / tall)
            wide = 2 if i > tall - 3 or number % 3 == 0 else 3
            # charred at the head, wet at the foot
            dark = i > tall * 0.72 or i < 3
            for dx in range(wide):
                out[foot - i, column + dx] = (*STAKE[max(0, (3, 2, 1)[dx] - dark - ((i * 3 + number) % 11 == 0))], 255)

        out[foot + 1, x - 3:x + 1] = (*GLINT, 255)
        out[foot + 1 + number % 2, x + 3:x + 6] = (*GLINT, 255)
        for down in range(2, 3 + tall // 5):
            shift = (-1, 1, 0)[down % 3]
            if down % 3:
                out[foot + down, x + shift:x + shift + 3] = (*DEEP, 255)

    return image(out.astype(float))
