"""What frames the five towers: two old frangipani trees in bloom over a broken naga wall at the two
sides, and in the lower corners a fallen drum, dry grass and a branch of blossom against the light.
"""
import numpy as np

from pb_layers_cave_kit import mirrored, placed, read, recoloured
from pb_layers_cave_towers import dusk
from pb_layers_cave_towers_sky import WIDE

GROUND = 154
LEFT = 56


def blossoming(colours):
    """As the towers go to dusk, but the petals keep their cream and the lit bark a little warmth."""
    red, green, blue = colours.T
    out = dusk(colours)
    petal = (red > 200) & (green > 150) & (blue > 70)
    out[petal] = colours[petal] * (0.94, 0.86, 0.8)
    bark = (red > green + 34) & ~petal
    out[bark] = out[bark] * 0.72 + colours[bark] * (0.34, 0.2, 0.14)

    return out


def tree(name, width):
    box = {'great': (0.603, 0.07, 0.99, 0.715), 'round': (0.347, 0.2, 0.585, 0.715)}[name]
    picture = read('frangipani', width, keyed=True)
    left, top, right, bottom = (round(share * size) for share, size in zip(box, (picture.width, picture.height) * 2))
    piece = picture.crop((left, top, right, bottom))

    return recoloured(piece.crop(piece.getbbox()), blossoming)


def wall():
    # the gate's two naga posts with the low wall between them
    piece = read('summit-near', 300, keyed=True).crop((3, 44, 78, 118))

    return recoloured(piece.crop(piece.getbbox()), dusk)


def near():
    great, small, old = tree('great', 340), tree('round', 330), wall()

    return placed(WIDE + LEFT, [
        (great, LEFT - 74, GROUND - great.height + 4),
        (old, LEFT - 42, GROUND - old.height + 6),
        (mirrored(small), LEFT + 336, GROUND - small.height + 4),
    ])


# left, top, right and foot of a plant on its sheet, in shares of the sheet's own size
PLANTS = {
    'fern': (0.005, 0.37, 0.136, 0.69), 'leaves': (0.143, 0.34, 0.27, 0.69), 'grass': (0.277, 0.44, 0.381, 0.69),
    'stone': (0.39, 0.39, 0.53, 0.69), 'branch': (0.69, 0.36, 0.82, 0.69),
}


def shade(colours):
    """Against the evening: a plant keeps its drawing in three dark tones, and petals a little cream."""
    red, green, blue = colours.T
    light = colours @ np.array([0.3, 0.59, 0.11])
    dark = np.array([(0x0e, 0x22, 0x2e), (0x14, 0x30, 0x3c), (0x1e, 0x42, 0x4c), (0x34, 0x5e, 0x5c)], float)
    out = dark[np.digitize(light, (52, 92, 150))]
    petal = (red > 200) & (green > 140) & (blue > 60)
    out[petal] = colours[petal] * (0.86, 0.8, 0.76)

    return out


def plant(name, width=360):
    picture = read('front-plants', width, keyed=True)
    left, top, right, bottom = PLANTS[name]
    piece = picture.crop((round(left * width), round(top * picture.height), round(right * width), round(bottom * picture.height)))

    return recoloured(piece.crop(piece.getbbox()), shade)


def front():
    stone, fern, branch, grass, leaves = (plant(name) for name in ('stone', 'fern', 'branch', 'grass', 'leaves'))

    return placed(WIDE + LEFT, [
        (leaves, LEFT + 352, 216 - leaves.height + 2),
        (stone, LEFT + 312, 216 - stone.height + 8),
        (grass, LEFT + 288, 216 - grass.height + 4),
        (mirrored(fern), LEFT - 18, 216 - fern.height + 6),
        (branch, LEFT + 12, 216 - branch.height + 2),
    ])
