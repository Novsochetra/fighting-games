"""The Dig's light wells carried on up into the shafts its two rides pass, so nothing ends where the zone's own
picture does: the same courses of brick, the same great root and pier behind them, the same day, row for row.

`above` is how many rows of a well stand over the zone's top; its last 84 rows are the very ones `dig-wells-deep`
shows in the zone, as both are cut from one wall (sp_ride_well_brick.py).

Run after sp_zone_dig_layers.py, for dig-wells-deep: ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_ride_wells.py
"""
import numpy as np
from PIL import Image
from scipy import ndimage

import sp_art as art
from sp_layers_east import Strip, hazed, picture, toned
from sp_layers_east_dig import SHADE, WELLS
from sp_layers_east_walls import column, ragged
from sp_ride_well_brick import OVER as OVER_ZONE, ROWS, brick
from sp_zone_dig_layers import deepened, ragged_foot, save
from sp_zone_dig_piers import OVER

FX = art.GAME / 'backdrops/sambor-prei-kuk/fx'
# what the zone's own shade does to everything in it (`DIG_LIGHTS` of its spec: #2a4c58, multiplied)
WASH = np.array([42, 76, 88]) / 255


def washed(values, share):
    return values * (1 - share + share * WASH)


def well(which, above):
    """One of the roof's holes, `above` rows of it over the zone's top."""
    left, right, seed = WELLS[which]

    return brick(right - left + 24, seed)[OVER_ZONE - above:]


def root(above, light, foot):
    """The great root of the zone's middle layer (`dig-mid`), its rows over the zone's top."""
    values = risen(toned(column(214 + above), *light), above + 213 - foot, above)
    # the lit brick behind it shone through the pinholes down its sides
    holes = ndimage.binary_closing(np.pad(values[..., 3] > 0, 4), np.ones((5, 5)))[4:-4, 4:-4] & (values[..., 3] == 0)
    values[holes] = (*SHADE, 255)

    return values


def pier(which, above):
    """The brick pier beside it, its rows over the zone's top."""

    return which()[OVER - above:OVER]


def risen(piece, last, above):
    """The `above` rows of a layer's piece that end at row `last` of it, in the zone's own far tones."""
    values = np.asarray(hazed(piece, SHADE, 0.16)).astype(float)

    return deepened(values, 0.74, 0.3)[max(0, last - above):last]


def risers(names, above, rng):
    """Strands that hang from the zone's top line go on up into the joint they come out of: `names` are bunches of
    strands and where each hangs, as (picture, x). Gives back their rows over the line."""
    out = np.zeros((above, 384, 4))
    for bunch, left in names:
        row = np.asarray(bunch)[0]
        solid = np.flatnonzero(row[:, 3] > 0)
        for run in np.split(solid, np.flatnonzero(np.diff(solid) > 1) + 1):
            aside, x = int(rng.integers(above // 3, above)), 0
            for up in range(aside):
                x += int(rng.choice([-1, 0, 0, 0, 0, 1])) if up > 3 else 0
                for i in run if up < aside * 0.7 else run[:1]:
                    if 0 <= left + i + x < 384:
                        out[above - 1 - up, left + i + x] = row[i]

    return out


# columns to the left of a beam's own picture, for one that leans out of it on its way up
LEAN = 60


def beam(name, above, slant=0.12, narrows=0.18):
    """A beam of the zone's air (`fx/<name>`) followed back up from its first row: leaning and closing as it does in
    its own picture, on black as it is added to what it falls on."""
    source = np.asarray(Image.open(FX / f'{name}.png').convert('RGB')).astype(float)
    lit = np.flatnonzero(source[0].sum(axis=1))
    middle, width = (lit[0] + lit[-1]) / 2, lit[-1] - lit[0] + 1
    x = np.arange(-LEAN, source.shape[1])
    out = np.zeros((above, len(x), 3))
    for up in range(1, above + 1):
        wide = max(width * 0.5, width - narrows * up)
        at = np.rint(middle + (x - middle + slant * up) * width / wide).astype(int)
        inside = (at >= 0) & (at < source.shape[1])
        out[above - up, inside] = source[(up * 5) % 8, at[inside]]

    return out


def laid(canvas, piece, x, foot):
    """A piece's rows laid on the picture with its last one over row `foot`, whatever falls outside left off."""
    height = min(len(piece), foot)
    piece = np.asarray(piece, float)[len(piece) - height:]
    left, right = max(0, x), min(canvas.shape[1], x + piece.shape[1])
    part = piece[:, left - x:right - x]
    view = canvas[foot - height:foot, left:right]
    view[:] = np.where(part[..., 3:] > 0, part, view)


def zone_layer():
    strip = Strip(984, ROWS)
    for which, (left, _, seed) in enumerate(WELLS):
        strip.hang(ragged(picture(well(which, 0)), seed, 20), left - 12, 0)

    values = np.asarray(strip.image).astype(float)
    ragged_foot(values, np.random.default_rng(22))
    save(values, 'dig-wells-deep')


if __name__ == '__main__':
    zone_layer()
