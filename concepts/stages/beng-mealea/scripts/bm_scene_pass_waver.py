"""The light still water throws up on the wall over it: short soft ripples, all of them level, that slide a little to and
fro, close together just over the water and few and faint higher up. Only on the bare wall: a doorway has nothing to
throw it on, and what stands before the wall is in its own light. Light on black.

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 bm_scene_pass_waver.py
"""
import numpy as np
from PIL import Image
from scipy.ndimage import binary_erosion

from bm_art import BACKDROPS, save
from bm_kit_matter import ramp
from bm_scene_pass_parts import LEFT, OVERSCAN
from bm_scene_pass_seen import BARS, DOOR
from bm_scene_pass_things import placed

LONG, HIGH, FRAMES = 132, 30, 8
# over which water, by the middle of the picture and its top row (beng-mealea-passages-water.js)
OVER = dict(flood=(296, 144), hall=(486, 158), store=(790, 158))
# the doorway the jar by the flood stands before
JAR_DOOR = (268, 310, 130, 193)
# laid over the wall with `lighter`, the brightest of them is one tone of it
RIPPLES = ramp('#09181d', '#10272f', '#193a44')
SLIDE = 2.4


def bare(middle, top):
    """Where in the picture the wall is seen and nothing stands before it, a pixel off its edges."""
    wall = np.asarray(Image.open(BACKDROPS / 'pass-wall.png').convert('RGBA'))[OVERSCAN:-OVERSCAN, :, 3] > 0
    for _, there in placed():
        wall &= ~there

    for left, right, first, last in (BARS, DOOR, JAR_DOOR):
        wall[first - 2:last, left - 3 - LEFT:right + 3 - LEFT] = False

    left = middle - LONG // 2 - LEFT

    return binary_erosion(wall, np.ones((1, 3)))[top:top + HIGH, left:left + LONG]


def ripples(seed):
    """Every ripple: its left end, its row, how long, how near the water, when it turns."""
    random = np.random.default_rng(seed)
    for row in range(HIGH - 1, 2, -2):
        near = row / (HIGH - 1)
        x = random.uniform(0, 12)
        while x < LONG:
            long, turns, seen = int(random.integers(3, 9)), random.uniform(0, 2 * np.pi), random.random()
            if seen < 0.7 * near ** 1.6:
                yield x, row, long, near, turns

            x += long + random.uniform(3, 11)


def wavering(frame, wall, seed):
    out, turn = np.zeros((HIGH, LONG, 3), np.uint8), frame / FRAMES * 2 * np.pi
    for x, row, long, near, turns in ripples(seed):
        level = round(near * 2.4 + 0.7 * np.sin(turn + turns) - 0.4)
        first = round(x + SLIDE * np.sin(turn + turns * 1.7))
        for i in range(long if level > 0 else 0):
            # its ends are fainter than its middle
            tone = min(3, level) - (i in (0, long - 1))
            if tone > 0 and 0 <= first + i < LONG and wall[row, first + i]:
                out[row, first + i] = RIPPLES[tone - 1]

    return Image.fromarray(np.dstack([out, np.where(out.max(-1) > 0, 255, 0).astype(np.uint8)]))


if __name__ == '__main__':
    for seed, (name, spot) in enumerate(OVER.items()):
        wall = bare(*spot)
        for frame in range(FRAMES):
            print(save(wavering(frame, wall, 17 + seed), f'backdrops/beng-mealea/fx/pass-waver-{name}-{frame}.png'))
