"""What flies out of the Garuda Court's storm where somebody breaks out of it (`fx/storm-burst-0` to `-5` and `fx/storm-burst-b-0` to `-5`):
two loose tongues of the painted storm of `court-more-2`. Each comes out of the dust by whole pixels, then goes tone by tone, its shade
first and the light on its edge last.

    ~/flux3-env/bin/python pk_court_painted_storm_burst.py
"""
import numpy as np
from PIL import Image

from pk_court_painted_storm import RIGHT, billows
from pk_court_painted_storm_bank import FX, moved, without_hairs
from pk_wall_painted_cut import LUMA, solid

SIZE = (88, 54)
# each: the box of the tongue in the storm, and the billow it is of; and where it comes to
TONGUES = {'storm-burst': ((222 - 205, 118 - 8, 268 - 205, 140 - 8), 2, (14, 20)),
           'storm-burst-b': ((213 - 205, 80 - 8, 262 - 205, 104 - 8), 1, (12, 16))}
# picture by picture: how far it still has to come, and the light a pixel needs to be there yet
COMES, NEEDS = (26, 14, 6, 2, 0, -2), (0, 0, 0, 105, 125, 150)
# toward its root it is torn off the storm along its own tones: over so many columns, so much more light for each
ROOT, TORN = 26, 4


def picture(box, one, place, turn):
    art, number = billows(RIGHT)
    x0, y0, x1, y1 = box
    part = np.where((number == one)[..., None], art, 0)[y0:y1, x0:x1]
    torn = np.maximum(np.arange(x1 - x0) - (x1 - x0 - ROOT), 0) * TORN + 40
    part = np.where((part[..., :3] @ LUMA >= np.maximum(torn, NEEDS[turn]))[..., None], part, 0)

    return without_hairs(moved(part, (place[0] + COMES[turn], place[1]), SIZE))


if __name__ == '__main__':
    for name, (box, one, place) in TONGUES.items():
        for turn in range(len(COMES)):
            art = picture(box, one, place, turn).round().astype(np.uint8)
            art[~solid(art)] = 0
            Image.fromarray(art).save(FX / f'{name}-{turn}.png', optimize=True)
