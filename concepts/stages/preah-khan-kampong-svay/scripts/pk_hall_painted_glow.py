"""Light that is added over what is painted: the breath of the pour on the landing's wall (`fx/shaft-landing`), which is what the
painted light adds to the same stones without it, and the glow of the sun behind the door of the court (`fx/door-sun`), in the
colours of the one in `gal-court`.

    ~/flux3-env/bin/python pk_hall_painted_glow.py
"""
import numpy as np

from pk_hall_painted_keep import cropped
from pk_hall_painted_landing import WALL_AT, wall
from pk_hall_painted_light import TONES, in_flat_tones
from pk_wall_painted_cut import LUMA, painting
from pk_wall_painted_save import save
from pk_wall_painted_stones import parts

# how much of the painted light breathes, what is too faint to be light, and how many pixels of it lie together at the
# least; no stone is lighter where it does not fall
BREATH, FAINTEST, SMALLEST, UNLIT = 0.26, 30, 24, 33

# the sun in the painting's door: where it is brightest, and the sky far over it, each a box; how much of what lies between the
# two glows here
SCENE, SUN, SKY, GLOW = 'gal-court', (152, 108, 163, 112), (137, 88, 160, 91), 0.46
# it lies low: how many columns to both sides and rows up and down it reaches, and in the row of its middle how many are below
WIDE, HIGH, BELOW = 30, 26, 5
# from its rim to its middle: the share of the way in where each tone begins, and how much light that has
RINGS = ((0.06, 0.28), (0.3, 0.52), (0.52, 0.76), (0.74, 1))


def pour():
    lit, dark = wall(), wall(UNLIT)
    adds = np.maximum(lit - dark, 0)[..., :3]
    lying = parts(adds @ LUMA > FAINTEST)

    return in_flat_tones(adds * BREATH, (lying > 0) & (np.bincount(lying.ravel())[lying] >= SMALLEST))


def colour_of(box):
    x0, y0, x1, y1 = box

    return np.median(painting(SCENE)[y0:y1, x0:x1].reshape(-1, 3), 0)


def door_sun():
    rows, columns = np.mgrid[-HIGH:BELOW, -WIDE:WIDE] + 0.5
    inward = 1 - np.hypot(columns / WIDE, rows / HIGH)
    strength = np.select([inward > start for start, _light in RINGS[::-1]], [light for _start, light in RINGS[::-1]], 0)
    adds = np.maximum(colour_of(SUN) - colour_of(SKY), 0) * GLOW

    return np.dstack([strength[..., None] * adds, (strength > 0) * 255.0])


def main():
    piece, left, top = cropped(whole := pour(), [whole])
    save('shaft-landing', piece, TONES, 'fx')
    print(f'shaft-landing: {piece.shape[1]} x {piece.shape[0]}, offset {WALL_AT + left + piece.shape[1] / 2:g}, top row {top}')
    save('door-sun', glow := door_sun(), len(RINGS), 'fx')
    print(f'door-sun: {glow.shape[1]} x {glow.shape[0]}, its brightest row {HIGH} under its top')


if __name__ == '__main__':
    main()
