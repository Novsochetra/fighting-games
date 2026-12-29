"""The hilltop at evening: the five towers whole, dark blue-teal with gold down their left edges, the
crowns of trees and old walls round their feet.
"""
import numpy as np
from PIL import Image

from pb_art import save
from pb_fit import folded, toward
from pb_layers_cave_kit import cut, joined, mirrored, placed, read, recoloured
from pb_layers_cave_towers_sky import WIDE, plain, sky

FOOT = 147
# each tower's own corners on the painting, its ground left out
OLD = {
    'first': [(12, 58), (54, 58), (66, 98), (67, 136), (12, 136)],
    'second': [(74, 30), (131, 30), (131, 52), (124, 62), (133, 86), (133, 108), (128, 112), (128, 122), (137, 136), (72, 136)],
    'middle': [(150, 8), (206, 8), (219, 80), (217, 110), (224, 136), (146, 136), (156, 128), (156, 96)],
    'fourth': [(236, 30), (290, 30), (292, 118), (299, 136), (230, 136), (238, 128)],
    'last': [(306, 58), (346, 58), (353, 98), (357, 136), (302, 136)],
}
HAZE = (0x34, 0x6c, 0x82)


def dusk(colours):
    """Lit stone keeps its gold, brown stone cools to umber, all the rest sinks to blue-teal."""
    red, green, blue = colours.T
    light = colours @ np.array([0.3, 0.59, 0.11])
    out = np.empty_like(colours)
    steps = np.array([0, 22, 48, 84, 124, 168, 255])
    cool = np.array([(0x12, 0x2a, 0x3c), (0x15, 0x31, 0x46), (0x1b, 0x3e, 0x56), (0x25, 0x50, 0x69), (0x33, 0x64, 0x7a), (0x4c, 0x7e, 0x8c), (0x7c, 0x9f, 0xa0)], float)
    for i in range(3):
        out[:, i] = np.interp(light, steps, cool[:, i])

    brown = (red > blue + 26) & (light < 165)
    out[brown] = out[brown] * 0.62 + colours[brown] * (0.40, 0.30, 0.26)
    leaf = (green > red) & (green > blue + 24)
    out[leaf] = out[leaf] * 0.7 + colours[leaf] * (0.24, 0.32, 0.2)
    gold = (red > 180) & (red > blue + 78)
    out[gold] = np.where(light[gold, None] > 170, (0xff, 0xd0, 0x80), (0xe6, 0xa4, 0x54))
    ember = (red > blue + 88) & (red > 130) & ~gold
    out[ember] = (0xa8, 0x7a, 0x4e)

    return out


def standing(name, painting='towers'):
    piece = cut(read(painting, 370, keyed=True), OLD[name])

    return recoloured(piece.crop(piece.getbbox()), dusk)


# painting, corners: a crown and its trunk, clear of the towers beside them
TREES = {
    'low': ('towers', [(127, 101), (152, 101), (157, 112), (155, 121), (146, 122), (145, 136), (138, 136), (138, 124), (127, 119)]),
    'wide': ('towers-b', [(133, 99), (152, 99), (163, 110), (161, 119), (150, 122), (145, 126), (147, 139), (139, 139), (140, 126), (126, 118), (126, 109)]),
    'bush': ('towers', [(219, 126), (225, 123), (235, 123), (241, 130), (239, 136), (222, 136)]),
    'round': ('towers-b', [(219, 134), (224, 126), (233, 124), (239, 129), (240, 139), (219, 139)]),
}


def grown(name, shade=1.0):
    painting, corners = TREES[name]
    piece = cut(read(painting, 370, keyed=True), corners)

    return recoloured(piece.crop(piece.getbbox()), lambda colours: dusk(colours) * shade)


def set_on(items):
    return placed(WIDE, [(piece, x - piece.width // 2, foot - piece.height) for piece, x, foot in items])


def crown_of_the_hill():
    # the painted grass and the worn laterite course under it, once along and once turned round
    strip = read('towers', 370, keyed=True).crop((0, 131, 370, 150))
    grass = recoloured(joined(strip.crop((222, 0, 370, 19)), strip.crop((0, 0, 300, 19)), 30), dusk)
    values = np.asarray(grass).copy()
    values[8:, :, :3] = np.where(values[8:, :, 3:] > 0, values[8:, :, :3] * 0.86, values[8:, :, :3])

    return Image.fromarray(values, 'RGBA')


def towers():
    back = set_on([
        (toward(standing('first'), HAZE, 0.22), 86, FOOT - 3),
        (toward(standing('last'), HAZE, 0.22), 296, FOOT - 3),
        (toward(grown('wide'), HAZE, 0.12), 104, FOOT - 1),
        (mirrored(toward(grown('low'), HAZE, 0.12)), 236, FOOT - 1),
        (toward(standing('second'), HAZE, 0.08), 138, FOOT - 1),
        (toward(standing('fourth'), HAZE, 0.08), 257, FOOT - 1),
        (standing('middle'), 199, FOOT + 3),
        (grown('low', 0.86), 160, FOOT + 2),
        (grown('round', 0.8), 40, FOOT + 2),
        (grown('bush', 0.8), 116, FOOT + 3),
        (mirrored(grown('wide', 0.84)), 290, FOOT + 1),
        (mirrored(grown('round', 0.8)), 234, FOOT + 5),
        (grown('wide', 0.8), 340, FOOT + 2),
    ])

    # the grass of the crown grows over every foot
    return placed(WIDE, [(back, 0, 0), (crown_of_the_hill(), 0, FOOT - 6)])


def build():
    save(folded(sky(), 32), 'towers-sky.png')
    save(folded(plain(), 16), 'towers-plain.png')
    save(folded(towers(), 32), 'towers-five.png')

    # these two read this module's own dusk, so they are asked for only now
    from pb_layers_cave_towers_near import front, near
    save(folded(near(), 32), 'towers-near.png')
    save(folded(front(), 16), 'towers-front.png')
