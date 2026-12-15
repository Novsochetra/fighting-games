"""Koh Ker's autotile kits, one per material, each cut from one block painting:

    python3 at_kits.py [material ...]   writes assets/backdrops/koh-ker/autotile/kit-auto-<material>.png,
                                        and its layout (.json) and a preview in autotile-notes/

Every piece of a kit comes from the one painting (the upper tiers: the sandstone's twin painting
made lichen-dark), so a kit has one palette, one light and one stone size. Its open sides are then
drawn as a block's edges (`at_edges.py`): outlined, rimmed, rounded, the grass wrapped over.
"""
import sys

import numpy as np
from PIL import Image

from at_atlas import save
from at_block import cut_block
from at_cells import rgba
from at_colour import recoloured
from at_edged import edged, inner_filleted, look_of, risers, treads
from at_fills import inner_corners, shuffled_fills
from at_pieces import back_parts, block_parts, clean_bottoms, thin_parts
from at_source import HERE, NOTES
from at_upper import lichened, toned
from at_variety import special_fills

OUT = HERE.parents[4] / 'apps/web/games/steel-and-dust/assets/backdrops/koh-ker/autotile'
# `mat`: how many rows of grass lie under the walk line of the kit's tops
# the earth's texture is busy and its darkest colour near its cracks: its sides take a darker
# outline, two flat lit (left) or shaded (right) bands and calmed earth behind them
EARTH_EDGE = {'lit': (1.5, 1.26), 'shade': (0.5, 0.7), 'soft': (1.1, 0.88), 'calm': 3, 'outline': 0.5, 'trim': 5,
              'bare_risers': True}
STONE = {'grid': (5, 5), 'variety': True, 'mat': 6, 'lift': True}
KITS = {
    # the honey of the painted tier wall behind (tiers-wall), five plain blocks among the fills
    'sandstone': {**STONE, 'block': 'kk-auto-sandstone-block', 'ramp': ('tiers-wall', 0.7), 'plain': 5},
    # toward the Red Gate's red, a fifth less saturated
    'laterite': {**STONE, 'block': 'kk-auto-laterite-block', 'clean_bottom': True, 'mat': 5,
                 'shift': (0.035, 0.8, 0.88)},
    'summit': {**STONE, 'block': 'kk-auto-summit-block', 'fill_tone': 0.96, 'mat': 3, 'clean_bottom': True, 'blotches': True,
               'plain': 3},
    'earth': {'block': 'kk-auto-earth-block', 'grid': (3, 3), 'joints': False, 'shuffle': True, 'hang': True,
              'calm': True, 'tone': (0.9, 0.82), 'mat': 5, 'edge': EARTH_EDGE, 'odd': 'earth',
              'soften': 0.67, 'plain': 3},
    # the upper tiers: the sandstone's twin painting in the cream-grey of the painted tier the last
    # ride climbs (shaft-high), cooler and lighter than the lower tiers' honey
    'upper': {**STONE, 'block': 'kk-auto-sandstone-block-b', 'ramp': ('shaft-high', 0.85), 'plain': 4},
}


def coloured(table, palette):
    return [[rgba(cell, palette) for cell in row] for row in table]


def darkest(palette):
    return palette[int(np.argmin(palette.sum(axis=1)))]


def block_kit(spec):
    columns, rows = spec['grid']
    cut = cut_block(spec['block'], columns, rows, joints=spec.get('joints', True), calm=spec.get('calm'))
    parts = block_parts(coloured(cut['table'], cut['palette']))
    if spec.get('shuffle'):
        parts['c'] = shuffled_fills(parts, 8)
    if spec.get('variety'):
        parts['c2'] = special_fills(parts)
    if spec.get('clean_bottom'):
        parts.update(clean_bottoms(parts))

    return parts, cut['palette']


def pieces_of(spec):
    parts, _ = block_kit(spec)
    parts, outline = recoloured(parts, spec)
    look = look_of(parts, outline, spec['mat'], spec.get('edge'))
    plain = dict(parts)
    parts = edged(parts, look)
    parts.update(thin_parts(parts))
    parts.update(inner_corners(parts))
    parts.update(inner_filleted(parts, look['outline']))
    parts.update(risers(plain, look))
    parts.update(treads(plain, look))
    parts['back'] = back_parts(parts, outline[:3])
    if not spec.get('hang'):
        parts.pop('hang', None)
    if spec.get('tone'):
        parts = toned(parts, *spec['tone'])
    if spec.get('fill_tone'):
        fills = {name: parts[name] for name in ('c', 'c2') if name in parts}
        parts.update(toned(fills, spec['fill_tone'], 1.0))

    return parts


def preview(image, path, scale=4):
    picture = Image.fromarray(image, 'RGBA').resize((image.shape[1] * scale, image.shape[0] * scale), Image.NEAREST)
    ground = Image.new('RGBA', picture.size, (52, 56, 60, 255))
    ground.alpha_composite(picture)
    ground.save(path)


def build(material):
    if material == 'upper':
        # its stone already the painted tier's; only its grass goes the dry olive of the wind
        parts = lichened(pieces_of(KITS['upper']), stone=False)
    else:
        parts = pieces_of(KITS[material])
    path = OUT / f'kit-auto-{material}.png'
    image, _ = save(parts, path, f'Koh Ker {material} autotile kit, cut by at_kits.py', NOTES)
    preview(image, NOTES / f'kit-auto-{material}-x4.png')

    return parts


if __name__ == '__main__':
    OUT.mkdir(parents=True, exist_ok=True)
    NOTES.mkdir(parents=True, exist_ok=True)
    for name in sys.argv[1:] or KITS:
        build(name)
        print('kit', name)
