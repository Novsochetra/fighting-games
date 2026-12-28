"""What the shaded kits have in common along their tops, ledges and treads, and `kit_of`, which makes a
whole kit from its stone (`spec`, `ramps`), its walked top and what hangs under it."""
import numpy as np

from bc_kit_shade_edges import CELL, HALF, art_of, ended, foot, hem, inner_stone, kissed, nook, quoins, side_veil, under_veil
from bc_kit_shade_matter import lay

WIDE = 768
ENDS = dict(run='', left='l', right='r', one='lr')
END_CUTS = dict(tl=(16,), tr=(9, 7))
# how far a foot's open end is cut back on each of its rows, so its corner is worn round
FOOT_END = (1, 1, 2, 1, 1, 2, 1, 1, 1, 2, 2, 2, 3, 4, 6, 9)


def cast(art, shade, alphas=(130, 84, 44)):
    """The soft dark a slab or a mat throws on the wall under it."""
    out = art.copy()
    solid = art[..., 3] == 255
    for step, alpha in enumerate(alphas, 1):
        below = np.zeros_like(solid)
        below[CELL + step:] = solid[CELL:-step]
        out[below & (out[..., 3] == 0)] = (*shade, alpha)

    return out


def solid_only(art):
    out = art.copy()
    out[out[..., 3] < 255] = 0

    return out


def rounded_foot(tones, ends):
    return ended(tones, ends, FOOT_END) if ends else tones


def feet_of(spec, ramps, shade):
    out = {}
    for i, (key, ends) in enumerate(ENDS.items()):
        if not ends:
            art = art_of((hem(WIDE, spec, spec['seed'] + 21), 0), ramps)
            out[key] = lay(np.concatenate([under_veil(shade)] * (WIDE // CELL), 1), art)
            continue

        tones, kinds = foot(CELL, spec, spec['seed'] + 21 + i, (8, 9), (HALF, HALF + 1))
        out[key] = art_of((outlined(rounded_foot(tones, ends), spec, ends), kinds), ramps)

    return out


def outlined(tones, spec, ends):
    """A dark line where an end was cut open to the air."""
    out, solid = tones.copy(), ~np.isnan(tones)
    for hand, step in (('l', 1), ('r', -1)):
        if hand in ends:
            edge = solid & ~np.roll(solid, step, 1)
            edge[:, slice(HALF, None) if hand == 'l' else slice(0, HALF)] = False
            out[edge] = spec['outline']

    return out


def sides_of(spec, ramps, shade):
    out = {}
    for i, which in enumerate('lr'):
        art = art_of(quoins(spec, which, spec['seed'] + 1 + i), ramps)
        shades = np.concatenate([side_veil(which, shade, spec['glow'])] * (len(art) // CELL))
        out[which] = lay(shades, art)

    return out


def ends_of(spec, ramps, shade):
    return {name: lay(side_veil(name[1], shade, spec['glow']), art_of(quoins(spec, name[1], spec['seed'] + 11 + i, (cut,)), ramps))
            for i, (name, cut) in enumerate(END_CUTS.items())}


def tuck(at, run):
    """The lower ground's top goes two or three pixels in under the wall it meets."""
    out = np.zeros_like(run)
    columns = np.arange(CELL) if at[1] == 'L' else CELL - 1 - np.arange(CELL)
    keep = columns[None] < np.where(np.arange(CELL) < 6, 3, 2)[:, None]
    out[keep] = run[keep]

    return out


def inner_of(spec, ramps, shade, run):
    out = {}
    for i, at in enumerate(('TL', 'TR', 'BL', 'BR')):
        art = solid_only(tuck(at, run)) if at[0] == 'T' else art_of(inner_stone(spec, at, spec['seed'] + 31 + i), ramps)
        out[at] = lay(nook(at, shade), art)

    return out


def ledges_of(tops, spec, ramps):
    """Ledges a block thick: the whole of the top, and what shows of the stones under it."""
    out = {}
    for i, (key, ends) in enumerate(ENDS.items()):
        tones, kinds = foot(CELL if ends else WIDE, spec, spec['seed'] + 51 + i, (7, 10))
        tones = kissed(outlined(rounded_foot(tones, ends), spec, ends), spec['base'] - 0.4, spec['seed'] + 61 + i)
        out[key] = lay(art_of((tones, kinds), ramps), solid_only(tops[key][CELL:]))

    return out


def kit_of(spec, ramps, shade, tops):
    run = tops['run'][CELL:, CELL * 5:CELL * 6]

    return dict(tops=tops, sides=sides_of(spec, ramps, shade), ends=ends_of(spec, ramps, shade), feet=feet_of(spec, ramps, shade),
                inner=inner_of(spec, ramps, shade, run), ledges=ledges_of(tops, spec, ramps))
