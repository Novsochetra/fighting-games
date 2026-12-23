"""What the rain water in the sunken floor does with the light: the lamps and the day broken up on it. Light on black,
four frames each. What it throws up on the wall is in bm_scene_pass_waver.py.

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 bm_scene_pass_water.py
"""
import numpy as np
from PIL import Image

from bm_art import save
from bm_kit_matter import ramp
from bm_scene_pass_below import dry
from bm_scene_pass_parts import LEFT as ZONE_LEFT
from bm_scene_pass_road import BROKEN, DRAIN, DRAIN_WATER, LOW_WATER, UNDERCUT, WATER

FOLDER = 'backdrops/beng-mealea/fx'
FRAMES = 4
# little green in it: the water's own blue-green comes to it, and more would make it cream
AMBER = ramp('#2c1002', '#642c06', '#ae5410', '#dc8a26')
DAY = ramp('#16323c', '#2f6070', '#6fa3ae', '#c9e2de')
# offsets are the zone's own: the water lies from 244 to 356, its line on row 188
LEFT, WIDE, DEEP = 244, 112, 11
TALL = 216
# where the rain comes down (beng-mealea-passages-water.js)
FALLS = 990
# hers on it, while she keeps a lamp low
JADE = ramp('#0c241e', '#1f5548', '#4c9280', '#a9dccb')
# (where, half width, how strong, in which light)
MIRRORED = ((274, 13, 0.95, DAY), (304, 4, 0.5, DAY), (330, 4, 0.4, DAY))
# under the lamp by the flood, (where, half width): its amber and hers, that come and go with its flame
BY_THE_LAMP = 346, 12


def gleam(frame, span=(LEFT, LEFT + WIDE), deep=DEEP, mirrored=MIRRORED, seed=50):
    """Each light broken up on the water: one long glint on every other row, none over the last one's middle, the
    farther down the shorter and dimmer, and a fleck beside some. The day's are half as bright as a lamp's."""
    left, wide = span[0], span[1] - span[0]
    out = np.zeros((deep, wide, 3))
    for x, half, strong, colours in mirrored:
        for row in range(0, deep, 2):
            random, down = np.random.default_rng(seed + row * 13 + x), row / deep
            sway = (1 + random.random()) * np.sin(int(random.integers(1, 3)) * frame * np.pi / 2 + row * 1.9)
            middle = x - left + sway + (row // 2 % 2 * 2 - 1) * random.uniform(0.5, 2.2)
            long = half * random.uniform(0.7, 1.25) * (0.7 if row == 0 else 1.1 - 0.75 * down)
            top = (2.3 if colours is DAY else 3.4) * strong - 2.1 * down
            glints = [(middle - long / 2, middle + long / 2, top)]
            if random.random() < 0.6:
                side = random.choice((-1, 1)) * (long / 2 + random.uniform(2.5, 4.5))
                glints.append((middle + side - 1, middle + side + 1, top - 1))

            for first, last, level in glints:
                there = slice(max(0, round(first)), max(0, round(last)))
                out[row, there] = np.maximum(out[row, there], colours[int(np.clip(round(level), 0, 3))])

    return black(out)


# under the cellars' broken paving: the raiders' lamps on their floors, and the day beside where it falls in
LOW = {
    'hall': ((BROKEN[0][0], BROKEN[1][1]), ((450, 9, 0.8, DAY), (503, 10, 1.0, DAY), (522, 5, 0.5, DAY), (556, 11, 1.0, AMBER))),
    'store': ((BROKEN[2][0], BROKEN[3][1]), ((752, 14, 1.4, AMBER), (796, 5, 0.5, DAY), (822, 9, 0.7, DAY))),
}


def stones_in(span, top, deep):
    """What stands out of the water before it (bm_scene_pass_below.py), in a picture that begins on the row `top`."""
    return np.pad(dry(), ((0, 1), (0, 0)))[top:top + deep, span[0] - ZONE_LEFT:span[1] - ZONE_LEFT]


def low(frame, name):
    """One cellar's, only where its paving is gone."""
    span, lights = LOW[name]
    pixels = np.asarray(gleam(frame, span, TALL - LOW_WATER - 1, lights, 70)).copy()
    open_columns = np.logical_or.reduce([(np.arange(*span) >= first) & (np.arange(*span) < last) for first, last in BROKEN])
    pixels[:, ~open_columns] = 0
    pixels[stones_in(span, LOW_WATER + 1, len(pixels))] = 0

    return Image.fromarray(pixels)


def under(frame):
    """The day on the water under the gallery, more of it by the flood; what rolled off the heap hides the first arch."""
    _, arch, _ = UNDERCUT

    return on_the_dark(frame, (UNDERCUT[0][0], arch[1]), ((arch, WATER),), arch[1], 80)


def drain(frame):
    """The same in the bay under the camp and on down the drain, most of it where the fall comes down between them."""
    bay = UNDERCUT[-1]

    return on_the_dark(frame, (bay[0], DRAIN[-1][1]), ((bay, WATER), *((mouth, DRAIN_WATER) for mouth in DRAIN)), FALLS, 140)


def on_the_dark(frame, span, arches, bright, seed):
    """Short dashes on the water of some `arches`, (its span, its line) each, in a picture from the first line down;
    they drift apart from frame to frame, and pale toward the column the light is at."""
    first, last = span
    out = np.zeros((TALL - WATER, last - first, 3))
    random = np.random.default_rng(seed)
    for (left, right), line in arches:
        for row in range(line - WATER, len(out) - 2, 3):
            for _ in range(1 + (right - left) // 30):
                x, long, pace = int(random.integers(left, right)), int(random.integers(3, 10)), int(random.integers(1, 4))
                there = x + round(2.4 * np.sin(pace * frame * np.pi / 2 + x))
                near = 1 - min(1, abs(x - bright) / 110)
                level = 1 + int(random.random() < near * (1 - row / 40)) + int(random.random() < near * 0.16)
                out[row + (frame + x) % 2, max(left, there - long) - first:min(right, there + long) - first] = DAY[level]

    out[stones_in(span, WATER + 1, len(out))] = 0

    return black(out)


def black(rgb):
    return Image.fromarray(np.dstack([rgb, np.where(rgb.max(-1) > 0, 255, 0)]).round().astype(np.uint8))


if __name__ == '__main__':
    for frame in range(FRAMES):
        print(save(gleam(frame), f'{FOLDER}/pass-gleam-{frame}.png'))
        for name, colours in (('warm', AMBER), ('cold', JADE)):
            print(save(gleam(frame, mirrored=((*BY_THE_LAMP, 1.0, colours),)), f'{FOLDER}/pass-gleam-{name}-{frame}.png'))

        print(save(under(frame), f'{FOLDER}/pass-under-{frame}.png'))
        print(save(drain(frame), f'{FOLDER}/pass-drain-{frame}.png'))
        for name in LOW:
            print(save(low(frame, name), f'{FOLDER}/pass-low-{name}-{frame}.png'))
