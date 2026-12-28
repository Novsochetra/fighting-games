"""The causeway's own arches, cut from the picture `spillway` on its own pixels: the small arch under the
serpent's steps and the great one under the road, and the broken one under the raiders' terrace. Each is
laid over the road's tiles, so its upper edge follows the walk line over it, under the kerb.

    ~/flux3-env/bin/python bc_zone_causeway_arches.py
"""
import numpy as np
from PIL import Image

from bc_art import painting, save
from bc_zone_causeway_tones import LATERITE, MOSS, WALL, masoned, stepped
from bc_dress_morning_tools import ORDERED, blank, mirrored

LINE = 184
FOOT = 216
# the road's own kerb and its moss lie over this much of the wall
KERB = 9


def bays():
    return masoned(painting(ORDERED / 'spillway.png', colours=48))


def laid(width, parts):
    """(box of the painting, column, row) each, into a picture whose rows are the screen's."""
    out = blank(width, FOOT)
    whole = bays()
    for box, x, y in parts:
        out.alpha_composite(whole.crop(box), (x, y))

    return out


def under_kerb(picture, left, ground, seed):
    """Clear over the kerb: `ground` is [offset, rise] steps, the edge worn a pixel or two."""
    random = np.random.default_rng(seed)
    values = np.asarray(picture).copy()
    x = 0
    while x < picture.width:
        wide = int(random.integers(3, 9))
        worn = int(random.choice((0, 0, 1, 2, 3)))
        for column in range(x, min(picture.width, x + wide)):
            rise = [height for start, height in ground if start <= left + column][-1]
            values[:LINE - rise + KERB + worn, column] = 0
        x += wide

    return Image.fromarray(values, 'RGBA')


def toothed(picture, seed, most=11, right=True):
    """Its ends run out course by course into the road's own wall, never in one line; the right one
    may be the wall's own end."""
    random = np.random.default_rng(seed)
    values = np.asarray(picture).copy()
    for side in (0, 1) if right else (0,):
        y = 0
        while y < picture.height:
            tall, short = int(random.integers(7, 14)), int(random.integers(0, most))
            columns = slice(0, short) if side == 0 else slice(picture.width - short, picture.width)
            values[y:y + tall, columns] = 0
            y += tall

    return Image.fromarray(values, 'RGBA')


def in_shade(picture):
    """The road's kerb throws its shade on the first rows of the arches."""
    solid = np.asarray(picture)[..., 3] > 0
    top = np.where(solid.any(0), np.argmax(solid, 0), FOOT)
    deep = np.arange(FOOT)[:, None] - top[None]
    ramps = (WALL, MOSS, LATERITE)
    out = stepped(picture, ramps, -1, (deep >= 0) & (deep < 4))

    return stepped(out, ramps, -1, (deep >= 0) & (deep < 2))


def road_arches():
    """Offsets 77 to 344 of the zone: the small arch, a pier of laterite, the great arch."""
    ground = ((0, 40), (88, 48), (104, 56), (152, 64))
    small, great = 83, 107
    parts = [
        ((40, 61, 143, 61 + FOOT - 61 - small), 0, 61 + small),
        ((143, 20, 177, FOOT - great), 103, 20 + great),
        ((205, 20, 335, FOOT - great), 137, 20 + great),
    ]

    return in_shade(toothed(under_kerb(laid(267, parts), 77, ground, 3), 4))


def terrace_arch():
    """Offsets 856 to 1016: the broken bay, its beam fallen into the water."""
    down = 46

    broken = laid(160, [((376, 40, 536, FOOT - down), 0, 40 + down)])

    return in_shade(toothed(under_kerb(broken, 856, ((0, 56),), 5), 6))


def bank_arch():
    """Offsets -134 to -8: the same ruin turned round, in the old bank under the first serpent."""
    down, width = 54, 126
    ground = ((-134, 32), (-104, 40), (-88, 48))

    broken = mirrored(laid(width, [((379, 40, 379 + width, FOOT - down), 0, 40 + down)]))

    return in_shade(toothed(under_kerb(broken, -134, ground, 7), 9, right=False))


def trimmed_top(picture):
    box = picture.getchannel('A').getbbox()

    return picture.crop((0, box[1], picture.width, FOOT))


if __name__ == '__main__':
    for name, picture in (
        ('cz-arch-bank', bank_arch()),
        ('cz-arches-road', road_arches()),
        ('cz-arch-terrace', terrace_arch()),
    ):
        cut = trimmed_top(picture)
        save(cut, f'dress/{name}.png')
        print(name, cut.size)
