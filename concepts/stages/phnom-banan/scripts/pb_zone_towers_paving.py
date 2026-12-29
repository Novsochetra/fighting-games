"""The face of the last screen's paving, one picture for the whole of it: a landing over the hoist's
well, a sunken court under the great tower, the gate's own floor; worn sandstone along the top, old
laterite under it with a fig's root and ferns, all of it sinking to a dark teal foot. Off
`chatgpt/laterite-gate`, block by block, so no two stretches are the same.
"""
import numpy as np
from PIL import Image

from pb_art import cleared
from pb_fit import fitted, folded
from pb_layers_cave_kit import read, recoloured
from pb_one_sheet import pixelized
from pb_painted_parts import GROUND, quieter
from pb_zone_towers_green import hung, rooted

# the picture's first column stands this far left of the zone's wall, its first row on the landing
OUT = 36
WIDE = 384 + OUT + 36
TALL = 160
MORTAR = (0x10, 0x1c, 0x26, 255)
LANDING, TREAD, COURT = 0, 8, 16
TOPS = [(-36, 120, LANDING), (120, 136, TREAD), (136, 248, COURT), (248, 264, TREAD), (264, 420, LANDING)]
COPING = 12

# whole blocks of the painting, by their tall: left, top, right, foot
LOW = [(151, 101, 169, 112), (261, 102, 280, 113), (272, 114, 291, 125), (104, 199, 121, 208), (160, 92, 177, 101), (123, 199, 140, 208), (253, 92, 269, 101), (29, 122, 42, 132), (29, 107, 42, 118)]
HIGH = [(91, 149, 110, 166), (353, 107, 368, 123), (346, 149, 360, 166), (372, 110, 387, 128), (326, 145, 342, 166), (73, 151, 88, 166), (353, 126, 368, 144), (113, 150, 135, 171), (326, 122, 340, 142), (295, 150, 316, 171), (372, 133, 387, 145), (295, 122, 316, 147)]
# tall, which blocks, which first, and how much light still reaches the course
COURSES = [(13, LOW, 0, 1.0), (12, LOW, 4, 1.0), (19, HIGH, 3, 0.94), (12, LOW, 6, 0.8), (18, HIGH, 7, 0.62), (11, LOW, 2, 0.52), (19, HIGH, 1, 0.52), (12, LOW, 7, 0.62), (18, HIGH, 5, 0.74), (12, LOW, 1, 0.86), (18, HIGH, 9, 0.94)]


def painting():
    return read('laterite-gate', 418, keyed=True, colours=48)


def long_block(one, two):
    """Two blocks grown into one: the first's lit left end, the second's shaded right."""
    tall = min(one.height, two.height)
    out = Image.new('RGBA', (one.width + two.width - 6, tall))
    out.paste(one.crop((0, 0, one.width - 3, tall)), (0, 0))
    out.paste(two.crop((3, 0, two.width, tall)), (one.width - 3, 0))

    return out


def aged(block, light, i):
    """The evening's colour on a block: brick red cools to umber, and what little light is left falls
    on it from the left; every block has kept its own share of the red."""
    red = [1.0, 0.9, 1.06, 0.84, 0.96, 1.1, 0.88][i % 7]

    def shade(colours):
        warm = colours * np.array([0.56 * red, 0.62, 0.74]) + (4, 8, 14)
        teal = np.array([0x12, 0x26, 0x32], float)
        lit = colours @ np.array([0.3, 0.59, 0.11])
        warm[lit > 124] = colours[lit > 124] * (0.8, 0.72, 0.62)

        return warm * light + teal * (1 - light)

    return recoloured(block, shade)


def course(source, blocks, tall, start, light):
    out = Image.new('RGBA', (WIDE, tall), MORTAR)
    x, i = -(start * 5 % 17), start
    while x < WIDE:
        block = source.crop(blocks[i % len(blocks)])
        if i % 3 == 1:
            block = long_block(block, source.crop(blocks[(i + 4) % len(blocks)]))

        block = fitted(block, block.width + (i * 7 % 5) - 2, tall - 1)
        out.paste(aged(block, light, i * 3 + start), (x, 0))
        x += block.width + 1
        i += 1

    return out


def laterite(source):
    out = Image.new('RGBA', (WIDE, TALL), MORTAR)
    y = 0
    for tall, blocks, start, light in COURSES:
        out.paste(course(source, blocks, tall, start, light), (0, y))
        y += tall

    return out


def sandstone(colours):
    light = colours @ np.array([0.3, 0.59, 0.11])
    out = colours * (0.7, 0.78, 0.76) + (0, 6, 8)
    out[light > 205] = (0xf2, 0xc8, 0x82)

    return out


