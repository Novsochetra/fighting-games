"""What the moat gives back of the ferry: each raft's timbers and load, upside down in broken level dashes that
slip to and fro with the swell, the wake behind the last raft, and the landing torch's amber in the water
under it. Laid over the near swell by the `boatMirrors` and `lightSprites` of the raft's air.

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_zone_raft_mirror.py; after sp_rides.py boats
"""
import numpy as np
from PIL import Image

from sp_art import GAME, save
from sp_layers_west_kit import FOLDER, folded, image, rgba
from sp_zone_raft_logs import FOAM

FRAMES, ROWS = 4, 16
SWELL = np.array([44.0, 106.0, 110.0])
# (sprite, its waterline's row); the hull's rows are given back one for one, what stands on it closed up
RAFTS = {'log': ('sp-raft', 31), 'brick': ('sp-brick-raft', 37)}
HULL = 10


def dashes(width, row, frame, seed, cover):
    # level runs of light and gaps, longer the further down, each row sliding on a beat of its own
    rng = np.random.default_rng(seed * 100 + row)
    out, x = np.zeros(width, bool), int(rng.integers(-6, 0))
    while x < width:
        long, gap = int(rng.integers(3, 9 + row // 2)), int(rng.integers(1, 3 + round((1 - cover) * 9)))
        out[max(0, x):max(0, x + long)] = True
        x += long + gap

    slide = round(1.6 * np.sin(frame / FRAMES * 2 * np.pi + row * 1.1))

    return np.roll(out, slide)


def mirror(name, frame):
    sprite, water = RAFTS[name]
    values = rgba(Image.open(GAME / f'sprites/boats/{sprite}.png'))
    out = np.zeros((ROWS, values.shape[1], 4))
    for row in range(ROWS):
        up = row if row < HULL else HULL + round((row - HULL) * 2.6)
        source = values[max(0, water - 2 - up)]
        deep = row / ROWS
        # the darkest lines of the wood would read as holes in the water
        light = source[:, :3] @ (0.3, 0.59, 0.11)
        seen = (source[:, 3] > 0) & (light > 72) & dashes(len(source), row, frame, 7, 0.95 - deep * 0.6)
        mix = 0.05 + deep * 0.45
        out[row, seen, :3] = (source[:, :3] * (1 - mix) * 1.12 + SWELL * mix)[seen]
        out[row, seen, 3] = 255

    return image(out)


# the wake's own picture, its right edge at the last raft's stern
WAKE = 124, 18


def wake(frame):
    # the arms opening behind the stern, and three strokes of foam that fall back along them and thin out
    wide, high = WAKE
    out = np.zeros((high, wide, 4))
    slip = frame / FRAMES * 11
    for back in range(wide):
        x = wide - 1 - back
        for side, reach in ((-1, 4.4), (1, 12)):
            y = round(4.5 + side * reach * (back / wide) ** 0.62)
            if (back - slip) % 11 < 11 * (0.9 - 0.62 * back / wide):
                out[y, x] = (*FOAM[0 if back < 56 else 1], 255)
                # nearest the stern each arm is a wave: its crest, and the shade behind it
                if back < 44:
                    out[y + 1, x] = (*FOAM[1 if back < 22 else 2], 255)

    for number, (start, long, row) in enumerate(((4, 26, 5), (30, 20, 8), (58, 15, 6), (22, 13, 11), (78, 11, 12))):
        for i in range(long):
            back = int(start + slip * 0.9 + i)
            if back < wide and (i + number) % 9 != 4:
                y = row + (1 if i % 13 > 8 else 0)
                out[y, wide - 1 - back] = (*FOAM[0 if start < 25 else 1], 255)
                if i % 5 < 3 and start < 40:
                    out[y + 1, wide - 1 - back] = (*FOAM[2], 255)

    return image(out)


# the torch's column of light on the water, added onto it: red enough that the teal under it turns amber
AMBER = [(112, 34, 0), (172, 62, 4), (214, 98, 22)]


def amber(seed):
    rng = np.random.default_rng(seed)
    out = np.zeros((22, 34, 4))
    for row in range(0, 22, 1):
        wide = 3 + row * 0.55 + rng.uniform(-2, 2)
        if rng.random() < 0.28:
            continue

        middle = 17 + rng.integers(-3, 4)
        for x in range(round(middle - wide / 2), round(middle + wide / 2)):
            if 0 <= x < 34 and rng.random() < 0.86:
                near = 1 - abs(x - middle) / wide * 2
                out[row, x] = (*AMBER[int(np.clip(near * 2.4 - row / 16, 0, 2))], 255)

    return image(out)


if __name__ == '__main__':
    made = {f'raft-mirror-{name}-{frame}': mirror(name, frame) for name in RAFTS for frame in range(FRAMES)}
    made |= {f'raft-wake-{frame}': wake(frame) for frame in range(FRAMES)}
    made |= {'raft-amber-a': amber(5), 'raft-amber-b': amber(9)}
    for name, picture in made.items():
        save(folded(picture, 16), f'{FOLDER}/fx/{name}.png')
    print(len(made), 'pictures')
