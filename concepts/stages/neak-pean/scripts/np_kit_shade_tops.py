"""What a shaded kit is walked on. A top is 32 rows: 16 over the walk line (the atlas's lip) and 16
under it; a run wraps at its width, an end (`l`, `r` or both) is one cell with its corner to the air."""
import numpy as np

from np_kit_shade_atlas import CELL, HALF, SCREEN
from np_kit_shade_bonds import lengths
from np_kit_shade_edges import drawn, foot
from np_kit_shade_growth import cushion
from np_kit_shade_matter import lay, paint

ENDS = dict(run='', left='l', right='r', one='lr')


def course(width, talls, ends, random):
    """The boxes of one course from the walk line down: a run of slabs, or the one slab of an end."""
    if width == CELL:
        first = 0 if 'l' in ends else -6
        last = CELL + (1 if 'r' in ends else 6)
        return [(CELL + first, CELL, last - first, int(random.integers(*talls)))]

    boxes, left = [], 0
    for wide in lengths(width, (13, 27), random):
        boxes.append((left, CELL, wide, int(random.integers(*talls))))
        left += wide

    return boxes


def slabs(width, spec, seed, ends='', talls=(10, 13)):
    """One course of worn slabs, no gap in its first rows. Each is drawn from a row over the walk line,
    so its lit edge is the line itself, and only a few stand that pixel proud of it."""
    random = np.random.default_rng(seed)
    boxes = [(x, y - 1, wide, tall + 1) for x, y, wide, tall in course(width, talls, ends, random)]
    tones, kinds, stones = drawn((max(width, CELL * 3), CELL * 2), boxes, spec, seed)
    proud = random.random(len(boxes))[stones['stone']] < (0.28 if width > CELL else 0)
    tones[:CELL][~proud[:CELL]] = np.nan
    tones[CELL] = np.where(np.isnan(tones[CELL]), np.nan, np.maximum(tones[CELL], spec['base'] + 1.3))

    columns = slice(0, width) if width > CELL else slice(CELL, CELL * 2)
    tones, kinds = tones[:, columns].copy(), kinds[:, columns]
    seam = tones[CELL:CELL + min(talls) - 4]
    seam[np.isnan(seam)] = spec['joint']

    return round_ends(tones, ends), kinds


def round_ends(tones, ends):
    for hand, order in (('l', slice(None)), ('r', slice(None, None, -1))):
        if hand in ends:
            turned = tones[:, order]
            turned[:CELL + 1, :1] = np.nan
            turned[:CELL, :3] = np.nan

    return tones


def patches(width, spots, seed):
    """Moss over the walk line: each patch is (its middle, half its width, how far it hangs)."""
    out = np.full((CELL * 2, width), np.nan)
    random = np.random.default_rng(seed)
    for x, half, drop in spots:
        cushion(out, (x, CELL), half, drop, random)

    return out


def cast(art, shade, alphas=(130, 80, 40)):
    """The soft dark a slab or a mat throws on the wall under it."""
    out = art.copy()
    solid = art[..., 3] == 255
    for step, alpha in enumerate(alphas, 1):
        below = np.zeros_like(solid)
        below[CELL + step:] = solid[CELL:-step]
        out[below & (out[..., 3] == 0)] = (*shade, alpha)

    return out


def ledges(tops, spec, ramps):
    """Ledges a block thick: the whole of the top, and what shows of corbel stones under it."""
    out = {}
    for i, (key, ends) in enumerate(ENDS.items()):
        tones, kinds = foot(SCREEN if key == 'run' else CELL, spec, spec['seed'] + 51 + i)
        for hand, order in (('l', slice(None)), ('r', slice(None, None, -1))):
            if hand in ends:
                turned = tones[:, order]
                turned[:, :spec['back'] + 1] = np.nan
                turned[-2:, :spec['back'] + 3] = np.nan

        solid = tops[key][CELL:].copy()
        solid[solid[..., 3] < 255] = 0
        out[key] = lay(paint(tones, ramps, kinds), solid)

    return out


def upper_half(strip):
    """The first eight rows of a drawing in a cell of its own, its last row in the dark of the ramp."""
    out = np.zeros((CELL, *strip.shape[1:]), np.uint8)
    out[:HALF] = strip[:HALF]

    return out
