"""The Conduit's drain wall opened: bays of chatgpt/drain-wall.png with their back taken out, each by the
painting's own stones, onto the halls behind.
"""
import numpy as np
from PIL import Image, ImageDraw

# the painting's own columns: the bays that are used and the pillars between them
BAYS = dict(jar=(11, 71), fallen=(86, 147), plain=(317, 379), lotus=(394, 457))
PILLARS = [(70, 87), (146, 163), (222, 240), (300, 318), (378, 395), (455, 472)]
FOOT = 162


def bay(wall, name):
    left, right = BAYS[name]

    return np.asarray(wall.crop((left, 0, right, wall.height))).copy()


def inside_arch(values):
    """The niche's hole as the painting steps it: (from row, half its width)."""
    rows, columns = np.mgrid[0:values.shape[0], 0:values.shape[1]]
    away = np.abs(columns - values.shape[1] / 2 + 0.5)
    hole = np.zeros(values.shape[:2], bool)
    for top, half in ((34, 7), (40, 10), (46, 14), (52, 18), (60, 22)):
        hole |= (rows >= top) & (away < half)

    return hole & (rows < FOOT)


def opened(wall):
    """The jar's corbelled niche without its back: only its stepped rim is left."""
    niche = bay(wall, 'jar')
    niche[inside_arch(niche)] = 0

    return niche


def opening(wall, width):
    """As wide as asked: the plain bay's own bricks close the wider crown, as high as the niche's are."""
    niche = opened(wall)
    half = niche.shape[1] // 2
    crown = bay(wall, 'plain')[:, 22:22 + width - niche.shape[1]]
    crown[niche[:, half - 1, 3] == 0] = 0

    return np.concatenate([niche[:, :half], crown, niche[:, half:]], 1)


# what still stands of the fallen bay, by its own painted outline: the wall's torn upper corner and the
# blocks at the pillar's foot
STANDING = [
    [(86, 0), (86, 30), (116, 30), (116, 33), (125, 33), (125, 39), (127, 40), (128, 46), (134, 47), (134, 53), (139, 54), (139, 59),
     (142, 60), (142, 66), (147, 67), (147, 0)],
    [(121, 150), (130, 147), (133, 142), (138, 139), (142, 139), (144, 143), (144, 149), (147, 150), (147, 180), (121, 180)],
    [(86, 163), (147, 163), (147, 180), (86, 180)],
]


def broken(wall):
    """The widest: the niche's stepped side on the left, on the right a wall that has fallen in."""
    left, _ = BAYS['fallen']
    right = bay(wall, 'fallen')
    mask = Image.new('L', (right.shape[1], right.shape[0]))
    for outline in STANDING:
        ImageDraw.Draw(mask).polygon([(x - left, y) for x, y in outline], fill=255)

    right[np.asarray(mask) == 0] = 0

    return np.concatenate([opened(wall)[:, :30], right], 1)
