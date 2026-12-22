"""The shadows that the road's things throw on the turf to their right, away from the break in the sky."""
import numpy as np

from pd_zone_fields_day import ROAD, SLANT
from pd_zone_fields_spec import surfaces
from pd_zone_fields_tools import blank, picture

# the stretches of road whose things throw a shadow: first and last world column, first and last row
CASTS = {'dike': (408, 624, 116, 146), 'road': (720, 880, 116, 146), 'levee': (1060, 1452, 114, 160)}
DARK, REACH = (24, 26, 20), 32


def shadow_at(x, walk):
    """How dark the turf is there: whether something stands between it and the light, near or far."""
    held = 0
    for rise in range(8, REACH):
        column, row = round(x - rise * SLANT), walk - rise
        if 0 <= column < ROAD.shape[1] and row >= 0 and ROAD[row, column, 3] > 200:
            held += 1
            if held == 2:
                return 0.46 if rise < 20 else 0.3

    return 0


def cast(name):
    first, last, top, foot = CASTS[name]
    out = blank(last - first, foot - top)
    walks = surfaces(first, last)
    shades = np.array([shadow_at(x, int(walks[x - first])) for x in range(first, last)])
    # a gap of a pixel or two in a shadow is the picture's, not the light's
    for i in range(2, len(shades) - 2):
        if shades[i] == 0 and shades[i - 2:i].max() and shades[i + 1:i + 3].max():
            shades[i] = min(shades[i - 2:i].max(), shades[i + 1:i + 3].max())
    for i, shade in enumerate(shades):
        walk = int(walks[i])
        for row in range(walk - 3, walk + 6):
            if shade and top <= row < foot and ROAD[row, first + i, 3] > 200:
                out[row - top, i] = (*DARK, round(255 * shade * (1 if row < walk + 4 else 0.6)))

    return picture(out)


def cast_pieces():
    out = {}
    for name, (first, last, top, _) in CASTS.items():
        out[f'fields-cast-{name}'] = cast(name)
        print(f'cast {name}: middle {(first + last) / 2 - 300}, first row {top}')

    return out
