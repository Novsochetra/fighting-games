"""The sixteen things a raider can hide behind (`dress/hide-*.png`), each over 30 x 36 px, solid to the
ground, on its shadow (`sink: 3`). The door frame and the root-bound mass take the new
paintings once they are there.

    python3 sp_covers.py [--look]
"""
import numpy as np
from PIL import Image
from scipy import ndimage

import sp_art as art
from sp_dress_kit import ZONES, clean, cut, dice, folded, grounded, main, piece, sized, toned, trimmed
from sp_roots import FIG_ROOT, strand
from sp_zone_forest_cloth import unruled
from sp_zone_moat_covers import fallen_doorframe
from sp_zone_moat_stacks import laid as stacks
from sp_zone_ravine_sledge import sledge
from sp_zone_ravine_stones import boulders

ZONE = {'cart': 'fo', 'mound': 'fo', 'log': 'fo', 'bricks': 'fo', 'doorframe': 'mo', 'blocks': 'mo',
        'sorting': 'ra', 'rootmass': 'fi', 'pinnacle': 'fi', 'spoil': 'fi',
        'baskets': 'di', 'lintels': 'di', 'barrel': 'di'}

PLAIN = {
    'cart': ('sp-hide-cart', (99, 129, 1287, 698), dict(height=44)),
    # clay, not the painting's red: it was the loudest thing on its screen
    'mound': ('sp-hide-forest', (23, 160, 434, 596), dict(height=46, sat=0.5, light=0.9, wash=((150, 112, 82), 0.3))),
    'log': ('sp-hide-forest', (446, 286, 923, 596), dict(height=40)),
    'bricks': ('sp-hide-forest-r2', (915, 243, 1335, 576), dict(height=42)),
    'sorting': ('sp-hide-ravine-r2b', (506, 171, 888, 592), dict(height=52, whole=True)),
    'pinnacle': ('sp-ride-passing-r2', (451, 284, 758, 579), dict(height=46)),
    'spoil': ('sp-hide-fig-r2b', (881, 309, 1344, 609), dict(height=42)),
    'lintels': ('sp-hide-dig', (50, 150, 440, 700), dict(height=44)),
    'barrel': ('sp-hide-dig-r2b', (1039, 239, 1317, 528), dict(height=40)),
}


def painted(name):
    return any((folder / f'{name}_00001_.png').exists() for folder in art.FOLDERS)


def small(image, zone, **size):
    air = ZONES[zone]

    return folded(clean(sized(toned(image, air['sat'], air['light'], air['air'], air['share']), **size)))


BRICK = [(198, 112, 72), (170, 90, 60), (138, 70, 52), (104, 56, 48)]
JOINT = (58, 46, 48)


def packed(size, name):
    # broken bricks thrown into an opening: courses that slip, a dark hollow left under its top
    width, height = size
    rng = dice(name)
    values = np.zeros((height, width, 4), np.uint8)
    values[...] = (*JOINT, 255)
    for row, top in enumerate(range(height - 4, -5, -5)):
        x = -int(rng.integers(0, 6))
        while x < width:
            long, drop, tone = int(rng.integers(5, 10)), int(rng.integers(-1, 2)), int(rng.integers(0, 3))
            for y in range(max(0, top + drop), min(height, top + drop + 4)):
                for column in range(max(0, x), min(width, x + long)):
                    edge = y == top + drop or column == x
                    values[y, column] = (*BRICK[max(0, tone - (1 if edge else 0)) if y < top + drop + 3 else tone + 1], 255)

            x += long + 1

    for x in range(width):
        deep = 2 + int(rng.integers(0, 3)) + (2 if x % 11 < 4 else 0)
        values[:deep, x] = (34, 38, 44, 255)

    return Image.fromarray(values, 'RGBA')


def opening(image):
    # what is clear inside a frame and not joined to the outside
    clear = np.asarray(image)[..., 3] == 0
    labels, count = ndimage.label(clear)
    rim = set(np.unique(np.concatenate([labels[0], labels[-1], labels[:, 0], labels[:, -1]])))
    inner = max((label for label in range(1, count + 1) if label not in rim), key=lambda label: (labels == label).sum())

    return labels == inner


