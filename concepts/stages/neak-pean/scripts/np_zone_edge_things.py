"""The small things of Baray's Edge, each whole out of its painting: the dugout on its trestles, the spirit house, a butterfly and the buffalo in the culvert."""
from functools import lru_cache, partial

import numpy as np
from PIL import Image

import np_zone_edge_flames as flames
import np_zone_edge_stone as stones
from np_art import graded, painting, pieces
from np_settle import settled
from np_zone_edge_kit import blank
from np_zone_edge_stone import REWORK


def whole(piece, least=12):
    """The thing without what lies loose round it."""
    pixels = np.asarray(piece).copy()
    labels = stones.joined(pixels[..., 3] > 0)
    sizes = np.bincount(labels.ravel())
    pixels[np.isin(labels, np.flatnonzero(sizes < least))] = 0

    return Image.fromarray(pixels).crop(Image.fromarray(pixels).getbbox())


# the two blocks it is laid up on: (the stone's spot in the wall's painting, its left column), and the rows kept
# of each, from its top and from its foot
BLOCKS, KEPT = [((20, 420), 10), ((40, 310), 66)], (6, 5)
OLD_STONE = dict(multiply=(0.74, 0.78, 0.76), saturation=0.72)
# clear columns at its right, so that its stern and the paddle there stand on the bank and not past its edge
STERN = 20


def dugout():
    """Keel up on its two trestles (`rework/ed-canoe-up-2`): long and low, with its bow and stern, so that it
    says boat at once; its brown a dry one beside the red bank. Kept off the wet ground on two blocks of the
    dyke's stone, it is tall enough for a raider behind it."""
    boat = whole(painting(str(REWORK / 'ed-canoe-up-2.png'), width=108, colours=28))
    dry = settled(graded(boat, multiply=(0.98, 1.02, 0.92), saturation=0.66), 0.03)
    out = blank(dry.width + STERN, dry.height - 1 + sum(KEPT))
    for spot, left in BLOCKS:
        block = np.asarray(graded(stones.stone(*spot), **OLD_STONE))
        low = settled(Image.fromarray(np.concatenate([block[:KEPT[0]], block[-KEPT[1]:]])), 0.03)
        out.alpha_composite(low, (left, dry.height - 1))

    out.alpha_composite(dry)

    return out


@lru_cache(maxsize=None)
def house():
    """Teak that has stood out in the sun, no louder than the dyke; its candles and marigolds keep their light."""
    painted = pieces(painting('edge-near'), smallest=60)[1]
    bright = np.asarray(graded(painted, multiply=(0.86, 0.88, 0.92), saturation=0.82))
    old = np.asarray(graded(painted, multiply=(0.94, 0.94, 0.9), saturation=0.56)).copy()
    alight = bright[..., :3].astype(int).sum(-1) > 340
    old[alight] = bright[alight]

    return Image.fromarray(old)


def spirit_house(frame):
    """Its two candles outside are the painting's own; now and then one burns a pixel lower."""
    pixels = np.asarray(house()).copy()
    if frame % 2:
        column = 2 + 3 * (frame // 2)
        top = int(np.argmax(pixels[20:32, column, 3] > 0)) + 20
        pixels[top, column] = 0

    return flames.candle(Image.fromarray(pixels), frame)


def golden(piece):
    red, green, blue, _ = np.moveaxis(np.asarray(piece).astype(int), -1, 0)

    return (red > 200) & (green > 120) & (blue < 80)


def butterfly(frame):
    """Wings open, wings shut."""
    small = pieces(painting('life-insects', width=54, colours=24), gap=0, smallest=6)
    yellow = [one for one in small if golden(one).sum() > 5]
    wide = max(one.width for one in yellow[:2])
    out = blank(wide, max(one.height for one in yellow[:2]))
    out.alpha_composite(yellow[frame], ((wide - yellow[frame].width) // 2, 0))

    return graded(out, multiply=(0.98, 0.98, 1.2), saturation=0.66)


# the painting's width that makes the animal 60 long, and the row of it the water stands at
BUFFALO_WIDE, WATERLINE = 256, 19


def buffalo():
    """The Gallop's own buffalo (`rework/g-buffalo`), soaking in the culvert's mouth: cut level at the water, no
    more, and in the shade there."""
    animal = pieces(painting(str(REWORK / 'g-buffalo.png'), width=BUFFALO_WIDE, colours=24), smallest=100)[0]

    return graded(animal.crop((0, 0, animal.width, WATERLINE)), (0.8, 0.86, 0.84), 0.8)


FRAMES = {
    'dress/ed-hide-canoe': dugout,
    'dress/ed-buffalo': buffalo,
    **{f'dress/ed-butterfly-{i}': partial(butterfly, i) for i in range(2)},
    **{f'dress/ed-spirit-house-{i}': partial(spirit_house, i) for i in range(4)},
}
