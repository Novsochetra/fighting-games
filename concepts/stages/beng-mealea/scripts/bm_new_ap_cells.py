"""The pictures ChatGPT painted of the Ap (`chatgpt/rework/ap-*.png`), one by one, each with the spot of it
that is the middle of her face. Nothing here draws: it only cuts."""
from functools import lru_cache

import numpy as np
from PIL import Image
from scipy import ndimage

from bm_new_sheet import keyed

HIGH = 128
# skin in the shade is at least this light, all three of its colours together, and goes no further than this
SHADED, REACHES = 320, 16
# how wide a cell of each sheet is, and the middle of her face in every one of them
SHEETS = {
    'idle': (128, [(75, 50), (75, 50), (76, 50), (76, 50), (76, 50), (75, 50)]),
    'drift': (128, [(84, 56)] * 6),
    'swoop': (128, [(87, 54), (92, 57), (87, 76), (89, 85), (85, 88), (90, 61)]),
    'lash': (128, [(94, 64), (96, 65), (81, 76), (40, 56), (36, 56), (36, 57)]),
    'strike': (192, [(59, 62)] * 4),
    'rise': (128, [(78, 53), (79, 53), (79, 53), (79, 53), (79, 53), (72, 53)]),
    'dark': (128, [(78, 55), (77, 54), (75, 54), (95, 41), (86, 52), (66, 54)]),
    'thorns': (128, [(95, 47), (80, 56), (97, 57), (92, 50), (83, 51), (79, 51)]),
    'level': (128, [(106, 62), (106, 62), (106, 62), (80, 54), (58, 43), (58, 43)]),
    'home': (128, [(76, 54), (76, 54), (79, 67), (65, 62), (64, 62), (63, 70)]),
    'small': (128, [(77, 55), (77, 55), (63, 65), (66, 61), (64, 64), (64, 64)]),
}
# her last two flames were painted with a playing card's heart in them: the big flame made smaller goes in their place
SMALLER = {('small', 5): (('home', 6), 0.5), ('small', 6): (('home', 6), 0.32)}


@lru_cache
def sheet(name):
    return keyed(f'ap-{name}')


def cell(name, number):
    """The picture `number` of a sheet, counted from 1, and the middle of her face in it."""
    if (name, number) in SMALLER:
        big, size = SMALLER[name, number]
        return smaller(*cell(*big), size)

    wide, middles = SHEETS[name]
    picture = sheet(name)
    row, column = divmod(number - 1, picture.shape[1] // wide)

    return picture[row * HIGH : (row + 1) * HIGH, column * wide : (column + 1) * wide], middles[number - 1]


def smaller(picture, middle, size):
    solid = picture[..., 3:] > 0
    image = Image.fromarray(np.where(solid, picture, 0).astype(np.uint8), 'RGBA').convert('RGBa')
    small = image.resize([round(side * size) for side in image.size], Image.BOX).convert('RGBA')
    values = np.asarray(small).astype(int)
    seen = values[..., 3:] > 127
    whole = np.concatenate([values[..., :3], np.full(seen.shape, 255)], axis=2)

    return np.where(seen, whole, 0), tuple(round(spot * size) for spot in middle)


def warm_of(picture):
    """Her flower, the thorns and the gold: whatever is redder than it is blue."""
    return (picture[..., 3] > 0) & (picture[..., 0] > picture[..., 2] + 6)


def face_of(picture):
    """Where her face is: round all of her pale skin, with what lies on it, and on through the skin in the shade
    as far as the dark line of her hair."""
    red, green, blue = (picture[..., i] for i in range(3))
    pale = (red > 165) & (green > 185) & (blue > 180) & (blue - red < 30) & ~warm_of(picture)
    marks, count = ndimage.label(ndimage.binary_opening(pale))
    sizes = ndimage.sum(pale, marks, range(1, count + 1))
    skin = np.isin(marks, [i for i, size in enumerate(sizes, start=1) if size >= 25])

    free = (picture[..., 3] > 0) & ~warm_of(picture)
    whole = hull(skin) & free
    shaded = free & (red + green + blue > SHADED) & (blue - green < 24)

    return ndimage.binary_dilation(whole, iterations=REACHES, mask=whole | shaded)


def hull(mask):
    """Everything that lies between two points of it, looked at from sixteen sides."""
    rows, columns = np.nonzero(mask)
    if not len(rows):
        return mask

    down, across = np.indices(mask.shape)
    inside = np.ones(mask.shape, bool)
    for turn in np.arange(16) * np.pi / 8:
        ahead, under = np.cos(turn), np.sin(turn)
        inside &= across * ahead + down * under <= (columns * ahead + rows * under).max() + 0.5

    return inside
