"""Banteay Chhmar's three shaded tile kits, `bc-gallery`, `bc-yard` and `bc-heart`: `kit-` (the autotile
atlas), `mat-` (its long runs), `fill-` (the wall, laid in the world), `fringe-` (what hangs under every
underside) and `ends-` (its open ends), and the painted walls at the back of their hollows, `bc-gallery-back` and the others.

Drawn stone by stone in the colours and the manner of the paintings `tile-gallery-*`, `tile-yard-*` and
`tile-heap-*`, never in their even grid. Every number is seeded, so a run gives the same pictures again.

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python bc_kits_shade.py [gallery yard heart backs]
"""
import importlib
import sys

from PIL import Image

from bc_art import save
from bc_kit_shade_ends import cropped, ends
from bc_kit_shade_matter import on_ramps
from bc_kit_shade_sheet import atlas, mat


def spandrel(fill, strip):
    """The stone over an arch's curve: the wall's own, in the shade of what stands over it."""
    out = fill[96:96 + len(strip)].copy()
    out[..., :3] = (out[..., :3] * (0.62, 0.7, 0.74)).round()

    return out


def build(name):
    module = importlib.import_module(f'bc_kit_shade_{name}')
    kit = module.kit()
    strip, layers = cropped(kit['fringe'])
    hung = ends(layers, module.STONE[0][0], spandrel(kit['fill'], strip))
    pictures = dict(kit=atlas(kit), mat=mat(kit), fill=kit['fill'], fringe=strip, ends=hung)
    for part, picture in pictures.items():
        save(Image.fromarray(on_ramps(picture, module.RAMPS)), f'{part}-bc-{name}.png')


def backs():
    from bc_kit_shade_backs import gallery
    from bc_kit_shade_given import heart, yard

    for name, wall in dict(gallery=gallery, yard=yard, heart=heart).items():
        save(Image.fromarray(wall()), f'bc-{name}-back.png')


if __name__ == '__main__':
    for one in sys.argv[1:] or ('gallery', 'yard', 'heart', 'backs'):
        backs() if one == 'backs' else build(one)
        print(one, 'done', flush=True)
