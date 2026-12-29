"""The Riverbank's own small moving things in `fx/`: the cooking fire's smoke, `river-smoke-*`, the
kingfisher's stake, `river-stake`, and a dragonfly no longer than a hero's hand, `river-dragonfly-*`.

    PYTHONDONTWRITEBYTECODE=1 nice -n 10 ~/flux3-env/bin/python pb_zone_river_air.py
"""
import numpy as np
from PIL import Image

from pb_art import save

SMOKE_SIZE = (34, 72)
SMOKE_FRAMES = 12
APART = 11
# a puff's upper left, its body and its underside
SMOKE = ((232, 228, 206), (198, 200, 184), (150, 160, 152))


def puff(out, x, y, size):
    tall, wide = out.shape[:2]
    down, across = np.mgrid[0:tall, 0:wide]
    lit = (across - x) + (down - y)
    tone = np.where(lit < -size * 0.4, 0, np.where(lit < size * 0.8, 1, 2))
    seen = np.hypot((across - x) / 1.15, down - y) < size
    out[seen, :3] = np.array(SMOKE)[tone][seen]
    out[seen, 3] = 255


def smoke():
    """Puffs that swell, lean with the wind off the river and dwindle; the last frame meets the first."""
    wide, tall = SMOKE_SIZE
    for frame in range(SMOKE_FRAMES):
        out = np.zeros((tall, wide, 4), np.uint8)
        for step in range(7, -1, -1):
            risen = step * APART + frame / SMOKE_FRAMES * APART
            share = risen / (tall + 4)
            x = 9 + share ** 1.4 * 17 + np.sin(share * 9 + (step % 2) * 1.4) * 1.6 * share
            if share < 1:
                swell = 1.5 + 3.4 * np.sin(min(1, share * 1.12) * np.pi) ** 0.8
                puff(out, x, tall - 3 - risen, swell if share < 0.5 else swell - 1.6 * (share - 0.5) * 2)
                puff(out, x - 3, tall - 1 - risen, swell * 0.55 if 0.2 < share < 0.75 else 0)
        save(Image.fromarray(out), f'fx/river-smoke-{frame}.png')


STAKE = ((78, 66, 48), (150, 122, 78), (196, 166, 110))
STAKE_NODES = (11, 26, 40)


def stake():
    """Tall enough that the bird on it sits against the water, never at the height of the road."""
    out = np.zeros((48, 7, 4), np.uint8)
    for x, tone in ((2, STAKE[2]), (3, STAKE[1]), (4, STAKE[0])):
        out[(1 if x == 4 else 0):46, x] = (*tone, 255)
    out[list(STAKE_NODES), 2:5] = (*STAKE[0], 255)
    out[[row + 1 for row in STAKE_NODES], 2] = (226, 204, 150, 255)
    out[46, 1:6] = out[47, [0, 6]] = (222, 230, 200, 255)
    save(Image.fromarray(out), 'fx/river-stake.png')


BODY = {'r': (206, 62, 36), 'd': (128, 34, 28), 'k': (44, 30, 30), 'w': (232, 240, 232), 's': (164, 194, 196)}
WINGS = (
    ('.w.w...', '..sws..', 'ddrrrrk'),
    ('.......', 'swwws..', 'ddrrrrk'),
    ('.......', '.......', 'ddrrrrk', '..sww..'),
    ('.......', '.wwws..', 'ddrrrrk'),
)


def dragonfly():
    for frame, lines in enumerate(WINGS):
        out = np.zeros((5, 7, 4), np.uint8)
        for y, line in enumerate(lines):
            for x, mark in enumerate(line):
                if mark != '.':
                    out[y, x] = (*BODY[mark], 255)
        save(Image.fromarray(out), f'fx/river-dragonfly-{frame}.png')


if __name__ == '__main__':
    smoke()
    stake()
    dragonfly()
