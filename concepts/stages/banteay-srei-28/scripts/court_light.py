"""The ice-blue light in the lion keeper's eyes and cracks, taken off his own painting: how much of each of his pixels the
painter made blue. Four strengths of it, so it breathes, each with a faint step of light round it.

    fx/court-lion-light-0.png ... -3.png

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python court_light.py
"""
import numpy as np
from PIL import Image

from court_pieces import COURT, LION, largest_of
from sd_art import BACKDROPS, cleared, grown, pieces, trimmed
from way_pieces import no_plum

ICE = (200, 244, 255)
NEAR = (96, 190, 220)
STRENGTHS = (150, 185, 220, 255)
ROUND = 0.3
# the share of a pixel that has to be painted blue
ENOUGH = 0.16


def blue_of(picture):
    red, green, blue = (np.asarray(picture.convert('RGB')).astype(int)[..., i] for i in range(3))

    return (blue > red + 30) & (green > red + 15) & (blue > 120)


if __name__ == '__main__':
    file, box, scale, tone = LION
    painting = Image.open(COURT / f'{file}.png')
    size = largest_of(painting, box, scale, tone)[1]

    cut = no_plum(cleared(painting).crop(box))
    whole = trimmed(max(pieces(cut), key=lambda part: part.width * part.height))
    share = Image.fromarray((blue_of(whole) * 255).astype(np.uint8)).resize(size, Image.Resampling.BOX)
    lit = np.asarray(share) / 255 > ENOUGH
    around = grown(lit, 1) & ~lit

    for i, strength in enumerate(STRENGTHS):
        light = np.zeros((*lit.shape, 4), np.uint8)
        light[around] = (*NEAR, round(strength * ROUND))
        light[lit] = (*ICE, strength)
        Image.fromarray(light).save(BACKDROPS / f'fx/court-lion-light-{i}.png', optimize=True)
    print(size, int(lit.sum()), 'lit pixels')
