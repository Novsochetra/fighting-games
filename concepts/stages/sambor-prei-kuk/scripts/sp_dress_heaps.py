"""The heaps of fallen brick on the ground (`dress/<name>.png`), cut from the paintings on their own pixels, each of
other cuts, so that no two on the road are alike.

    python3 sp_dress_heaps.py [--look]
"""
from PIL import Image

from sp_dress_kit import grounded, main, piece

RUST = ((158, 112, 76), 0.24)
LOW = dict(light=0.84, wash=RUST)

# (sheet, its box, how it is toned, columns from the heap's left end), the last one in front
HEAPS = {
    # a scrap of wall that came down whole, a carved brick against it
    'fi-bricks': [
        ('sp-dig-props', (1050, 640, 1368, 768), dict(light=0.8, wash=RUST, crop=(0, 0, 0, 2)), 0),
        ('sp-tile-fig-dress', (821, 169, 1094, 384), dict(crop=(0, 0, 0, 2)), 26),
    ],
    'di-bricks': [('sp-tile-moat-dress', (1094, 154, 1368, 353), dict(sat=0.62, crop=(0, 0, 0, 3), **LOW), 0)],
    'ra-bricks': [
        ('sp-ravine-front', (847, 470, 972, 672), dict(light=0.92), 0),
        ('sp-tile-ravine-dress', (890, 154, 1094, 384), dict(sat=0.6, light=0.95, wash=RUST), 20),
    ],
    'te-bricks': [
        ('sp-tile-terrace-dress', (876, 169, 1135, 360), dict(crop=(0, 0, 0, 1), **LOW), 14),
        ('sp-tile-moat-dress', (980, 538, 1135, 730), dict(crop=(0, 0, 0, 2), **LOW), 0),
    ],
    'mo-heap': [
        ('sp-tile-dig-dress', (711, 169, 958, 399), dict(light=1.05, wash=((160, 104, 70), 0.3), crop=(2, 7, 0, 1)), 23),
        ('sp-tile-moat-dress-r2', (740, 461, 930, 660), dict(sat=0.55, light=1.05, wash=((178, 122, 82), 0.32)), 0),
    ],
}


def heap(name):
    zone = name[:2]
    cuts = [(piece(sheet, box, zone, leaves=False, **tone), x) for sheet, box, tone, x in HEAPS[name]]
    size = max(x + cut.width for cut, x in cuts), max(cut.height for cut, _ in cuts)
    out = Image.new('RGBA', size)
    for cut, x in cuts:
        out.alpha_composite(cut, (x, size[1] - cut.height))

    return grounded(out, zone, name)


def build():
    return {name: heap(name) for name in HEAPS}


if __name__ == '__main__':
    main(build, 'dress-heaps')
