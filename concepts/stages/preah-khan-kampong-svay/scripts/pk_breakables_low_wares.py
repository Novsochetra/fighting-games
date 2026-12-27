"""The two low wares that stand before the great face on the lake's landing, where a jar or a crate would hide it, whole and broken: a
bowl of rice, the food of the road (`pk_breakables_rice.py`), and two small pots. The pots are the front one of `gal-landing-parts`,
every third pixel, and the one beside the shrine, every second. They are the cells after those of `pk_wall_painted_goods.py` on the
sheet; run this again after that script.

    ~/flux3-env/bin/python pk_breakables_low_wares.py
"""
import numpy as np
from PIL import Image

from pk_breakables_rice import broken_bowl, whole_bowl
from pk_sheet import picture_of
from pk_wall_painted_cut import keyed
from pk_wall_painted_goods import SHEET, cell, pot, standing
from pk_wall_painted_grade import like, warmed
from pk_wall_painted_save import written
from pk_wall_painted_shards import CELL, like_the_whole, part
from pk_wall_painted_tones import flat

# how many cells there are before these
CELLS = 44
# the front pot's middle and its first row, and how far it reaches to both sides, row by row of every third one
FRONT, MIDDLE, FIRST, THIRD, REACHES = 'gal-landing-parts', 142, 127, 3, (3, 3, 3, 4, 5, 5, 5, 4, 4, 4)
TERRACOTTA = {'colour': (112, 62, 41), 'most': 176}
TONES, DIMMED = 6, 0.8
# what is left of them: a shard, `-` before one that is turned over, and its column
OF_THE_POTS = (('-slim-a', 10), ('low-c', 16), ('-wide-a', 23), ('slim-c', 29), ('low-b', 34))


def front_pot():
    wide = max(REACHES)
    columns = np.arange(-wide, wide + 1)
    art = keyed(FRONT, (0, 0, 384, 216))[FIRST::THIRD][:len(REACHES), MIDDLE + THIRD * columns]
    art[np.abs(columns) > np.array(REACHES)[:, None]] = 0

    return flat(like(warmed(art), **TERRACOTTA), TONES, 3)


def back_pot():
    return flat(pot()[1::2, ::2], TONES, 3)


def broken_pots(whole):
    return cell(*((like_the_whole(part(name), whole, DIMMED), column) for name, column in OF_THE_POTS))


def wares():
    front, back = front_pot(), back_pot()

    return [standing(whole_bowl()), standing(broken_bowl()), cell((back, 26), (front, 14)), broken_pots(front)]


def main():
    cells = np.array(Image.open(SHEET).convert('RGBA')).astype(float)[:, :CELLS * CELL[0]]
    written(picture_of(np.concatenate([cells, *wares()], 1)), SHEET)


if __name__ == '__main__':
    main()
