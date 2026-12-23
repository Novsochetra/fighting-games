"""A thing off a painting made into a drawing: cut out at its full size, turned if it must lie or
lean, brought down to game size by Pixelize, then every pixel into the ink it belongs to at the light
it had among its own. The painting gives the form, the inks give the colour."""
import os
import tempfile
from functools import lru_cache
from pathlib import Path

import numpy as np
from PIL import Image

from bm_kit_matter import calmed
from bm_props_matter import Drawing, tight
from bm_source import Colours, Options, cleared, painting, pixelize, snapped

KEPT = Path(os.environ.get('BM_CACHE', Path(tempfile.gettempdir()) / 'beng-mealea-pixels'))
LUMA = np.array([0.3, 0.59, 0.11])

HUES = dict(
    red=lambda red, green, blue: (red > green * 1.75) & (red > blue + 40),
    warm=lambda red, green, blue: red > blue + 28,
    leafy=lambda red, green, blue: (green > red + 8) & (green > blue + 22),
    pale=lambda red, green, blue: (np.minimum(np.minimum(red, green), blue) > 170),
    golden=lambda red, green, blue: (red > 190) & (green > 110) & (blue < 120),
)


@lru_cache(maxsize=None)
def clear_painting(name):
    return cleared(painting(name))


def small(name, box, width, turn=0, colours=20):
    """The part of a painting inside `box` (its own pixels), `width` game pixels across."""
    done = KEPT / f'prop-{name}-{"-".join(map(str, box))}-{width}-{turn}-{colours}.png'
    if done.exists():
        return Image.open(done).convert('RGBA')

    alone = clear_painting(name).crop(box)
    if turn:
        alone = alone.rotate(turn, Image.Resampling.NEAREST, expand=True)

    alone = alone.crop(alone.getchannel('A').getbbox())
    image = pixelize(alone, Options(width=width, colours=Colours('none', colours))).image.convert('RGBA')
    KEPT.mkdir(parents=True, exist_ok=True)
    image.save(done)

    return image


def own(name, number=None, box=None):
    """A thing of a sheet on the painting's own pixels, for what was painted at game size."""
    from bm_pieces import pieces

    sheet = snapped(name)

    return sheet.crop(box) if box else pieces(sheet)[number][1]


def spread(light, mine, reach):
    """How light each pixel is among its own kind, the darkest and the brightest of them stretched to
    the ends of `reach`."""
    low, high = np.percentile(light[mine], (3, 98))

    return np.interp(light, (low, max(high, low + 1)), reach)


def cast(image, inks, reach=(0.04, 0.97), calm=True):
    """`inks` is one ink, or [(ink, hue, reach)] tried in turn; the last one, its hue None, takes what
    is left."""
    pixels = np.asarray(image.convert('RGBA')).astype(float)
    solid = pixels[..., 3] > 127
    light = pixels[..., :3] @ LUMA
    ink = np.full(solid.shape, '', dtype='U12')
    out = np.full(solid.shape, np.nan)
    left = solid.copy()
    rules = [(inks, None, reach)] if isinstance(inks, str) else [(*rule, reach)[:3] for rule in inks]
    for name, hue, ends in rules:
        mine = left & (HUES[hue](*np.moveaxis(pixels[..., :3], -1, 0)) if hue else True)
        if mine.sum() > 1:
            out[mine] = spread(light, mine, ends)[mine]
            ink[mine] = name

        left &= ~mine

    if calm:
        out = np.where(solid, calmed((out * 7).round()) / 7, np.nan)

    return tight(Drawing(out, ink))
