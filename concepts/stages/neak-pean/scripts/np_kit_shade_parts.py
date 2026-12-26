"""A shaded kit's edges from one description of its stone, so the wall, its sides, its undersides and
its corners are the same matter in the same light."""
from np_kit_shade_atlas import CELL, SCREEN
from np_kit_shade_edges import corner_stone, foot, nook, quoins, side_veil, under_veil
from np_kit_shade_matter import lay, paint

import numpy as np

ENDS = dict(tl=(16,), tr=(9, 7), bl=(8, 8), br=(8, 8))


def sides_of(spec, ramps, shade):
    out = {}
    for i, which in enumerate('lr'):
        art = paint(*recut(quoins(spec, which, spec['seed'] + 1 + i), ramps))
        shades = np.concatenate([side_veil(which, shade, spec['glow'])] * (len(art) // CELL))
        out[which] = lay(shades, art)

    return out


def recut(drawing, ramps):
    tones, kinds = drawing

    return tones, ramps, kinds


def ends_of(spec, ramps, shade):
    """The stones a corner stands on: one long quoin under a top's end, two short ones at a foot."""
    out = {}
    for i, (name, cut) in enumerate(ENDS.items()):
        art = paint(*recut(quoins(spec, name[1], spec['seed'] + 11 + i, (cut,)), ramps))
        out[name] = lay(side_veil(name[1], shade, spec['glow']), art)

    return out


def feet_of(spec, ramps, shade):
    out = {}
    for i, (key, width) in enumerate((('run', SCREEN), ('left', CELL), ('right', CELL))):
        dark = np.concatenate([under_veil(shade)] * (width // CELL), 1)
        out[key] = lay(dark, paint(*recut(foot(width, spec, spec['seed'] + 21 + i), ramps)))

    return out


def inner_of(spec, ramps, shade, tucks):
    """Inside corners: the dark of the nook, and the end of the top or the stone that runs into it."""
    out = {}
    for i, at in enumerate(('TL', 'TR', 'BL', 'BR')):
        art = tucks[at] if at[0] == 'T' else paint(*recut(corner_stone(spec, at, spec['seed'] + 31 + i), ramps))
        out[at] = lay(nook(at, shade), art)

    return out


def stone_kit(spec, ramps, shade, tops, tucks):
    return dict(
        tops=tops, sides=sides_of(spec, ramps, shade), ends=ends_of(spec, ramps, shade),
        feet=feet_of(spec, ramps, shade), inner=inner_of(spec, ramps, shade, tucks),
    )
