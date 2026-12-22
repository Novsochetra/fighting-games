"""A zone's wall grown out of its painting, with what time did to it, going round both ways."""
import numpy as np

import sp_art
from sp_kits_colour import bleached, graded, light, varied
from sp_kits_quilt import looped, quilted
from sp_kits_earth import earth_wall
from sp_kits_rock import rock_wall
from sp_kits_wear import even_rows, fallen, gripped, inlaid, seamed


def quiet_edged(values):
    # what goes round has its edge where two columns differ least
    jumps = np.abs(light(values) - light(np.roll(values, 1, axis=1))).mean(axis=0)

    return np.roll(values, -int(jumps.argmin()), axis=1)


def wall_source(spec):
    """The boxes of the wall's painting side by side, and where a patch may not be taken: over their joins."""
    values, _, _ = sp_art.snapped(spec['picture'])
    boxes = spec.get('boxes', [(0, values.shape[0], 0, values.shape[1])])
    source = np.concatenate([values[top:bottom, left:right] for top, bottom, left, right in boxes], axis=1).astype(float)
    source = even_rows(source) if spec.get('even') else source
    joins = np.cumsum([right - left for *_, left, right in boxes])[:-1]

    return source, [(0, len(source), join - 1, join + 1) for join in joins]


def grown_wall(spec, size, seed):
    # a wall is drawn (`rock`, `earth`) or grown out of its painting
    if 'rock' in spec:
        return rock_wall(spec, size, seed)

    if 'earth' in spec:
        return earth_wall(spec, size, seed)

    source, joins = wall_source(spec)
    quilt = spec.get('quilt', {})
    grown = quilted(source, size, seed=seed, **{**quilt, 'avoid': [*joins, *quilt.get('avoid', ())]})

    return seamed(grown, spec['seams'], seed + 39) if 'seams' in spec else grown


def wall(spec, size, seed, worn=False):
    grown = graded(grown_wall(spec, size, seed), **spec.get('grade', {}))
    grown = bleached(grown, spec['bleached']) if 'bleached' in spec else grown
    grown = varied(grown, seed=seed, **spec.get('vary', {}))
    if 'inlay' in spec:
        other = wall(spec['inlay'], size, seed + 45)
        grown = inlaid(grown, other, spec['inlay']['share'], seed + 47)

    # holes and roots are for the open wall: a rim or a tooth is cut from whole stones
    grown = fallen(grown, spec['fallen'], seed + 41) if worn and 'fallen' in spec else grown
    grown = gripped(grown, spec['roots'], seed + 43) if worn and 'roots' in spec else grown

    return quiet_edged(grown)


def built_face(spec, seed):
    """A wall painted as a whole building, its mouldings one over the other: it goes round as it is, `at` (a row of
    the world, a row of the painting) setting which band stands under the walk line."""
    values, _, _ = sp_art.snapped(spec['picture'])
    top, bottom = spec['rows']
    lap = looped(values[top:bottom], spec['length'])
    twice = graded(np.tile(lap, (2, 2, 1)).astype(float), **spec.get('grade', {}))
    twice = bleached(twice, spec['bleached']) if 'bleached' in spec else twice
    grown = varied(twice, seed=seed, **spec.get('vary', {}))
    world, painted = spec['at']

    return np.roll(grown, (world - (painted - top)) % len(grown), axis=0)
