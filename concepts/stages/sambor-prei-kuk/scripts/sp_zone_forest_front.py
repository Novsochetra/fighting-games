"""What lies nearest the eye along the Dry Forest's road: ferns green and dead, tufts of dry grass and tall grass in seed, a cycad, seedlings of the great trees and
roots come up out of the ground, on the screen's foot, never the same kind twice running, dark against the lit ground with the
sun along their left, a leaf and a blade at a time. The layer goes by 1.3 times as fast as the road, so a plant's
x is where it is seen under a high bank or by level ground for as long as it is on the screen, never before the
creek's floor or the gully's, where it hid feet.

    backdrops/sambor-prei-kuk/fo-front.png   its x is 384 + the zone's offset, less 0.3 of the camera's

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_zone_forest_front.py
"""
from functools import partial

import numpy as np

from sp_zone_forest_boughs import limb
from sp_zone_forest_ink import canvas, chances, put, saved
from sp_zone_forest_plumes import plumes
from sp_zone_forest_seedling import FERN, UMBER, seedling

WIDTH, HEIGHT = 2211, 56
STRAW = ['1c2426', '3a3426', '665630', '96783e', 'c4a057']
# a fern that has died back
BRACKEN = ['1f1a18', '3a2a20', '5c4329', '80602f', 'a07c42', 'c4a05a']
SCALES = ['1f2626', '544a36']
# (what, its middle, how tall, how many fronds, blades or fingers)
PLANTS = [
    ('fern', 84, 27, 8), ('root', 206, 17, 3), ('grass', 384, 20, 11), ('cycad', 536, 25, 11), ('grass', 566, 15, 8),
    ('plumes', 872, 36, 5), ('grass', 898, 15, 9), ('seedling', 1100, 27, 6), ('root back', 1380, 14, 2), ('grass', 1420, 19, 10),
    ('bracken', 1540, 25, 9), ('grass', 1800, 24, 14), ('root', 1836, 15, 3), ('fern', 2072, 26, 7), ('plumes', 2112, 32, 4),
]


