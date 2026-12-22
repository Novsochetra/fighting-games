"""The pier the rope bridge is made fast to on the Laterite Cut's bank: four sawn blocks of the cut's own
stone, no two of a height, wet on top, the joints gone purple with damp, a run of water down it and a
tuft of moss at its foot. The bridge's builder lays the ropes round it (`pd_crossings_posts.far_post`)."""
import numpy as np

from pd_hill_kit import picture_of
from pd_zone_cut_blocks import LATERITE, MOSS, mossy

WET = [(178, 112, 82), (190, 128, 100), (164, 172, 170)]
JOINT = (52, 24, 34)
OUTLINE = (58, 22, 22)
# every course from the top down: how far in its left and right ends stand, how tall it is, how light
COURSES = [(1, 1, 13, 4.6), (0, 0, 11, 4.0), (1, 0, 14, 3.7), (0, 1, 12, 3.4)]
WIDE = 16


def course(pixels, top, spot, seed):
    inset, short, tall, light = spot
    rng = np.random.default_rng(seed)
    left, right = inset, WIDE - short
    for y in range(tall):
        for x in range(left, right):
            tone = light + 1.5 * (x - left < 2) - 1.5 * (right - x < 4) - 0.9 * (right - x < 2) - 0.07 * y
            tone += rng.choice((0, 0, 0, -1, 1)) * 0.5 - 1.3 * (rng.random() < 0.06)
            pixels[top + y, x] = (*LATERITE[int(np.clip(round(tone), 1, 8))], 255)
    pixels[top, left:right, :3] = LATERITE[7]
    pixels[top + 1, left:right - 3, :3] = LATERITE[6]
    pixels[top + tall - 1, left:right, :3] = JOINT
    pixels[top:top + tall, right - 1, :3] = OUTLINE


def bridge_pier():
    tall = sum(spot[2] for spot in COURSES)
    pixels = np.zeros((tall, WIDE, 4))
    top = 0
    for i, spot in enumerate(COURSES):
        course(pixels, top, spot, 80 + i)
        top += spot[2]
    for x in range(1, WIDE - 1):
        pixels[0, x, :3] = WET[2 if x // 3 % 3 == 1 else x // 2 % 2]
    for x, first, long in ((5, 1, 30), (6, 1, 21), (11, 26, 18)):
        pixels[first:first + long, x, :3] *= 0.74
    mossy(pixels, 8, 1, 6, 5)
    rng = np.random.default_rng(6)
    for x in range(WIDE):
        up = round(max(0, 5 - abs(x - 4) * 0.8 + rng.uniform(-1, 1.4)))
        for step in range(up):
            pixels[tall - 1 - step, x] = (*MOSS[3 if step == up - 1 else 1 + (x + step) % 2], 255)

    return np.asarray(picture_of(pixels))
