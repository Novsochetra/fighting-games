"""What wear does to the fields' clay and stone: cracks aslant over the clods, the damp the flood leaves on
a post's foot, a top broken off by clods where a piece goes on into the dike, moss, and a brick that fell
out of its wall."""
import numpy as np

from pd_kit_fields import CLAY
from pd_kit_matter import noise
from pd_zone_fields_kit import BRICK, MOSS
from pd_zone_fields_piers import stepped


def cracked(pixels, cracks):
    """Cracks that run aslant over the clods, each a line of points ([column, row]): dark, their lower lip
    lit, so the face is not all level courses."""
    for points in cracks:
        for (x, y), (to_x, to_y) in zip(points, points[1:]):
            steps = max(abs(to_x - x), abs(to_y - y))
            for step in range(steps):
                column, row = round(x + (to_x - x) * step / steps), round(y + (to_y - y) * step / steps)
                if pixels[row, column, 3] and pixels[row + 1, column, 3]:
                    pixels[row, column, :3] = CLAY[0 if step % 5 else 1]
                    pixels[row + 1, column, :3] = CLAY[4]

    return pixels


def soaked(pixels, spec):
    """The clay just over the flood has drunk of it: a band darker than the rest, its edge uneven."""
    height, width = pixels.shape[:2]
    first = spec['mark'] - stepped(width, 47, 0, 4, (3, 7))
    wet_rows = np.arange(height)[:, None] >= first[None]
    pixels[wet_rows, :3] = (pixels[wet_rows, :3] * (0.76, 0.77, 0.8)).round().astype(np.uint8)

    return pixels


def sunk_in(pixels, crown, seed):
    """Up to the column `crown` begins with, its top goes on into the dike over it: broken off by whole
    clods, for a level seam would lie there. Its left side has clay beside it for so many rows."""
    last, beside = crown
    worn = stepped(last, seed, 0, 7, (3, 8))
    pixels[:, :last][np.arange(len(pixels))[:, None] < worn[None]] = 0
    for line in pixels[:beside]:
        solid = np.flatnonzero(line[:, 3])
        if len(solid) > 4:
            line[solid[:2]] = line[solid[3]]

    return pixels


def mossy(out, box, seed):
    """Moss that took hold on a stone or a clod in `box` (left, top, wide, tall): whole in its middle, thin
    at its edge."""
    left, top_row, wide, tall = box
    y, x = np.mgrid[0:tall, 0:wide]
    grain = noise((16, 16), (3, 3), seed)[:tall, :wide]
    near = np.hypot((x - wide / 2) / wide * 2, (y - tall / 2) / tall * 2)
    for row, column in np.argwhere(near + grain * 0.6 < 0.72):
        tone = int(np.clip(round(3.4 - row / tall * 2 + grain[row, column] * 1.2), 1, 5))
        out[top_row + row, left + column] = (*MOSS[tone].round().astype(int), 255)

    return out


def fallen(out, brick):
    """A brick out of the wall, sunk in the clay below it, one end lower: lit along its top, dark under it."""
    left, row, tilt = brick
    for column in range(7):
        down = row + (tilt if column > 3 else 0)
        for deep, tone in enumerate((5, 3, 2)):
            out[down + deep, left + column] = (*BRICK[tone - (column == 6)].round().astype(int), 255)
        out[down + 3, left + column] = (*CLAY[0].round().astype(int), 255)

    return out
