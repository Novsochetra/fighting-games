"""What one sees through the open bays of the Passages, out of ChatGPT's far views (`depth-1`, `depth-2`): the great
dark hall behind the wall, that the evening falls into through its roof, and at its end the pale inner temple."""
import numpy as np

from bm_new_join import joined
from bm_new_sheet import picture, saved

GAME = 'apps/web/games/steel-and-dust-2/assets/backdrops/beng-mealea'
WIDE = 384
# where each view begins on the layer, whose own first column lies this far before the zone's
LEFT, RIGHT = -150, 800
HALL, TEMPLE = 121, 330
LAP = 40


def closed(name):
    values = picture(name)

    return np.dstack([values, np.full(values.shape[:2], 255)])


def main():
    hall, temple = closed('depth-1'), closed('depth-2')
    before = hall[:, LEFT - HALL - LAP :]
    whole = joined(before, hall, HALL - LEFT + WIDE, LAP)
    whole = whole[:, : TEMPLE + WIDE // 3 - LEFT]
    whole = joined(whole, temple, TEMPLE + WIDE - LEFT, LAP)
    beyond = RIGHT - TEMPLE - WIDE

    saved(np.concatenate([whole, whole[:, -beyond:][:, ::-1]], axis=1), f'{GAME}/pass-hall.png')


if __name__ == '__main__':
    main()
