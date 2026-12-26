"""The rides' open flames, off the painting `rework/d-fires`: the pitch fire in the cradle's pot (`flame`), the
raft's lamp (`small_flame`) and the candles (`ride/np-flame-0..3`)."""
import numpy as np
from PIL import Image

from np_art import grown, painting, pieces
from np_rides_matter import saved
from np_rides_paint import GREY, REWORK

# each kind of fire: the painting's width it is cut at, its rows there as shares of the height, and which of its
# painted flames each beat shows; a fire's own sparks lie within `gap` of it
POT = {'width': 185, 'rows': (0, 0.42), 'beats': (0, 1, 2, 4), 'gap': 6}
LAMP = {'width': 150, 'rows': (0.42, 0.7), 'beats': (0, 2, 3, 4), 'gap': 2}
WICK = {'width': 180, 'rows': (0.7, 1), 'beats': (0, 1, 2, 3), 'gap': 2}
# the painted rim is as dark as this: it is taken off, but where a tip goes out in soot
RIM, SOOT, SOOTY = 44, (128, 38, 18), 0.4
# matte: what is orange and yellow keeps this much of its strength
MATTE, WARM = 0.86, np.array((0.98, 1.0, 1.0))
CANDLE = (5, 11)


def burning(kind):
    """The painted flames of one kind from left to right, each with its foot on its last row."""
    whole = np.asarray(painting(str(REWORK / 'd-fires.png'), width=kind['width'], colours=16)).copy()
    first, last = (round(share * len(whole)) for share in kind['rows'])
    found = pieces(Image.fromarray(whole[first:last]), gap=kind['gap'], smallest=6)

    return [matte(rimless(np.asarray(found[which]).copy())) for which in kind['beats']]


def rimless(values):
    dark = (values[..., 3] > 0) & (values[..., :3] @ GREY < RIM)
    inside = (values[..., 3] > 0) & ~dark
    tip = np.arange(len(values))[:, None] < len(values) * SOOTY
    sooty = dark & tip & grown(inside, 1)
    values[dark] = 0
    values[sooty] = (*SOOT, 255)

    return values


def matte(values):
    rgb = values[..., :3].astype(float)
    grey = (rgb @ GREY)[..., None]
    values[..., :3] = np.clip((grey + (rgb - grey) * MATTE) * WARM, 0, 255)
    solid = values[..., 3] > 0
    picture = Image.fromarray(values)

    return picture.crop((*picture.getbbox()[:2], picture.width, np.nonzero(solid.any(1))[0].max() + 1))


def lit(picture, at, beat, kind):
    """`picture` with a flame whose foot stands at `at`, the same column of it in every beat."""
    tongue = burning(kind)[beat]
    foot = np.nonzero(np.asarray(tongue)[-2:, :, 3].any(0))[0]
    column, row = at
    out = picture.copy()
    left, top = column - (foot[0] + foot[-1] + 1) // 2, row - tongue.height + 1
    out.alpha_composite(tongue, (max(0, left), max(0, top)), (max(0, -left), max(0, -top)))

    return out


def flame(picture, at, beat):
    return lit(picture, at, beat, POT)


def small_flame(picture, at, beat):
    return lit(picture, at, beat, LAMP)


def build():
    for beat in range(4):
        candle = lit(Image.new('RGBA', CANDLE), (CANDLE[0] // 2, CANDLE[1] - 1), beat, WICK)
        saved(candle, f'np-flame-{beat}', 16)
