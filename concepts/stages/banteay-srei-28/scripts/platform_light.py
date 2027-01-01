"""The ice-blue light in the crown of the buried machine and on the two signal masts, taken off their own paintings: how much
of each of their pixels the painter made blue. In the crown it goes out from the middle to both sides, over and over; on the
masts it breathes.

    fx/plat-crown-light-0.png ... -7.png, fx/plat-mast-light-0.png ... -3.png, fx/plat-mast-low-light-0.png ... -3.png

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python platform_light.py
"""
import numpy as np
from PIL import Image

from court_light import ENOUGH, ICE, NEAR, ROUND, STRENGTHS, blue_of
from platform_pieces import MACHINES, PLATFORM
from sd_art import BACKDROPS, cleared, grown, pieces, trimmed
from way_pieces import no_plum

STEPS, LOW, HIGH, BEAT = 8, 70, 255, 34
# the crown's rows from here on stand behind the stones of the floor
FLOOR_ROW = 43


def lit_of(name):
    """its lit pixels, as platform_pieces.py cuts and trims it"""
    file, box, scale = MACHINES[name]
    cut = no_plum(cleared(Image.open(PLATFORM / f'{file}.png')).crop(box))
    whole = trimmed(max(pieces(cut), key=lambda part: part.width * part.height))
    size = round(whole.width * scale), round(whole.height * scale)
    share = Image.fromarray((blue_of(whole) * 255).astype(np.uint8)).resize(size, Image.Resampling.BOX)
    solid = np.asarray(whole.getchannel('A').resize(size, Image.Resampling.BOX)) > 127

    return (np.asarray(share) / 255 > ENOUGH) & solid


def saved(lit, strengths, name):
    """`strengths`: how strong each column is"""
    light = np.zeros((*lit.shape, 4), np.uint8)
    around = grown(lit, 1) & ~lit
    for x, strength in enumerate(strengths):
        light[around[:, x], x] = (*NEAR, round(strength * ROUND))
        light[lit[:, x], x] = (*ICE, round(strength))
    Image.fromarray(light).save(BACKDROPS / f'fx/plat-{name}.png', optimize=True)


def beat(width, step):
    """four steps of it, as hard as the pixels it lies on"""
    at = step * (width / 2 + BEAT) / STEPS
    away = np.abs(np.abs(np.arange(width) - width / 2) - at)

    return [round((LOW + (HIGH - LOW) * max(0.0, 1 - one / BEAT)) / 62) * 62 for one in away]


if __name__ == '__main__':
    crown = lit_of('crown')
    crown[FLOOR_ROW:] = False
    for step in range(STEPS):
        saved(crown, beat(crown.shape[1], step), f'crown-light-{step}')
    for name in ('mast', 'mast-low'):
        lit = lit_of(name)
        for step, strength in enumerate(STRENGTHS):
            saved(lit, [strength] * lit.shape[1], f'{name}-light-{step}')
        print(name, lit.shape[::-1], int(lit.sum()), 'lit pixels')
    print('crown', crown.shape[::-1], int(crown.sum()), 'lit pixels')
