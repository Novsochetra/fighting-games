"""What stands in the old moat, given back by the water: the rows of each passing piece just over the
water line, upside down, in the water's teal, broken into level dashes by the ripple. Laid in the raft's
dress right after the piece, its top on the water line.

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_zone_raft_wet.py
"""
import numpy as np
from PIL import Image

from sp_art import GAME, onto, palette_of, save
from sp_layers_west_kit import image, rgba

DRESS = GAME / 'backdrops/sambor-prei-kuk/dress'
WATER = np.array([52.0, 104.0, 108.0])
ROWS = 18
# how many rows of each piece stand under the water line already, as the raft's dress sinks it
SUNK = {'stump-low': 8, 'stump-mid': 8, 'stump-tall': 8, 'post': 8, 'pinnacle': 8, 'snag': 0, 'lotus': 0, 'lotus-seed': 0, 'lotus-young': 0}


# how much of the water's own teal each reflection takes: the lotus's pale flowers sink furthest
DARK = {'lotus': 0.72, 'lotus-seed': 0.66, 'lotus-young': 0.66}
FOAM = [(246, 252, 236), (206, 232, 222)]


def broken(above, share):
    columns = np.arange(above.shape[1])
    for row in range(len(above)):
        fade = row / ROWS
        shift = (-1, 0, 1, 0)[row % 4] * (1 + row // 8)
        line = np.roll(above[row], shift, axis=0)
        kept = np.sin(columns * 0.5 + row * 1.9) + np.sin(columns * 0.17 + row) > -1.2 + fade * 2.4
        line[~kept, 3] = 0
        mix = min(0.92, share + fade * 0.2)
        line[:, :3] = line[:, :3] * (1 - mix) + WATER * mix
        above[row] = line

    return above


def foamed(above, foot):
    # the water rings white round the foot of whatever stands in it
    columns = np.where(foot)[0]
    if not len(columns):
        return above

    # in uneven runs, a row lower here and there
    rng = np.random.default_rng(len(foot) + columns[0])
    x, end = max(0, columns[0] - 3), min(above.shape[1], columns[-1] + 4)
    while x < end:
        long, low = int(rng.integers(3, 11)), int(rng.random() < 0.3)
        for column in range(x, min(end, x + long)):
            above[low, column] = (*FOAM[column in (x, x + long - 1)], 255)

        x += long + int(rng.integers(1, 5))

    return above


def solidified(picture):
    # a pixel is there or not: what half covers is kept whole
    values = rgba(picture)
    values[..., 3] = np.where(values[..., 3] >= 128, 255, 0)
    values[values[..., 3] == 0] = 0

    return image(values)


def wet(name, under):
    piece = rgba(Image.open(DRESS / f'pass-{name}.png'))
    above = piece[:piece.shape[0] - under][-ROWS:][::-1].copy()
    foot = above[0, :, 3] > 0
    above = foamed(broken(above, DARK.get(name, 0.38)), foot if 'lotus' not in name else np.zeros_like(foot))
    above[..., 3] = np.where(above[..., 3] >= 128, 255, 0)
    above[above[..., 3] == 0] = 0
    picture = image(above)

    return onto(picture, palette_of([picture], 12))


if __name__ == '__main__':
    for name, under in SUNK.items():
        done = wet(name, under)
        save(done, f'backdrops/sambor-prei-kuk/dress/pass-{name}-wet.png', 16)
        print(name, done.size)