def frond(array, root, tip, tone, inks):
    """a frond bowed over from its root to its tip: a dark feather, its edge toothed, longest at its middle, its
    rib in the light and, on the sunny side, the ends of its teeth"""
    (x0, y0), (x1, y1) = root, tip
    bend = (x0 + (x1 - x0) * 0.4, y1 - abs(x1 - x0) * 0.18 - 3)
    steps = int(np.hypot(x1 - x0, y1 - y0) * 1.6)
    way = -1 if x1 < x0 else 1
    ribs = []
    for i in range(steps + 1):
        t = i / steps
        x = (1 - t) ** 2 * x0 + 2 * (1 - t) * t * bend[0] + t ** 2 * x1
        y = (1 - t) ** 2 * y0 + 2 * (1 - t) * t * bend[1] + t ** 2 * y1
        toothed = (i // 2) % 3
        long = (4.6 * np.sin(np.pi * min(1, t * 0.8 + 0.16)) + 0.5) * (1.0, 0.72, 0.3)[toothed]
        for j in range(1, int(round(long)) + 1):
            last = j == int(round(long)) and toothed == 0
            put(array, round(x - way * j * 0.45), round(y + j), inks[max(0, tone - 1)])
            put(array, round(x - way * j * 0.35), round(y - j * 0.7), inks[min(5, tone + 2 * (last and way < 0))])

        ribs.append((round(x), round(y), t))

    for x, y, t in ribs:
        put(array, x, y, inks[min(5, tone + 1 + (way < 0 and 0.35 < t))])


def fern(array, at, tall, count, chance, inks=FERN):
    fan = [(i / (count - 1) - 0.5) * 2 + chance.uniform(-0.09, 0.09) for i in range(count)]
    # the ones that stand up lie behind, the outer ones bow over in front of them
    for lean in sorted(fan, key=abs):
        height = tall * (1 - 0.66 * abs(lean) ** 1.7) * chance.uniform(0.88, 1.06)
        tip = (at + (lean + 0.06) * tall * 1.15, HEIGHT - height)
        frond(array, (at + lean * 3, HEIGHT + 4), tip, 2 if lean < -0.2 else 1, inks)


def grass(array, at, tall, count, chance):
    for i in range(count):
        lean = (i / (count - 1) - 0.5) * 2 + chance.uniform(-0.1, 0.1)
        height = int(tall * (1 - 0.45 * lean ** 2) * chance.uniform(0.75, 1.1))
        for step in range(height):
            t = step / height
            x = at + lean * (3 + 9 * t ** 1.8)
            tone = 1 + int(t * 2.4) + (1 if lean < 0 and t > 0.35 else 0)
            put(array, round(x), HEIGHT - 1 - step, STRAW[min(4, tone)])
            if t < 0.45:
                put(array, round(x) + 1, HEIGHT - 1 - step, STRAW[0])


def cycad(array, at, tall, count, chance):
    """stiff fronds out of a scaly foot: a straight rib each, its needles set close along it"""
    for i in sorted(range(count), key=lambda one: -abs(one - (count - 1) / 2)):
        lean = (i / (count - 1) - 0.5) * 2
        angle = -np.pi / 2 + lean * 1.32
        long = tall * (1.08 - 0.12 * abs(lean)) * chance.uniform(0.9, 1.08)
        for step in np.arange(0, long, 0.6):
            t = step / long
            x, y = at + np.cos(angle) * step, HEIGHT - 5 + np.sin(angle) * step + 5 * abs(lean) * t ** 2
            needle = 4.4 * np.sin(np.pi * min(1, 0.2 + 0.8 * t)) if step > 3 else 0
            for way in (-1, 1):
                for j in np.arange(1, needle, 0.8):
                    side = angle + way * 1.0
                    tone = 3 if way * np.cos(angle) > 0 and lean < 0.1 and j > needle - 1.4 else 1
                    if int(step / 1.2) % 2:
                        put(array, round(x + np.cos(side) * j), round(y + np.sin(side) * j), FERN[tone])

            put(array, round(x), round(y), FERN[4 if lean < 0 and t > 0.25 else 2])

    for x in range(-5, 6):
        for y in range(6 - abs(x) // 2):
            put(array, at + x, HEIGHT - 1 - y, SCALES[(x + y) % 3 == 0 and x < 2])


# a root's knees, (across, how much of its height it is up there, half its thickness), from its thin end
KNEES = [(-48, -0.2, 1.2), (-38, 0.2, 1.7), (-27, 0.34, 2.2), (-17, 0.42, 2.8), (-7, 0.8, 3.4), (3, 1.0, 4.6), (13, 0.74, 5.8), (22, 0.3, 7.0), (28, -0.4, 8.0)]


def root(array, at, tall, count, chance, way=1):
    """a tree's root come up out of the ground: one knee and a long thin run from it to its left, or with `way` -1 to
    its right, fingers going down from both"""
    foot, part = HEIGHT + 1, canvas(WIDTH, HEIGHT)
    knees = [(at + way * x, foot - tall * up + chance.uniform(-1.4, 1.4), half) for x, up, half in KNEES]
    for i, number in enumerate((4, 5, 2)[:count]):
        x, y, half = knees[number]
        lean = way * (7, -4, 5)[i] + chance.randint(-1, 1)
        limb(part, [(x, y, half * 0.7), (x - lean * 0.6, (y + foot) / 2, half * 0.6), (x - lean * 1.7, foot + 2, half * 0.4)], i + at)

    limb(part, knees, at)
    for x, y, half in knees[1:-1]:
        for hair in range(chance.randint(1, 3)):
            across = x + chance.randint(-5, 5)
            for step in range(chance.randint(3, 8)):
                put(part, round(across + np.sin(step / 2 + hair) * 1.2), round(y + half + step), '3a3f3c')

    barked(array, part, chance)


def barked(array, part, chance):
    """a root laid down in dark umber, its bark in short broken streaks along it: even stripes make a snake of it"""
    tones = np.digitize(part[..., :3].sum(axis=-1), (110, 165, 215, 270, 400))
    for y, row in enumerate(part[..., 3] > 0):
        left, streak = 0, 0
        for x in np.nonzero(row)[0]:
            if left == 0:
                left, streak = chance.randint(2, 7), chance.choice((-2, -1, 0, 0, 0, 1))

            left -= 1
            put(array, x, y, UMBER[int(np.clip(tones[y, x] + streak, 0, 5)) if tones[y, x] else 0])


GROWN = {
    'seedling': seedling, 'fern': fern, 'bracken': partial(fern, inks=BRACKEN), 'grass': grass, 'plumes': plumes,
    'cycad': cycad, 'root': root, 'root back': partial(root, way=-1),
}

if __name__ == '__main__':
    out = canvas(WIDTH, HEIGHT)
    for number, (kind, at, tall, count) in enumerate(PLANTS):
        GROWN[kind](out, at, tall, count, chances(40 + number))
    saved(out, 'fo-front.png')
