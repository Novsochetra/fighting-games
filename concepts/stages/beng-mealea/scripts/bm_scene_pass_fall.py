"""The rain that falls down the hoist's shaft from the court's edge to the water in the drain under the hall: three
threads of it, each as wide as no other and at its own speed, that part and run together again
(bm_scene_pass_threads.py). TURN rows of it come round to their own beginning, FRAMES steps of them, for the ride; and,
as tall as the hall, the hall's, which breaks on two stones that stand out of the wall (bm_scene_pass_wall.py), takes a
glint of the lamp it passes and goes to spray and mist over the water.

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 bm_scene_pass_fall.py
"""
import numpy as np
from PIL import Image

from bm_art import save
from bm_kit_matter import noise, ramp
from bm_scene_pass_threads import FRAMES, LEDGES, TURN, VEIL, WATER, WIDE, broken, drawn, over, parted

FOLDER = 'backdrops/beng-mealea'
HALL, HALL_WIDE = 196, 27
GLINT = ramp('#c98a3c', '#f6c765')
# the spray starts so many rows over the water, and the lamp on its pole lights these rows of it
SPRAY, LIT = 26, (112, 136)
# the column of the zone it comes down on
FALLS = 990
# of the ride's picture over the cornice: so many rows of it lie over the line, so many of the hall's under it
OVER_LINE, UNDER_LINE = 32, 20


def turn_of(frame):
    out = np.zeros((TURN, WIDE, 4))
    for row in range(TURN):
        drawn(out, row, frame, 0)

    return out


def hall(frame):
    out, left = np.zeros((HALL, HALL_WIDE, 4)), (HALL_WIDE - WIDE) // 2
    for row in range(HALL):
        drawn(out, row, frame, left, parted(row))

    for i, (top, aside, half) in enumerate(LEDGES):
        # the stone itself is dry under the water it throws off
        out[top:top + 4, HALL_WIDE // 2 - aside - half + 1:HALL_WIDE // 2 - aside + half] = 0
        broken(out, frame, top, HALL_WIDE // 2 - aside, half, 5 + i)

    for row in range(*LIT):
        seen = np.flatnonzero(out[row, :, 3] > 120)
        if len(seen) and (row + frame) % 3:
            over(out, row, seen[0], GLINT[int(min(row - LIT[0], LIT[1] - row) > 6)], 0.62)

    return spraying(misted(out, frame), frame)


def misted(out, frame):
    """The breath of it over the water, wider and thinner the higher it hangs."""
    y, x = np.mgrid[0:HALL, 0:HALL_WIDE].astype(float)
    middle, turn = (HALL_WIDE - 1) / 2, frame * 2 * np.pi / FRAMES
    curl = noise((32, HALL), (7, 6), 11)[:, :HALL_WIDE] * np.cos(turn) + noise((32, HALL), (7, 6), 12)[:, :HALL_WIDE] * np.sin(turn)
    level = np.floor(np.clip(1.05 - np.hypot((x - middle) / 13, (y - HALL + 3) / 17) - 0.12 * curl, 0, 1) * 4 + 0.35) / 4
    for row, column in np.argwhere(level > 0):
        over(out, row, column, VEIL, 0.44 * level[row, column])

    return out


def spraying(out, frame):
    """Drops thrown up and out in a fan, each on its own way, a frame further along it every time."""
    random, middle = np.random.default_rng(23), (HALL_WIDE - 1) / 2
    for _ in range(26):
        out_by, up_by, begun = random.uniform(-1, 1), random.uniform(0.45, 1), random.integers(FRAMES)
        share = ((frame + begun) % FRAMES + 0.6) / FRAMES
        y = HALL - 2 - up_by * SPRAY * (1 - out_by ** 2 * 0.6) * 4 * share * (1 - share) * 0.7
        over(out, round(y), round(middle + out_by * 13 * share), WATER[3 if share < 0.5 else 2], 0.92 - 0.5 * share)

    return out


def over_the_cornice(frame):
    """What the ride shows of it before the cornice: its own last rows, then the first of the hall's."""
    left = (HALL_WIDE - WIDE) // 2

    return np.vstack([turn_of(frame)[-OVER_LINE:], hall(frame)[:UNDER_LINE, left:left + WIDE]])


def splash(frame):
    """The same on a stone of the shaft."""
    out = np.zeros((18, 23, 4))
    broken(out, frame, 10, 11, 6, 9)

    return out


def picture(pixels):
    return Image.fromarray(np.where(pixels[..., 3:] > 0, pixels, 0).round().clip(0, 255).astype(np.uint8))


PICTURES = {'ride/hoist-water': turn_of, 'ride/hoist-water-lip': over_the_cornice, 'ride/hoist-splash': splash, 'fx/pass-fall': hall}
if __name__ == '__main__':
    for name, draw in PICTURES.items():
        for turn in range(FRAMES):
            print(save(picture(draw(turn)), f'{FOLDER}/{name}-{turn}.png', soft=True))