# the Naga Stair's worn round slabs, each whole: its columns in the painting `chatgpt/ground/stair-block`, and
# which of them lie side by side on each stretch, so no stretch ends in a cut stone
SLAB_ROWS = (110, 170)
SLABS = [(72, 212), (218, 325), (329, 494), (497, 596), (598, 719), (723, 864)]
LAID = [(0, 1, 2, 4, 3), (1,), (5, 3, 0, 4), (1,), (2, 1, 5, 0, 3, 4)]
# the rows of a seam that stay open, where the slabs' round corners meet
OPEN = 3


def shares(order, wide):
    """how wide each slab lies, together as wide as the stretch"""
    widths = np.array([SLABS[i][1] - SLABS[i][0] for i in order], float)
    ends = np.round(np.cumsum(widths) * wide / widths.sum()).astype(int)

    return np.diff([0, *ends])


def slabs():
    painted = quieter(cleared(Image.open(GROUND / 'stair-block.png')), 0.34, 0.86)
    parts = []
    for order, (left, right, _) in zip(LAID, TOPS):
        for i, wide in zip(order, shares(order, right - left)):
            parts.append((painted.crop((SLABS[i][0], SLAB_ROWS[0], SLABS[i][1], SLAB_ROWS[1])), (int(wide), COPING)))

    return iter(pixelized('towers-slabs', parts, 16))


def coping(laid, count):
    values = np.concatenate([np.asarray(next(laid)) for _ in range(count)], axis=1).copy()
    shut = values[..., 3] == 0
    shut[:OPEN] = False
    values[-1], values[shut] = MORTAR, MORTAR

    return Image.fromarray(values, 'RGBA')


# the well's mouth under the landing, a corbelled vault: rows from, to, and the open columns
VAULT = [(13, 25, 34, 76), (25, 44, 24, 86), (44, 56, 15, 95), (56, 64, 10, 100)]


def hollowed(picture):
    values = np.asarray(picture).copy()
    # each course stands out over the one under it, with its own dark underside
    values[VAULT[0][0] - 1, VAULT[0][2] + OUT:VAULT[0][3] + OUT] = MORTAR
    for top, foot, left, right in VAULT:
        last = foot if foot < 64 else TALL
        values[top:last, left + OUT:right + OUT] = 0
        values[top:last, right + OUT - 1] = MORTAR
        values[top:last, right + OUT] = (0x9c, 0x5e, 0x3c, 255)
        values[top:last, left + OUT - 2:left + OUT] = (0x16, 0x20, 0x28, 255)

    return Image.fromarray(values, 'RGBA')


# carved stones of the painting let into the wall: columns, rows, and where: x, row
CARVED = [((180, 75, 243, 92), 111, 28), ((287, 75, 325, 92), 264, 12), ((104, 92, 144, 119), 84, 12)]


# the bowls: their column, the row of their foot, and how far their light lies on the stones
BOWLS = [(102, LANDING, 24), (186, COURT, 20), (364, LANDING, 24)]


def warmed(picture):
    """A pool of the fire's light on the edge under each bowl, in three steps, and a little on the wall."""
    values = np.asarray(picture).copy().astype(float)
    ys, xs = np.mgrid[0:values.shape[0], 0:values.shape[1]]
    for x, row, wide in BOWLS:
        away = np.hypot((xs - x - OUT) / wide, (ys - row) / (wide * 0.7))
        pool = np.select([away < 0.4, away < 0.72, away < 1], [0.28, 0.18, 0.08], 0) * (ys >= row)
        values[..., :3] += pool[..., None] * values[..., :3] * (1.3, 0.6, 0) + pool[..., None] * (30, 8, -14)

    return Image.fromarray(values.clip(0, 255).astype(np.uint8), 'RGBA')


def paving():
    source = painting()
    out = laterite(source)
    for (left, top, right, foot), x, row in CARVED:
        out.paste(MORTAR, (x + OUT - 1, row - 1, x + OUT + right - left + 1, row + foot - top + 1))
        stone = recoloured(source.crop((left, top, right, foot)), sandstone)
        out.alpha_composite(stone, (x + OUT, row))

    out = hollowed(out)
    out = rooted(out, source, OUT)
    laid = slabs()
    for (left, right, row), order in zip(TOPS, LAID):
        out.paste((0, 0, 0, 0), (left + OUT, 0, right + OUT, row))
        out.paste(coping(laid, len(order)), (left + OUT, row))

    # the wall, its root and its leaves each keep colours of their own
    return hung(folded(warmed(out), 24), source, OUT)
