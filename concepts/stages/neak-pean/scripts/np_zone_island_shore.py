"""What the lake makes of the sanctuary: it cuts it at its line, a wet band over that, and breaks its
picture under it. `pad` is how many columns the layer has before the screen's first.
"""
import numpy as np

from np_water_tools import wavy
from np_zone_island_kit import TALL, blank, picture_of, values_of
from np_zone_island_temple import DROWNED, PAVING, SHORE


def in_lake(piece, left, wide, pad):
    """The sanctuary cut by the lake, wet along the line."""
    out = blank(wide)
    foot = piece.height - DROWNED
    out.alpha_composite(piece.crop((0, 0, piece.width, foot)), (pad + left, SHORE - foot))
    values = values_of(out)
    solid = values[SHORE - 1, :, 3] > 0
    values[SHORE - 2:SHORE, solid, :3] = values[SHORE - 2:SHORE, solid, :3] * 0.7 + np.array((40, 98, 96)) * 0.3

    return picture_of(values)


def mirrored(scene, beat):
    """What the lake makes of all that stands at SHORE, on one of its four beats: the picture broken
    into strokes that slide, and foam that comes and goes along the stone."""
    dry = values_of(scene)
    wide = scene.width
    out = np.zeros((TALL, wide, 4))
    slide = (0, 1, 2, 1)[beat]
    for down in range(PAVING - SHORE + 3):
        source = np.roll(dry[SHORE - 2 - down * 3], slide * (1 if down % 2 else -1), axis=0)
        shown = (source[:, 3] > 0) & (wavy((1, wide), 7, 1, 90 + down + beat * 11)[0] > -0.5 + down * 0.12)
        out[SHORE + down, shown, :3] = source[shown, :3] * 0.62 + np.array((84, 140, 140)) * 0.38
        out[SHORE + down, shown, 3] = 255

    solid = dry[SHORE - 1, :, 3] > 0
    lap = wavy((2, wide), 11, 1, 40 + beat // 2)
    for row in range(2):
        out[SHORE + row, solid & (lap[row] > (0.62, 0.8)[row] - slide * 0.1)] = (206, 224, 208, 190)

    return picture_of(out)
