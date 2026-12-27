"""The red earth before the statue at noon (`road/painted-earth`): the painted earth of the Outer Wall in three depths, no stretch of it
twice, under the trodden crust that the earth of `road-temple` has, with a few stones of the wall in it.

    ~/flux3-env/bin/python pk_road_painted_earth.py
"""
import numpy as np

from pk_road_painted_stones import toned
from pk_wall_painted_cut import LUMA, SCENE, cut, flip, lay_on, painting, solid, there_and_back
from pk_wall_painted_edges import edged
from pk_wall_painted_save import save
from pk_wall_painted_sky import joined
from pk_wall_painted_stones import grown
from pk_wall_painted_tones import stone
from pk_wall_painted_tones import toned as in_tones
from pk_wall_painted_walls import EARTH, EARTH_LIGHTS

# the depths of it, the upper first: the painting, its first and past its last column and row, and whether it is turned over. Two of
# them share so many rows and are joined where they differ least
DEPTHS, SHARED = ((SCENE, 14, 194, 198, 214, False), (SCENE, 196, 201, 380, 215, True), ('wall-scene-left', 60, 201, 244, 216, False)), 4
WIDE, HIGH, DARKER = 184, 40, 198
# in the noon sun: how much lighter the rows under the crust are, and all that lies under them
NEAR, UNDER = (1.08, 1.16, 1.12, 1.08, 1.04), (1.06, 1.08, 1.06)
# stones of the wall in it, at uneven depths, the deepest cut by the foot of the picture: the number, the column and the row, and the shade it lies in
STONES = ((47, 9, 17, 0.76), (71, 54, 28, 0.88), (1, 105, 8, 0.9), (52, 141, 21, 0.86))
# the crust in the scene, and its tones by its light, softer than there, as the earth of this road is no gold
CRUST = (2, 183, 157, 185)
SOFT, SOFT_AT = ((112, 62, 38), (164, 97, 57), (202, 140, 84), (224, 172, 112)), (76, 122, 170, 206)
# where the earth under it is as dark as this, or light as that, it is trodden through; none of the earth is lighter than that
HOLLOW, LUMP, THROUGH = 60, 150, 2


def depth(name, left, top, right, foot, turned):
    """Only the uppermost has the lighter clods of the way."""
    tones = EARTH if top < DARKER else (EARTH[0], *(EARTH[1],) * (len(EARTH) - 1))
    art = np.dstack([painting(name)[top:foot, left:right], np.full((foot - top, right - left), 255.0)])
    piece = in_tones(art, tones, EARTH_LIGHTS, 3, 4)

    return flip(piece) if turned else piece


def deep():
    on, *others = (depth(*one) for one in DEPTHS)
    for lower in others:
        on = joined(on.swapaxes(0, 1), lower.swapaxes(0, 1), SHARED).swapaxes(0, 1)

    return on[:HIGH, :WIDE]


def with_stones(on):
    """Each stone lies in the dark of its own hollow."""
    for number, column, row, shade in STONES:
        piece = np.pad(edged(stone(number)), ((1, 1), (1, 1), (0, 0)))
        piece[..., :3] *= shade
        piece[grown(solid(piece), 1) & ~solid(piece)] = (*EARTH[0], 255)
        lay_on(on, piece, column - 1, row - 1)

    return on


def earth():
    on = with_stones(deep())
    on[..., :3] *= UNDER
    on[:len(NEAR), :, :3] *= np.array(NEAR)[:, None, None]
    trodden = crust()
    light = on[THROUGH, :, :3] @ LUMA
    broken = (light < HOLLOW) | (light > LUMP)
    trodden[0] = np.where(broken[:, None], trodden[1], trodden[0])
    on[:len(trodden)] = trodden
    on[THROUGH, :, :3] *= np.minimum(1, LUMP / np.maximum(light, 1))[:, None]

    return on


def crust():
    left, _, past, _ = CRUST
    piece = toned(cut('road-temple', CRUST), SOFT, SOFT_AT)

    return piece[:, there_and_back(past - left, WIDE)]


if __name__ == '__main__':
    save('painted-earth', earth(), 40, 'road')
