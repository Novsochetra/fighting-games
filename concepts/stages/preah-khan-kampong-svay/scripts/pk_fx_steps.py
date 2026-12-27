"""What the beasts of the ride over the dry lake throw on its crust with the sun ahead of them, a pixel to a world pixel
(assets/sprites/fx): `pkBullShade` and `pkCartShade`, each on the open bed and then on a laid road, whose top is a row deep: over
its face there is nothing for a shadow to lie on. The dust under their feet is `pk_dust_painted.py`'s.

    ~/flux3-env/bin/python concepts/stages/preah-khan-kampong-svay/scripts/pk_fx_steps.py
"""
import numpy as np
from PIL import Image

from pk_strip import strip

# laid over the ground as a multiplied tone: sand in the shade at sundown, a warm brown
SHADE = (184, 156, 130, 255)
# how far from its ends a row begins to come apart into short runs, px
FRAYS = 9


def shade(width, rows, seed):
    """Spans on the ground, (from, to), row under row, whose ends come apart as the shade of a thing in dust does. The light comes through
    between the legs on the rows that lie nearest, and the lowest break up into lobes: over a wall's edge a straight lower
    side would read as a bar across its face."""
    rng = np.random.default_rng(seed)
    out = np.zeros((len(rows), width, 4), np.uint8)
    for y, spans in enumerate(rows):
        for left, right in spans:
            columns = np.arange(left, right)
            whole = np.minimum(columns - left, right - 1 - columns) / FRAYS
            out[y, columns[whole + 0.12 > np.repeat(rng.random(width), 2)[columns]]] = SHADE

    return Image.fromarray(out, 'RGBA')


BULL_SHADE = [
    [(8, 36), (40, 74), (78, 116)],
    [(4, 38), (38, 76), (76, 118)],
    [(0, 64), (56, 120)],
    [(6, 50), (60, 110)],
    [(12, 40), (70, 100)],
    [(20, 34), (76, 90)],
]
CART_SHADE = [
    [(6, 74), (78, 96), (100, 118)],
    [(2, 76), (76, 114)],
    [(4, 46), (54, 106)],
    [(10, 36), (66, 92)],
    [(16, 30), (72, 84)],
]


# the top of the road, and under it no more than what the feet let fall over its edge
BULL_ON_ROAD = [BULL_SHADE[0], [(6, 38), (80, 116)], [(14, 26), (92, 104)]]
CART_ON_ROAD = [CART_SHADE[0], [(8, 40), (82, 112)], [(18, 28)]]


def on_both(bed, road, seed):
    empty = [[]] * (len(bed) - len(road))

    return [shade(124, bed, seed), shade(124, road + empty, seed + 1)]


def main():
    strip('pkBullShade', on_both(BULL_SHADE, BULL_ON_ROAD, 2))
    strip('pkCartShade', on_both(CART_SHADE, CART_ON_ROAD, 6))


if __name__ == '__main__':
    main()
