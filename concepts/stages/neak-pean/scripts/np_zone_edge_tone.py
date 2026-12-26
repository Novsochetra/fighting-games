"""The morning of Baray's Edge as numbers: how light its lake lies on every row, the colour of its air, and
how a painting is brought down into that light."""
from functools import lru_cache

import numpy as np
from PIL import Image

AIR, FOAM = '#a9b79c', '#c3ccac'
LIGHT = np.array([0.3, 0.59, 0.11])


@lru_cache(maxsize=None)
def rows_of_the_lake():
    from np_zone_edge_sky import morning, whole

    return morning(whole()).mean(axis=1)


def lake(row):
    """The lake's own colour on a row of the screen."""
    return rows_of_the_lake()[min(row, 215)]


def settled(picture, multiply=(1, 1, 1), saturation=1.0, roof=255, over=0.4):
    """One multiply for the whole piece; what is still lighter than `roof` keeps only `over` of the rest."""
    pixels = np.asarray(picture.convert('RGBA')).astype(float)
    rgb = pixels[..., :3]
    grey = (rgb @ LIGHT)[..., None]
    rgb = (grey + (rgb - grey) * saturation) * np.array(multiply)
    light = np.maximum((rgb @ LIGHT)[..., None], 1e-6)
    rgb *= np.where(light > roof, (roof + (light - roof) * over) / light, 1)
    out = np.dstack([np.clip(rgb, 0, 255), pixels[..., 3]]).round().astype(np.uint8)
    out[out[..., 3] == 0] = 0

    return Image.fromarray(out)
