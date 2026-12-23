"""The wood the temple stands in: the hazy line of it that goes on behind the towers, the crowns before their
feet, and out of these the smoke of a fire, whose is not known."""
import numpy as np

from bm_glow import threshold
from bm_kit_matter import noise
from bm_scene_crossing_crowns import leaves
from bm_scene_crossing_parts import aired, clear, lay, picture

WIDE = 440
# (middle, top row, width, height, haze, how big its heads of leaves), on the screen's rows
YONDER = ((18, 110, 60, 30, 0.72, 6), (64, 116, 50, 24, 0.7, 5), (108, 112, 56, 28, 0.7, 6), (156, 117, 48, 22, 0.68, 5), (206, 114, 60, 26, 0.7, 6),
          (258, 117, 52, 22, 0.68, 5), (304, 111, 60, 30, 0.7, 6), (352, 115, 50, 26, 0.7, 5), (398, 109, 62, 32, 0.72, 6))
BEFORE = ((128, 112, 40, 26, 0.46, 5.2), (158, 118, 30, 20, 0.42, 4.4), (322, 115, 36, 24, 0.42, 5), (352, 109, 44, 30, 0.46, 5.6), (384, 116, 34, 22, 0.44, 4.8))
FOOT = 138

# the smoke: how many frames, how big, how far it leans off the wind on its way up
BEATS, SIZE, LEAN = 8, (34, 64), 15
# how many puffs are on their way, one behind the other
PUFFS = 8
# its side in the sun, its body, its side in the shade: cream at its foot, the sky's own blue at its top
INKS = np.array((((252, 247, 219), (234, 236, 205), (200, 214, 190)), ((236, 243, 216), (208, 227, 205), (170, 205, 194)),
                 ((213, 233, 213), (178, 214, 202), (146, 195, 192))), float)


def planted(table, seed):
    out = clear(WIDE, FOOT + 1)
    for i, (middle, top, wide, tall, haze, size) in enumerate(table):
        tree = aired(leaves(wide, tall, seed + i * 7, 'moss', size=size), haze)
        lay(out, tree, middle - tree.width // 2, top + tree.height - 1)

    return out


def yonder():
    return planted(YONDER, 301)


def before():
    return planted(BEFORE, 401)


def puffs(beat):
    """(middle, row, half width, half height) of every puff, from the oldest down: they swell as they climb,
    and each stands where the one before it stood when the frames begin again."""
    tall = SIZE[1]
    for number in reversed(range(PUFFS)):
        up = (number + beat / BEATS) / PUFFS
        side = np.sin(number * 2.4 + up * 5) * (0.4 + 1.5 * up)
        yield 5 + LEAN * up ** 1.35 + side, tall - 2 - up * (tall - 8), 2.1 + 4.6 * up, 3.4 + 2.6 * up, up


def smoke():
    """Round puffs that hold together, each lit from the left, and come apart only at the very top."""
    wide, tall = SIZE
    y, x = np.mgrid[0:tall, 0:wide].astype(float)
    sift = threshold(tall, wide)
    ragged = noise(SIZE, (4, 3), 5) * 0.16
    up = (tall - 1 - y) / tall
    height = np.clip(np.floor(up * 2.6 + sift * 0.3 - 0.1), 0, 2).astype(int)
    frames = []
    for beat in range(BEATS):
        side, solid = np.full((tall, wide), 1), np.zeros((tall, wide), bool)
        for middle, row, half, high, age in puffs(beat):
            across, down = (x - middle) / half, (y - row) / high
            inside = np.hypot(across, down) + ragged < 1 - (max(0, age - 0.72) * 3.2) * sift
            lit = across * 0.8 + down * 0.6
            side = np.where(inside, np.where(lit < -0.28, 0, np.where(lit < 0.4, 1, 2)), side)
            solid |= inside

        frames.append(picture(INKS[height, side], solid))

    return frames
