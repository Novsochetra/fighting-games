"""Phnom Banan's raiders on the game's pixels. ChatGPT painted twelve poses of each; here a pose is only cut, turned and
moved, whole painted parts at a time and still at the painting's size, and then the user's Pixelize makes every pixel and
the one set of colours of a raider, all his pictures in one go (pb_one_sheet.py). Nothing is drawn.

    from pb_raider_poses import Strip, finished, turned, without
"""
from dataclasses import dataclass
from functools import lru_cache

import numpy as np
from PIL import Image, ImageDraw

from pb_art import MISSION, grown, labelled

AGENT = 'Raiders'
INKS = 16
# spots of the painting that Pixelize is given for each game pixel, each way: with two the checks of a cloth come out plain,
# as each spot is then a mix
SPOTS = 8
# figures are told apart on every fourth pixel
GRAIN = 4
SMALLEST = 4000
# the painted outline is thinner than a game pixel and would come out in scraps: it is made this much thicker, in its own
# colour, all round, before Pixelize sees it
RIM, LINE = 3, (14, 9, 14)
ROOM = 40


def cleared(rgb):
    """The painting without its magenta, and without the pink that the magenta left on what it touched."""
    red, green, blue = (rgb[..., i].astype(int) for i in range(3))
    clear = np.minimum(red, blue) - green > 110
    out = np.dstack([rgb, np.where(clear, 0, 255)]).astype(np.uint8)
    pink = ~clear & (blue > green + 14) & (red > green + 14)
    out[..., 2] = np.where(pink, green + (red - green) // 6, out[..., 2])
    out[clear] = 0

    return out


@dataclass(frozen=True)
class Strip:
    """A painted strip: how many of its pixels make one of the game's, its ground line, the column under the hips of each
    figure, and what is done to its colours."""
    name: str
    step: float
    ground: int
    hips: tuple
    recolour: object = None

    def figure(self, place):
        return figures(self)[place].copy()


@lru_cache(maxsize=None)
def figures(strip):
    """Each figure alone on the whole strip, left to right."""
    whole = cleared(np.asarray(Image.open(MISSION / f'chatgpt/{strip.name}.png').convert('RGB')))
    if strip.recolour:
        whole = strip.recolour(whole)

    labels, count = labelled(grown(whole[::GRAIN, ::GRAIN, 3] > 0, 2))
    labels = labels.repeat(GRAIN, 0).repeat(GRAIN, 1)[:whole.shape[0], :whole.shape[1]]
    found = []
    for label in range(1, count + 1):
        mine = (labels == label) & (whole[..., 3] > 0)
        if mine.sum() >= SMALLEST:
            found.append((np.nonzero(mine)[1].min(), np.where(mine[..., None], whole, 0).astype(np.uint8)))

    return [Image.fromarray(figure) for _, figure in sorted(found, key=lambda item: item[0])]


def inside(picture, corners):
    mask = Image.new('1', picture.size)
    ImageDraw.Draw(mask).polygon(corners, fill=1)

    return np.asarray(mask)[..., None]


def part(picture, corners):
    return Image.fromarray(np.where(inside(picture, corners), picture, 0).astype(np.uint8))


def without(picture, corners):
    return Image.fromarray(np.where(inside(picture, corners), 0, picture).astype(np.uint8))


def turned(picture, degrees, about, to=None):
    """Turned clockwise about a point of the painting, which lands on `to`."""
    to = to or about
    spun = picture.rotate(-degrees, Image.BICUBIC, center=about, translate=(to[0] - about[0], to[1] - about[1]))

    return spun


def moved(picture, across, down):
    out = Image.new('RGBA', picture.size)
    out.paste(picture, (across, down))

    return out


def laid(*pictures):
    """The first is the furthest back."""
    out = pictures[0].copy()
    for picture in pictures[1:]:
        out.alpha_composite(picture)

    return out


def outlined(picture):
    values = np.asarray(picture).copy()
    solid = values[..., 3] > 127
    values[~solid] = 0
    values[solid, 3] = 255
    values[grown(solid, RIM) & ~solid] = (*LINE, 255)

    return Image.fromarray(values)


@dataclass(frozen=True)
class Pose:
    """A picture on its strip, and the point of it that stands on the frame's feet point."""
    picture: Image.Image
    strip: Strip
    hips: int

    def on_grid(self):
        """Cut so that the feet point falls between two game pixels; and how many of those lie left of it and over it."""
        roomy = Image.new('RGBA', (self.picture.width + 2 * ROOM, self.picture.height + 2 * ROOM))
        roomy.paste(self.picture, (ROOM, ROOM))
        roomy = outlined(roomy)
        x, y, step = self.hips + ROOM, self.strip.ground + ROOM, self.strip.step
        left, top, right, bottom = roomy.getchannel('A').getbbox()
        over, before = int(np.ceil((y - top) / step)), int(np.ceil((x - left) / step))
        size = int(np.ceil((right - x) / step)) + before, int(np.ceil((bottom - y) / step)) + over
        box = (x - before * step, y - over * step, x + (size[0] - before) * step, y + (size[1] - over) * step)
        fine = roomy.transform((size[0] * SPOTS, size[1] * SPOTS), Image.EXTENT, box, Image.NEAREST)

        return fine, size, (before, over)


def pose(strip, place, picture=None):
    return Pose(picture or strip.figure(place), strip, strip.hips[place])
