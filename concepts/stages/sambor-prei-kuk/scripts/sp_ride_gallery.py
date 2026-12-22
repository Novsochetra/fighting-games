"""The foot of the last hoist's shaft (sp_ride_hoist.py), over the Gallery's own picture (sp_layers_east_gallery.py):
its shade, the roots that hang down its wall and the day over it all go on from the
zone's top row and are let go of one by one, so no line is left where the zone's picture ends.
"""
import numpy as np
from PIL import Image

import sp_art as art
from sp_layers_east import glowing, hazed, numbers, picture, toned
from sp_layers_east_gallery import DAY as DAY_TONE, ROOTS, SHADE
from sp_layers_east_plants import strands
from sp_ride_wells import LEAN, beam, laid, risers, washed

# the Gallery's own shade (`lights` of its spec) and the strength its air lays the day at
WASH, DAY = 0.22, 0.5 * 0.94 + 0.22 * 0.55
EASE, REACH = 170, 300
# the wall's rows over the zone's top
OVER = 32
WALL = art.GAME / 'backdrops/sambor-prei-kuk/gallery-wall.png'
STRANDS = [(140, 22, 110), (206, 34, 84), (300, 18, 96), (60, 20, 60)]


def far(piece):
    return np.asarray(hazed(piece, SHADE, 0.12)).astype(float)


def met(image):
    """The shaft, and under it the rows of the Gallery's wall that stand over its zone (`OVER`), turned to the zone's
    own light toward their last."""
    values = np.concatenate([np.asarray(image), np.asarray(Image.open(WALL).convert('RGBA'))[:OVER]]).astype(float)
    values[..., :3] = numbers(glowing(picture(values), [(178, len(values) - OVER, 104, 80)], DAY_TONE, 0, 0.16, 8))[..., :3]
    foot = values[..., :3]
    bunches = [(far(toned(strands(wide, long, 120 + at, ROOTS), 0.8)), left) for at, (left, wide, long) in enumerate(STRANDS)]
    laid(values, risers(bunches, 96, np.random.default_rng(8)), 0, len(values) - OVER)

    rows = np.arange(len(values), 0, -1)
    share = (WASH * np.clip(1 - rows / EASE, 0, 1))[:, None, None]
    foot[:] = washed(foot, share)
    light = beam('dig-day-wide', REACH) * (np.arange(REACH) / REACH)[:, None, None]
    foot[-REACH:, 121 - LEAN:271] += light * DAY

    return values
