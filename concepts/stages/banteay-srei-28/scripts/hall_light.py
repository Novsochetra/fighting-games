"""The ice-blue light in the buried machine, taken off its own painting: how much of each of its pixels the painter made blue.
Eight pictures of it, a beat of light going up through it like a slow pulse, each with a faint step of light round it.

    fx/hall-machine-light-0.png ... -7.png

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python hall_light.py
"""
import numpy as np
from PIL import Image

from court_light import ENOUGH, ICE, NEAR, ROUND, blue_of
from hall_pieces import machine
from sd_art import BACKDROPS, grown

STEPS = 8
LOW, HIGH = 70, 255
# rows of the picture the beat is long
BEAT = 46
# the stones its cables run into have a pale blue rim that gives no light
BODY = (70, 142)


def strength(row, step, height):
    """brightest where the beat is, going up and coming round again from under the foot"""
    way = height + BEAT * 2
    at = height + BEAT - step * way / STEPS

    return LOW + (HIGH - LOW) * max(0.0, 1 - abs(row - at) / BEAT)


if __name__ == '__main__':
    painting, size = machine()
    share = Image.fromarray((blue_of(painting) * 255).astype(np.uint8)).resize(size, Image.Resampling.BOX)
    solid = np.asarray(painting.getchannel('A').resize(size, Image.Resampling.BOX)) > 127
    lit = (np.asarray(share) / 255 > ENOUGH) & solid
    lit[:, : BODY[0]] = lit[:, BODY[1] :] = False
    around = grown(lit, 1) & ~lit

    for step in range(STEPS):
        light = np.zeros((*lit.shape, 4), np.uint8)
        for row in range(lit.shape[0]):
            # four steps of it, as hard as the pixels it lies on
            strong = round(strength(row, step, lit.shape[0]) / 62) * 62
            light[row][around[row]] = (*NEAR, round(strong * ROUND))
            light[row][lit[row]] = (*ICE, strong)
        Image.fromarray(light).save(BACKDROPS / f'fx/hall-machine-light-{step}.png', optimize=True)
    print(size, int(lit.sum()), 'lit pixels')
