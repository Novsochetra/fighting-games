"""The rubble nearest the eye in the Dig and the Gallery, and the hole he fell in through:

dig-front-low      1180 x 64, laid at offsetY 152: clumps of the zone's own stones, earth and ferns at
                   the screen's lower corners, a cool blue-teal body, their upper left caught by the
                   lamps, kept clear of the pool's water
gallery-front-low   384 x 64, the Gallery's two corners
dig-hole            180 x 64, the roof's broken rim over the landing heap (sp_zone_dig_hole.py)

Run after sp_zone_dig_pieces.py: python3 sp_zone_dig_front.py [dig gallery hole]
"""

import os
import sys

import numpy as np
from PIL import Image

from sp_zone_dig_draw import lay
from sp_zone_dig_hole import hole

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.join(HERE, '../../../../apps/web/games/steel-and-dust-2/assets/backdrops/sambor-prei-kuk')
HEIGHT = 64

# the shade's ramp, dark to light, and the lamp's warmth and the day's cool on the edges
BODY = np.array([(10, 16, 22), (16, 26, 34), (24, 38, 46), (36, 54, 60), (54, 74, 76)], float)
LEAF = np.array([(14, 22, 18), (26, 40, 28), (44, 60, 36), (70, 84, 48)], float)
WARM = [(136, 92, 60), (76, 60, 52)]
COOL = (52, 80, 88)

# each clump: its left edge, then pieces as (name, dx, sink) laid left to right, back to front; `sink` is how far
# the piece's foot goes under the screen's foot. None stands between 264 - 0.3 x the camera and 510, where the pool
# lies under it, nor between 150 and 250 or 850 and 955, where the lit water in the two drains does
DIG_CLUMPS = [
    (-24, [('ra-boulder', 0, 14), ('di-bricks', 44, 6), ('fo-fern', 66, 6)]),
    (104, [('dig-loose', 0, 9)]),
    (520, [('fo-log', 0, 10), ('di-basket', 44, 5), ('wall-fern-b', 64, 4)]),
    (664, [('ra-rock', 0, 10), ('fi-bricks', 30, 16)]),
    (776, [('hide-boulders', 0, 16), ('fi-fern', 40, 8)]),
    (1080, [('fi-bricks', 0, 12), ('fo-fern', 50, 6)]),
]

GALLERY_CLUMPS = [
    (-12, [('ra-rock', 0, 8), ('fo-fern', 30, 8)]),
    (330, [('ra-rock', 0, 8), ('fi-bricks', 24, 16), ('fo-fern', 48, 6)]),
]


def piece(name):
    return np.asarray(Image.open(os.path.join(ART, 'dress', f'{name}.png')).convert('RGBA')).astype(float)


def toned(values):
    """Each piece in the shade's own ramp by its own light, so its form stays; leaves in a dark olive."""
    rgb, solid = values[..., :3], values[..., 3] > 96
    light = rgb @ np.array([0.3, 0.59, 0.11])
    green = (rgb[..., 1] > rgb[..., 0] + 6) & (rgb[..., 1] > rgb[..., 2] + 6)
    out = np.zeros_like(values)

    # a dark stone keeps its planes too: its own lightest is where the ramp ends
    lightest = np.clip(np.percentile(light[solid], 96) * 1.1, 90, 200)
    body = np.clip((light / lightest * len(BODY)).astype(int), 0, len(BODY) - 1)
    leaf = np.clip((light / 180 * len(LEAF)).astype(int), 0, len(LEAF) - 1)
    out[..., :3] = np.where(green[..., None], LEAF[leaf], BODY[body])
    out[..., 3] = np.where(solid, 255, 0)

    return out


def chipped(values, random):
    """No stone's outline runs on: a bite out of it here and there, its raw break a tone paler than its face."""
    out = values.copy()
    solid = values[..., 3] > 0
    height, width = solid.shape
    for x in range(int(random.integers(2, 7)), width - 4, 7):
        rows = np.flatnonzero(solid[:, x])
        if not len(rows) or random.random() < 0.35 or rows[0] > height - 8:
            continue

        deep, wide = int(random.integers(1, 4)), int(random.integers(2, 5))
        for i in range(wide):
            column = np.flatnonzero(solid[:, min(x + i, width - 1)])
            if len(column):
                foot = column[0] + max(1, deep - abs(i - wide // 2))
                out[column[0]:foot, min(x + i, width - 1), 3] = 0
                out[foot:foot + 2, min(x + i, width - 1), :3] = BODY[4 if i < wide // 2 else 1]

    return out


def rimmed(values, random):
    """The lamp along its upper edges, in runs, never all the way round; the cool of the day along its left ones."""
    solid = values[..., 3] > 0
    open_above = solid & ~np.pad(solid, ((1, 0), (0, 0)))[:-1]
    second = solid & ~np.pad(solid, ((2, 0), (0, 0)))[:-2] & ~open_above
    open_left = solid & ~np.pad(solid, ((0, 0), (1, 0)))[:, :-1] & ~open_above

    caught = np.repeat(random.random(values.shape[1] // 3 + 1) < 0.78, 3)[:values.shape[1]]
    out = values.copy()
    out[open_left, :3] = COOL
    out[second & caught, :3] = WARM[1]
    out[open_above, :3] = np.where(caught[None, :, None], WARM[0], WARM[1])[0][np.nonzero(open_above)[1]]

    return out


def compose(width, clumps):
    random = np.random.default_rng(19)
    margin = 80
    canvas = np.zeros((HEIGHT + margin, width + 2 * margin, 4))
    for left, pieces in clumps:
        for name, dx, sink in pieces:
            image = toned(piece(name))
            # a rim on every leaf of a fern is only noise
            image = image if 'fern' in name else rimmed(chipped(image, random), random)
            lay(canvas, image, (HEIGHT - image.shape[0] + sink, margin + left + dx))

    return canvas[:HEIGHT, margin:margin + width]


def save(values, name):
    path = os.path.join(ART, f'{name}.png')
    Image.fromarray(np.clip(values, 0, 255).round().astype(np.uint8), 'RGBA').save(path, optimize=True)
    print(name, values.shape[1], 'x', values.shape[0])


MAKERS = {
    'dig': lambda: save(compose(1180, DIG_CLUMPS), 'dig-front-low'),
    'gallery': lambda: save(compose(384, GALLERY_CLUMPS), 'gallery-front-low'),
    'hole': lambda: save(hole(np.random.default_rng(31)), 'dig-hole'),
}


if __name__ == '__main__':
    for name in sys.argv[1:] or MAKERS:
        MAKERS[name]()
