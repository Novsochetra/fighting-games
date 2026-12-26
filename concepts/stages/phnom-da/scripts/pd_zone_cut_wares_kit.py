"""One frame of the breakables' sheet: its size, how a thing is laid in it, and the line and shade every thing on the
road has."""
import numpy as np
from PIL import Image

from pd_hill_kit import picture_of, rgba

FRAME, TALL = 48, 30
# the row a thing stands on: the last two are its shade
FLOOR = 28
# the crates' own dark brown, never black
OUTLINE = (59, 26, 11)
POOL = [(58, 74, 80), (104, 126, 132), (176, 192, 192)]


def empty():
    return np.zeros((TALL, FRAME, 4))


def put(pixels, picture, left, foot, turn=0):
    """A lifted thing with its lowest row just over `foot`; `turn` lays it over, in degrees."""
    thing = rgba(picture.rotate(turn, Image.NEAREST, expand=True)) if turn else rgba(picture)
    thing = thing[thing[..., 3].any(1)][:, thing[..., 3].any(0)]
    top = foot - thing.shape[0]
    place = pixels[top:foot, left:left + thing.shape[1]]
    solid = thing[:place.shape[0], :place.shape[1], 3] > 200
    place[solid] = thing[:place.shape[0], :place.shape[1]][solid]

    return pixels


def edged(pixels):
    """A dark line round it, as every thing on the road has, and `shaded`."""
    solid = pixels[..., 3] > 0
    near = np.zeros_like(solid)
    near[1:] |= solid[:-1]
    near[:-1] |= solid[1:]
    near[:, 1:] |= solid[:, :-1]
    near[:, :-1] |= solid[:, 1:]
    near[FLOOR + 1:] = False
    pixels[near & ~solid] = (*OUTLINE, 255)

    return shaded(pixels, np.flatnonzero(solid[FLOOR - 3:FLOOR].any(0)))


def shaded(pixels, columns):
    """Its shade on the stone, under the `columns` it stands over."""
    for row, inset, dark in ((FLOOR, 0, 150), (FLOOR + 1, 2, 90)):
        for x in range(columns.min() + inset, columns.max() + 1 - inset):
            if pixels[row, x, 3] == 0:
                pixels[row, x] = (18, 10, 12, dark)

    return picture_of(pixels)


def brimming(pixels, left, right, row):
    """Rain standing in it to the lip, one glint where the storm's sky lies on it."""
    for x in range(left, right):
        pixels[row, x] = (*POOL[2 if (x * 5) % 11 < 4 else 1], 255)
        pixels[row + 1, x, :3] = POOL[0]
