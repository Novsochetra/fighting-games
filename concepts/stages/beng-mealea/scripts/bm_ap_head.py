"""One of her heads as the frames want it: cut from the picture, its face changed, as big as the others."""
from functools import lru_cache

import numpy as np

from bm_ap_crowns import crowned, rounded
from bm_ap_cut import cut, inside
from bm_ap_dome import domed, strayed
from bm_ap_faces import face_of, laid
from bm_ap_front import FLOWER, front
from bm_ap_heads import spec_of
from bm_ap_heads_redrawn import flowered
from bm_ap_inks import CLEAR, FACE_INKS, HAIR_INKS
from bm_ap_round import FRONT, topped
from bm_ap_shade import modelled
from bm_ap_tilt import tilted, turned

# no columns and no rows
NONE = ((), ())
# so many pixels of her fringe behind its edge are loose
LOOSE = 6


def faded(grid, spec):
    """The pale band over her head goes out where the cap ends and the locks begin."""
    out = grid.copy()
    for column, ink in enumerate((HAIR_INKS[3], HAIR_INKS[3], HAIR_INKS[4], HAIR_INKS[4], HAIR_INKS[5], HAIR_INKS[5]), start=spec.get('fades', len(grid[0]))):
        part = out[:, column : column + 1]
        part[(part > ink) & (part <= HAIR_INKS[6])] = ink

    return out


def grown(grid, twice):
    """The grid with some of its plain columns and rows drawn twice, and where each of the old went."""
    counts = [np.ones(size, int) for size in grid.shape]
    for axis, places in enumerate(twice[::-1]):
        counts[axis][list(places)] = 2

    wider = np.repeat(np.repeat(grid, counts[0], 0), counts[1], 1)

    return wider, [np.cumsum(count) - count for count in counts[::-1]]


def swayed(grid, middle, rows):
    """Her fringe a pixel further over her brow on these rows, measured from the middle of her face: its thin
    strands go with it."""
    out = grid.copy()
    for y in range(middle[1] + rows[0], middle[1] + rows[1]):
        skin = np.nonzero(np.isin(grid[y], FACE_INKS))[0]
        if not len(skin):
            continue

        first = skin[0]
        bare = np.nonzero(np.isin(grid[y, first:], FACE_INKS[3:]))[0]
        end = first + (bare[0] if len(bare) else 0)
        out[y, first - LOOSE + 1 : end + 1] = grid[y, first - LOOSE : end]

    return out


def trimmed(grid, middle):
    """It without what is clear round it, and where the middle of her face is then."""
    down, along = np.nonzero(grid != CLEAR)
    top, left = down.min(), along.min()

    return grid[top : down.max() + 1, left : along.max() + 1], (int(middle[0] - left), int(middle[1] - top))


def flowering(picture, place):
    grid, middle = picture

    return flowered(grid, middle, place), middle


@lru_cache
def head(name, face='calm', sways=None, tilt=0):
    """Its inks cut to its box, and where in the box the middle of her face is."""
    if name == 'front':
        grid, middle = front()

        return trimmed(*flowering((topped(grid, middle, FRONT), middle), FLOWER))

    spec = spec_of(name)
    grid = faded(cut(spec['cap'], spec['face']), spec)
    like = spec.get('like', name)
    grid = laid(modelled(grid, like, inside), spec.get('redrawn', []) + face_of(name, face))
    grid, (columns, rows) = grown(grid, spec.get('twice', NONE))
    middle = columns[spec['middle'][0]], rows[spec['middle'][1]]
    if 'crown' in spec:
        grid = crowned(grid, middle, spec['crown'])

    if 'dome' in spec:
        if 'tips' in spec['dome']:
            grid = rounded(grid, middle, spec['dome']['tips'])

        grid = domed(grid, middle, spec['dome'], spec.get('is_open', False))

    if 'top' in spec:
        grid = topped(grid, middle, spec['top'])

    if 'strays' in spec:
        grid = strayed(grid, middle, spec['strays'])

    if sways:
        grid = swayed(grid, middle, sways)

    place = spec.get('flower')
    if tilt:
        grid = tilted(grid, middle, tilt)
        place = tuple(2 * round(float(side) / 2) for side in turned(np.array(place, float), tilt))

    return trimmed(flowered(grid, middle, place), middle)