def doorframe():
    # until its painting is there: the frame on its side, its lintel to the light, packed with brick
    frame = cut('sp-fig-mid-r2b', (404, 318, 688, 672), whole=True, leaves=False).rotate(90, expand=True)
    frame = small(frame, 'mo', height=42)
    hole = opening(frame)
    ys, xs = np.nonzero(hole)
    values = np.asarray(frame).copy()
    fill = np.asarray(packed((int(np.ptp(xs)) + 1, int(np.ptp(ys)) + 1), 'doorframe'))
    values[hole] = fill[ys - ys.min(), xs - xs.min()]

    return small(Image.fromarray(values, 'RGBA'), 'mo')


def rootmass():
    # until its painting is there: a brick heap held by the fig's roots, wrapped over it like straps
    rubble = sized(cut('sp-hide-fig', (23, 326, 418, 548), whole=True), height=41)
    values = np.asarray(rubble).copy()
    over = np.zeros_like(values)
    rng = dice('rootmass')
    for x, bias, thick in ((0.6, -0.55, 5), (0.62, -0.2, 6), (0.66, 0.16, 5), (0.68, 0.5, 4), (0.58, -0.85, 3)):
        strand(over, rng, rubble.width * x, 1, 40, thick, FIG_ROOT, 0.85, 0.05, bias)

    solid = (over[..., 3] > 0) & (values[..., 3] > 0)
    values[solid] = over[solid]

    return small(Image.fromarray(values, 'RGBA'), 'fi')


def baskets():
    # one basket on two, out of the painted wall of them
    sheet = cut('sp-hide-dig-r2b', (410, 306, 996, 525), whole=True)
    pixel = 586 / sheet.width
    middle = round((416 - 306) / pixel)
    values = np.asarray(sheet).copy()
    values[:middle, :round(68 / pixel)] = 0
    values[:middle, round(224 / pixel):] = 0
    values[middle:, round(292 / pixel):] = 0

    return small(trimmed(Image.fromarray(values, 'RGBA')), 'di', height=42)


def blocks():
    pale = cut('sp-hide-moat-r2', (95, 40, 385, 736), whole=True)
    red = cut('sp-hide-moat-r2', (967, 39, 1273, 737), whole=True)
    out = Image.new('RGBA', (pale.width + red.width + 2, pale.height))
    out.alpha_composite(red.crop((0, red.height // 3, red.width, red.height)), (pale.width + 2, pale.height - red.height + red.height // 3))
    out.alpha_composite(pale)

    return small(out, 'mo', height=44)


STAND_INS = {'doorframe': doorframe, 'rootmass': rootmass}
NEW = {name: f'sp-hide-{name}' for name in STAND_INS}
NEW_HEIGHT = {'doorframe': 40, 'rootmass': 42}
# the door frame's painted brick fill is the loudest orange of the moat: down to the laterite's clay
NEW_TONE = {'doorframe': dict(sat=0.52, light=0.9)}
# the moat's is recomposed from its painting, fallen
MOAT_MADE = {'doorframe': fallen_doorframe}


def build():
    out = {name: piece(sheet, box, ZONE[name], **size) for name, (sheet, box, size) in PLAIN.items()}
    out['baskets'], out['blocks'] = baskets(), blocks()
    for name, stand_in in STAND_INS.items():
        if painted(NEW[name]) and name in MOAT_MADE:
            out[name] = MOAT_MADE[name]()
        elif painted(NEW[name]):
            out[name] = piece(NEW[name], None, ZONE[name], height=NEW_HEIGHT[name], **NEW_TONE.get(name, {}))
        else:
            out[name] = stand_in()

    stood = {f'hide-{name}': grounded(image, ZONE[name], name, thick=1.2) for name, image in sorted(out.items())}
    stood['hide-bricks'] = unruled(stood['hide-bricks'])

    drawn = {name: one for name, one in stacks().items() if name.startswith('hide-')}

    return {**stood, **drawn, 'hide-boulders': boulders(), 'hide-sledge': sledge()}


if __name__ == '__main__':
    main(build, 'covers')
