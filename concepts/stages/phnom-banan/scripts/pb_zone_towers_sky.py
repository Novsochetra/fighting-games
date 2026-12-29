"""The evening behind the five towers: the painted sky and plain of `chatgpt/towers-evening` with the
towers taken out, the river's last shine laid through the plain, first stars, and the long banks of
`chatgpt/clouds-evening` lit from where the sun went down.
"""
import numpy as np
from PIL import Image

from pb_layers_cave_kit import calmed, placed, read, recoloured

WIDE = 416
TALL = 216
# rows of the painting over the screen's top, so that its horizon comes to HORIZON
LIFTED = 22
HORIZON = 109
READ = 418
# where a tower, a tree or a fallen stone stood on it: from, to and the row it begins at
STOOD = [
    (170, 248, 66), (108, 158, 98), (28, 76, 104), (262, 318, 100), (340, 394, 106),
    (72, 112, 151), (308, 348, 151), (146, 174, 166), (242, 264, 174), (0, 32, 172), (384, 418, 168),
]
# rows of the painting with its own small clouds, and those of the plain with its own bits of river
CLOUDED = (60, 119)
WATERED = (132, 172)


def level(row, gone):
    """The row's own commonest cool colour, for what is taken out of it."""
    colours = row[~gone]
    cool = colours[colours[:, 2] > colours[:, 0] + 8]
    kinds, counts = np.unique(cool if len(cool) else colours, axis=0, return_counts=True)

    return kinds[counts.argmax()]


def cleared(values):
    """The painting's clouds and river go out by their warm colours; the band of light stays."""
    for first, last in (CLOUDED, WATERED):
        for row in range(first, last):
            line = values[row]
            red, green, blue = line[:, 0].astype(int), line[:, 1].astype(int), line[:, 2].astype(int)
            warm = red > blue - 18
            if warm.mean() < 0.75:
                line[warm, :3] = level(line[:, :3], warm)

    return values


def filled(values, stood):
    """Each row goes on through the gap as it runs beside it: the sky and the plain are long level
    strokes, so the join is one of their own ends."""
    for row in range(values.shape[0]):
        gone = np.zeros(values.shape[1], bool)
        for left, right, first in stood:
            gone[left:right] |= row >= first

        whole = np.nonzero(~gone)[0]
        if not gone.any() or not len(whole):
            continue

        step = 1 + row // 3 % 5
        for i, x in enumerate(np.nonzero(gone)[0]):
            values[row, x] = values[row, whole[(np.searchsorted(whole, x) + i // step) % len(whole)]]

    return values


def painted():
    values = np.asarray(read('towers-evening', READ, colours=96)).copy()
    # the painting's own three stars go: these skies have their own
    values[:66, 95:160] = values[:66, 200:265]
    values = cleared(filled(values, STOOD))[LIFTED:LIFTED + 146, :WIDE]
    foot = np.repeat(values[-1:], TALL - values.shape[0], axis=0)

    return calmed(Image.fromarray(np.concatenate([values, foot]), 'RGBA'), 3)


# far to near: column, row and how many rows thick the river lies there
# its bends lie in the gaps between the towers
RIVER = [(330, 111, 1), (262, 112, 1), (234, 114, 1), (257, 117, 2), (196, 119, 2), (170, 122, 2), (191, 126, 3), (124, 128, 3), (91, 131, 3), (114, 136, 4), (52, 139, 4), (-8, 142, 4)]
SHINE = [(0xff, 0xd8, 0x90), (0xf0, 0xa8, 0x54), (0xa8, 0x7c, 0x5c)]


def river(values):
    for (x, row, thick), (to_x, to_row, to_thick) in zip(RIVER, RIVER[1:]):
        steps = max(abs(to_x - x), 1)
        for step in range(steps):
            share = step / steps
            at, line = round(x + (to_x - x) * share), round(row + (to_row - row) * share)
            if not 0 <= at < WIDE:
                continue

            for i in range(round(thick + (to_thick - thick) * share)):
                broken = (at // 2 * 7 + line * 13 + i * 5) % 19 < 3
                values[line + i, at, :3] = SHINE[2] if broken else SHINE[0 if i == 0 else 1]

    return values


STARS = [(12, 6), (57, 31), (74, 40), (92, 33), (112, 44), (166, 32), (222, 9), (236, 31), (251, 17), (268, 42), (279, 6), (296, 33), (301, 13), (318, 36), (230, 50), (204, 38), (349, 50), (128, 30)]
BRIGHT = {(251, 17), (92, 33), (318, 36), (204, 38)}


def starred(values):
    for x, y in STARS:
        values[y, x, :3] = (0xf6, 0xee, 0xcc) if (x, y) in BRIGHT else (0x9c, 0xbc, 0xb8)
    for x, y in BRIGHT:
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            values[y + dy, x + dx, :3] = (0x4c, 0x82, 0x92)

    return values


# long thin strokes of cloud over the band: column, row, how wide
STROKES = [(4, 88, 46), (62, 91, 30), (232, 86, 34), (300, 90, 52), (186, 93, 26), (352, 84, 40), (96, 95, 60), (262, 95, 70)]


def stroked(values):
    for x, y, wide in STROKES:
        for i, (inset, colour) in enumerate([(5, (0xf6, 0xb8, 0x68)), (0, (0xd8, 0x94, 0x5c))]):
            left, right = max(0, x + inset), min(WIDE, x + wide - inset * 2)
            values[y + i, left:right, :3] = colour

    return values


def lit_from_below(colours):
    """The banks' blue goes to slate-teal, their gold to the band's own amber."""
    red, green, blue = colours.T
    light = colours @ np.array([0.3, 0.59, 0.11])
    out = colours.copy()
    cold = blue > red - 12
    out[cold] = np.stack([light[cold] * 0.5 + 6, light[cold] * 0.84 + 18, light[cold] * 0.94 + 32], axis=1)
    warm = ~cold
    # its warm side runs from the band's amber to a dull gold, never by way of rose
    steps = np.array([90, 120, 150, 178, 205, 235])
    gold = np.array([(0x6e, 0x66, 0x5e), (0xa2, 0x7c, 0x56), (0xd6, 0x92, 0x4a), (0xf2, 0xac, 0x4e), (0xfa, 0xc4, 0x66), (0xfe, 0xdc, 0x8e)], float)
    out[warm] = np.stack([np.interp(light[warm], steps, gold[:, i]) for i in range(3)], axis=1)

    return out


def bank(which):
    left, top, right, foot = {'long': (4, 8, 540, 70), 'middle': (48, 84, 382, 125), 'low': (28, 144, 272, 168)}[which]
    picture = read('clouds-evening', 543, keyed=True, colours=32).crop((left, top, right, foot))

    return calmed(recoloured(picture.crop(picture.getbbox()), lit_from_below))


def sky():
    return Image.fromarray(starred(stroked(np.asarray(painted()).copy())), 'RGBA')


def plain():
    values = river(np.asarray(painted()).copy())
    red, blue = values[..., 0].astype(int), values[..., 2].astype(int)
    # over the hills' own line only the sky is seen
    for x in range(WIDE):
        rows = np.nonzero(red[:HORIZON + 6, x] > blue[:HORIZON + 6, x] + 20)[0]
        values[:(rows.max() + 1 if len(rows) else HORIZON), x] = 0

    return Image.fromarray(values, 'RGBA')


def clouds():
    return placed(WIDE + 64, [(bank('middle'), -34, 48), (bank('low'), 214, 63)])
