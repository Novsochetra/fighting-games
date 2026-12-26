"""The Island's lake and its far shore, each a painting on its own pixels: the calm jade water the Gallop
rides on (`np-water-plane-b` of the art folder), its glints left only in a narrow path under the
sanctuary, and the noon woods with their sugar palms (`np-sky-noon`), sunk to their crowns, far off in the
haze and turned over in the water under them.
"""
from functools import lru_cache

import numpy as np

from np_art import graded, painting, pieces
from np_fit import folded
from np_zone_island_kit import HORIZON, TALL, blank, flipped, lay, picture_of, values_of

FAR_WIDE = 544
# the painting's width, the row of it that meets the shore, and the column its own glints lie in
PLANE_WIDE, NEAR, GLINTS = 392, 50, 200
# the noon over its morning: a little bluer
NOON, DEPTH = (0.84, 0.97, 1.02), 1.12
# the crown's column on the screen, how far the glints go to its sides, and how light the rest may be
MIDDLE, PATH, CALM = 236, 14, 0.35
# the woods: the painting's width, the rows of it that are crowns, and the air before them
WOODS_WIDE, CROWNS, WOODS_AIR, HAZE = 208, (30, 59), 0.6, (138, 188, 202)
# sky and cloud are paler or bluer than any crown
PALE, BLUE = 168, 26
TONES = 7
GLASS = (0.5, 0.08)


def calmed(values):
    """Away from the path the painter's light strokes go back toward the tone of their row."""
    luma = values[..., :3].mean(-1)
    across = np.abs(np.arange(values.shape[1]) - GLINTS)
    for row in range(len(values)):
        tone = np.median(values[row, :, :3], axis=0)
        light = (luma[row] > tone.mean() + 8) & (across > PATH + row // 8)
        values[row, light, :3] = tone + (values[row, light, :3] - tone) * CALM

    return values


@lru_cache(maxsize=None)
def plane():
    painted = painting('water-plane-b', width=PLANE_WIDE, colours=36, keyed=False)
    lake = painted.crop((0, NEAR, PLANE_WIDE, NEAR + TALL - HORIZON))

    return picture_of(calmed(values_of(graded(lake, NOON, DEPTH))))


def water(wide, middle=MIDDLE):
    """The lake from the horizon down, its glints under column `middle`; at its ends it turns back on itself."""
    lake = plane()
    out = blank(wide, lake.height)
    left = middle - GLINTS
    for turn in range(-2, 3):
        lay(out, flipped(lake) if turn % 2 else lake, left + turn * PLANE_WIDE, lake.height)

    return out


def open_sky(values):
    """What of the painting's sky and cloud lies open above the crowns."""
    red, _, blue = (values[..., i] for i in range(3))
    pale = (values[..., :3].mean(-1) > PALE) | (blue > red + BLUE) & (values[..., :3].mean(-1) > 108)
    seen = np.zeros(pale.shape, bool)
    seen[0] = True
    for _ in range(sum(pale.shape)):
        spread = seen | np.roll(seen, 1, 1) | np.roll(seen, -1, 1)
        spread[1:] |= seen[:-1]
        spread[:-1] |= seen[1:]
        seen = spread & pale | seen & pale

    return seen


def woods():
    values = values_of(painting('sky-noon', width=WOODS_WIDE, colours=24, keyed=False))
    values[open_sky(values)] = 0
    values = values[CROWNS[0]:CROWNS[1]]
    values[..., :3] += (np.array(HAZE, float) - values[..., :3]) * WOODS_AIR
    one = folded(max(pieces(picture_of(values), gap=0), key=lambda piece: piece.width), TONES)
    out = blank(FAR_WIDE + one.width, one.height)
    for i in range(-(-FAR_WIDE // one.width)):
        lay(out, flipped(one) if i % 2 else one, i * (one.width - 1), one.height)

    return out.crop((0, 0, FAR_WIDE, one.height))


def island_far():
    """The lake and its far shore, one picture, so the shore stands in its own light on the water."""
    trees = woods()
    out = lay(blank(FAR_WIDE), water(FAR_WIDE), 0, TALL)
    glass = values_of(trees.transpose(1))[::2]
    glass[..., 3] *= np.linspace(*GLASS, len(glass))[:, None]
    out.alpha_composite(picture_of(glass), (0, HORIZON + 1))

    return lay(out, trees, 0, HORIZON + 1)
