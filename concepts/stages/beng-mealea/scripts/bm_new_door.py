"""The gate pavilion of Sambor Prei Kuk, by which he comes onto this road, in its morning: the same picture, its
bricks and its white stone in the tones of the road's own stones."""
import numpy as np
from PIL import Image

from bm_new_sheet import picture, saved

DOORS = 'apps/web/games/steel-and-dust-2/assets/sprites/props/doors'
# the terrace and the pier of the gate house on the finished screen
STONES = (slice(156, 184), slice(20, 100))
SHARES = np.linspace(0, 100, 33)
OWN = 0.3


def light(values):
    return values @ np.array([0.3, 0.59, 0.11])


def in_tones(values, stones):
    # as light among its own stones as before, in the colour a stone of that lightness has here
    level = np.interp(light(values), np.percentile(light(values), SHARES), np.percentile(light(stones), SHARES))
    order = np.argsort(light(stones))
    ranked = stones[order].astype(float)
    band = max(1, len(ranked) // 24)
    steps = [ranked[i : i + band].mean(axis=0) for i in range(0, len(ranked), band)]
    ladder = np.array(sorted(steps, key=lambda colour: light(colour)))
    here = np.stack([np.interp(level, light(ladder), ladder[:, i]) for i in range(3)], axis=1)
    hue = values - light(values)[:, None]

    return here + hue * OWN


def main():
    door = np.asarray(Image.open(f'{DOORS}/sambor-prei-kuk-out.png').convert('RGBA')).astype(int)
    solid = door[..., 3] > 0
    stones = picture('gate-a')[STONES].reshape(-1, 3)
    door[solid, :3] = np.clip(in_tones(door[solid][:, :3].astype(float), stones), 0, 255)

    saved(door, f'{DOORS}/sambor-prei-kuk-out-dawn.png')


main()
