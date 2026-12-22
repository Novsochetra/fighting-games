"""What the Fig Monkey throws (`sprites/fx/figFruit.png`, 4 x 16 x 16, and `figPulp.png`, 6 x 48 x 28): a ripe fig
turning end over end, and the same one burst: its red flesh, its seeds and its skin. At the sprites' own pixels.

    python3 sp_zone_fig_fruit.py [--look]
"""
import numpy as np
from PIL import Image

import sp_art as art
from sp_dress_kit import dice
from sp_zone_fig_draw import blank, dot, looked, only_looking

INK = (52, 26, 34)
SKIN = [(248, 176, 100), (218, 108, 62), (168, 66, 54), (112, 42, 46)]
FLESH = [(250, 208, 140), (228, 114, 62), (176, 64, 46)]
SEED = (255, 236, 184)
STALK = [(158, 164, 86), (92, 104, 62)]
# the fruit upright, stalk up: ink, lit, body, shade, deep
UPRIGHT = (
    '...sS...', '..ikki..', '..iabi..', '.iaabbi.', '.iaabbi.', 'iaabbbci', 'ialabbci', 'iaabbcci', 'iabbbcdi', '.ibbccd.', '..iiii..',
)
TONES = {'i': INK, 'a': SKIN[0], 'b': SKIN[1], 'c': SKIN[2], 'd': SKIN[3], 'k': SKIN[2], 'l': SEED, 's': STALK[0], 'S': STALK[1]}
# each drop's way out: across and up a tick, how big, what of
DROPS = [(-1.7, 1.7, 3, 1), (1.6, 1.9, 3, 1), (-0.6, 2.5, 2, 0), (0.7, 2.6, 2, 1), (-2.4, 1.0, 2, 2), (2.4, 1.1, 2, 2), (0.1, 1.8, 2, 2), (-1.2, 2.7, 1, 3), (1.9, 2.4, 1, 3)]
# half as wide and how high the pulp lies on the ground at each step
SPLAT = [(6, 6), (9, 5), (11, 4), (11, 3), (9, 2), (6, 1)]


def fig():
    values = blank(16, 16)
    for y, row in enumerate(UPRIGHT):
        for x, mark in enumerate(row):
            if mark != '.':
                dot(values, x + 4, y + 2, TONES[mark])

    return Image.fromarray(values, 'RGBA')


def tumbling():
    out = Image.new('RGBA', (64, 16))
    for quarter in range(4):
        out.paste(fig().rotate(-90 * quarter), (quarter * 16, 0))

    return out


def pulp(step, rng):
    values, floor = blank(48, 28), 27
    half, high = SPLAT[step]
    for dx in range(-half, half + 1):
        top = high * (1 - (dx / (half + 0.6)) ** 2) + rng.uniform(-0.8, 0.8)
        for up in range(max(1, round(top))):
            tone = FLESH[0] if up >= top - 1.4 and dx < half * 0.3 else FLESH[1] if up > 0 else FLESH[2]
            dot(values, 24 + dx, floor - up, SKIN[2] if abs(dx) > half - 2 else tone)

        if step < 4 and rng.random() < 0.22:
            dot(values, 24 + dx, floor - max(0, round(top) - 2), SEED)

    age = step * 3 + 1
    for across, up, size, kind in DROPS if step < 5 else ():
        x, y = 24 + across * age, floor - 3 - up * age + 0.13 * age ** 2
        if y < floor - 1:
            for dy in range(size):
                for dx in range(size):
                    dot(values, round(x) + dx, round(y) + dy, SEED if kind == 3 else FLESH[kind] if dy == 0 or kind < 2 else SKIN[3])

    return Image.fromarray(values, 'RGBA')


def bursting():
    rng, out = dice('figPulp'), Image.new('RGBA', (288, 28))
    for step in range(6):
        out.paste(pulp(step, rng), (step * 48, 0))

    return out


if __name__ == '__main__':
    made = {'figFruit': tumbling(), 'figPulp': bursting()}
    looked(made, 5, (110, 104, 84, 255))
    if not only_looking():
        for name, image in made.items():
            art.save(image, f'sprites/fx/{name}.png')
