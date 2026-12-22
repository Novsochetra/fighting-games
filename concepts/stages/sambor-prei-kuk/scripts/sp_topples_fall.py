"""A fall as frames: a standing picture turned about its foot, one frame an angle, on one canvas. Its foot slips
off the edge as it goes, so it ends with its upper side on the walk line."""
from dataclasses import dataclass

import numpy as np
from PIL import Image

from sp_topples_shape import eightfold, picture, turned_onto


GROWS_FROM = 30


@dataclass
class Fall:
    standing: Image.Image
    # the same a little longer each time, one for each frame once it is well over, so its end reaches the
    # far bank and nobody sees it grow
    longer: list
    # the pixel of every frame on the edge it falls from, at the walk line
    foot: tuple
    size: tuple
    # how far under the walk line its lower side ends up, and how far back over the bank its foot
    sink: int
    back: int = 5
    # how far its foot stands in the ground: roots, which never end in one line
    set_in: int = 0
    # stands, leans, gives way (twice), then falls
    upright: tuple = (7, 11, 9, 14)
    angles: tuple = (17, 22, 28, 35, 43, 52, 62, 73, 84)


def eased(share):
    share = min(1, max(0, share))

    return share * share * (3 - 2 * share)


def pose(fall, angle):
    """where the lower right corner of its foot is at an angle"""
    over = eased((angle - 24) / 62)

    return (
        fall.foot[0] - 1 - (fall.back - 1) * over,
        fall.foot[1] + fall.sink * over + fall.set_in * (1 - over),
    )


def frame(fall, angle, image):
    canvas = np.zeros((fall.size[1], fall.size[0], 4), np.uint8)

    return picture(turned_onto(canvas, eightfold(image), angle, pose(fall, angle), image.size))


def frames(fall):
    over = [angle for angle in fall.angles if angle > GROWS_FROM]
    grown = dict(zip(over, fall.longer + fall.longer[-1:] * len(over)))

    return [frame(fall, angle, grown.get(angle, fall.standing)) for angle in fall.upright + fall.angles]


def strip(pictures):
    width, height = pictures[0].size
    out = Image.new('RGBA', (width * len(pictures), height))
    for i, one in enumerate(pictures):
        out.paste(one, (i * width, 0))

    return out
