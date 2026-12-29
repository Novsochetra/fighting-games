"""The Gravity Warden's poses on the game's pixels. ChatGPT painted two to a picture and never quite as large twice, so
each is first brought to one size by his waist plate, on the grid its own pixels were painted on, and then goes through
Pixelize. Nothing is drawn."""
import numpy as np
from PIL import Image, ImageFilter

from pb_art import CACHE, MISSION, cleared, labelled, painting, trimmed

# (painting, which of its two): how wide his waist plate is painted there
WAISTS = {
    (1, 0): 290, (1, 1): 297, (2, 0): 234, (2, 1): 246, (3, 0): 269, (3, 1): 262, (4, 0): 258, (4, 1): 264,
    (5, 0): 278, (5, 1): 277, (6, 0): 256, (6, 1): 256,
    # struck and beaten he leans or lies, so these go by his hammers
    (7, 0): 256, (7, 1): 262, (9, 0): 254, (9, 1): 256, (10, 0): 274, (10, 1): 277, (11, 0): 270, (11, 1): 266,
    (12, 0): 256, (12, 1): 256,
}
WAIST = 72
COLOURS = 48
# how far from the waist's own word the painted grid is looked for
NEAR = np.linspace(0.965, 1.035, 57)


def halves(number):
    """the two poses of a picture, left to right: its two great pieces, each with the small ones nearest to it"""
    picture = np.asarray(cleared(Image.open(MISSION / f'chatgpt/boss/warden-{number}.png')))
    coarse = 4
    labels, count = labelled(picture[::coarse, ::coarse, 3] > 0)
    sizes = np.bincount(labels.ravel())
    middles = np.array([np.nonzero(labels == one)[1].mean() for one in range(1, count + 1)])
    great = sorted(np.argsort(sizes[1:])[-2:], key=lambda one: middles[one])
    side = np.concatenate([[-1], np.abs(middles[:, None] - middles[great]).argmin(1)])
    # one coarse step wider, so the thin outline between two coarse points is kept
    mine = [np.asarray(Image.fromarray(side[labels] == one).filter(ImageFilter.MaxFilter(3))) for one in (0, 1)]
    whole = [part.repeat(coarse, 0).repeat(coarse, 1)[:picture.shape[0], :picture.shape[1], None] for part in mine]

    return [Image.fromarray(np.where(part, picture, 0).astype(np.uint8)) for part in whole]


def edges(picture, axis):
    values = np.asarray(picture.convert('RGBA')).astype(float)
    values[values[..., 3] == 0] = 0

    return np.abs(np.diff(values[..., :3], axis=axis)).sum(axis=(2, 1 - axis))


def grid_of(picture, about):
    """the size of a painted pixel near `about`, and where the first whole one begins each way"""
    lines = [edges(picture, axis) for axis in (1, 0)]
    spots = [np.arange(len(line)) + 1 for line in lines]

    def turns(size):
        return [(line * np.exp(2j * np.pi * spot / size)).sum() / line.sum() for line, spot in zip(lines, spots)]

    size = max((about * near for near in NEAR), key=lambda size: sum(map(abs, turns(size))))
    begins = [np.angle(turn) / (2 * np.pi) * size % size for turn in turns(size)]

    return size, begins


def pose(number, which):
    picture = halves(number)[which]
    size, (left, top) = grid_of(picture, WAISTS[number, which] / WAIST)
    across, down = int((picture.width - left) / size), int((picture.height - top) / size)
    box = (left, top, left + across * size, top + down * size)
    whole = 4
    source = CACHE / f'warden-{number}-{which}.png'
    on_magenta = Image.new('RGBA', picture.size, (255, 0, 255, 255))
    on_magenta.alpha_composite(picture)
    on_magenta.convert('RGB').transform((across * whole, down * whole), Image.EXTENT, box, Image.NEAREST).save(source)

    return trimmed(painting(str(source), across, COLOURS)), size
