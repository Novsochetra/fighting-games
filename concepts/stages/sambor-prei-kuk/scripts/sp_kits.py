"""Cuts the ground of Sambor Prei Kuk's zones out of its paintings: for each kit the atlas (`kit-`), the wall
(`fill-`), the long runs (`top-`) and what hangs under it (`fringe-`).

    python3 sp_kits.py [zone ...]
"""
import sys

import numpy as np
from PIL import Image

import sp_art
from sp_kits_colour import calmed, onto, palette_from
from sp_kits_parts import fringe_of, parts_of
from sp_kits_sheet import atlas, mat
from sp_kits_zones import ZONES
from sp_zone_moat_lib import merged_joints
from sp_zone_ravine_teeth import teeth

FOLDER = sp_art.GAME / 'backdrops/sambor-prei-kuk'


def own_inks(spec):
    # the few colours of roots and leaves would be lost among the stones'
    leaves = [tone for leaf in spec.get('leaves', ()) for tone in leaf]

    return [*spec.get('bark', ()), *leaves, *([spec['stem']] if 'stem' in spec else [])]


def soft_shade(values, palette):
    # the shadow a coping throws is the one soft thing on a sheet
    soft = (values[..., 3] > 0) & (values[..., 3] < 255)
    shade = onto(np.dstack([values[..., :3], np.full(soft.shape, 255.0)]), palette)[..., :3]

    return soft, np.dstack([shade, values[..., 3]])


def save(values, name, palette, clean=False):
    values = values if values.shape[-1] == 4 else np.dstack([values, np.full(values.shape[:2], 255.0)])
    out = onto(np.dstack([values[..., :3], np.where(values[..., 3] >= 255, 255, 0)]), palette)
    out = calmed(out) if clean else out
    soft, shade = soft_shade(values, palette)
    out = np.where(soft[..., None], shade, out)

    Image.fromarray(out.round().astype(np.uint8), 'RGBA').save(FOLDER / f'{name}.png', optimize=True)


def cut(name):
    zone = ZONES[name]
    parts, fringe = parts_of(zone), fringe_of(zone)
    sources = [parts['fill'], parts['run'], fringe]
    palette = palette_from(sources, zone.get('colours', 32), own_inks(zone['fringe']))
    save(parts['fill'], f'fill-sp-{name}', palette, clean=True)
    save(atlas(parts), f'kit-sp-{name}', palette)
    save(mat(parts), f'top-sp-{name}', palette)
    if name == 'moat':
        merged_joints(FOLDER / 'top-sp-moat.png')

    save(fringe, f'fringe-sp-{name}', palette)
    if name == 'ravine':
        teeth()

    print(name, 'runs', parts['run'].shape[1], 'colours', len(palette))


if __name__ == '__main__':
    for asked in sys.argv[1:] or ZONES:
        cut(asked)
