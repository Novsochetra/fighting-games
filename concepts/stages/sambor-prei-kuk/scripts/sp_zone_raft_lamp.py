"""The lamp the ferry's embankment keeps: a small corbelled recess, dark at its back, with a clay bowl in it and an
upright flame. The recess is laid in raft-ruins (`lamp_niche`, called by sp_zone_raft.py), the bowl, its flame and the
light they throw on the stone are `raft-lamp`, four frames of the same place (the `flow` of raft-ruins).

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_zone_raft_lamp.py; after raft-ruins
"""
import numpy as np
from PIL import Image

from sp_art import GAME, save
from sp_layers_west_kit import FOLDER, folded, image, rgba
from sp_zone_raft_outline import LAMP, LEAD

BACK = [(18, 38, 48), (24, 48, 58), (32, 58, 66)]
JAMB = [(70, 58, 58), (118, 88, 70), (170, 132, 94), (214, 184, 134)]
# the light on the stone at its back, from the flame out, and on what is beside and under it
WARM = [(150, 88, 50), (104, 66, 50), (66, 56, 56)]
CLAY = [(78, 48, 46), (128, 76, 54), (182, 112, 70), (226, 164, 104)]
FIRE = [(255, 250, 222), (255, 216, 118), (242, 150, 62), (208, 96, 46)]
# each frame's flame from its tip down: (columns from its middle, tones)
FLAMES = [
    [((0,), 3), ((0,), 2), ((0,), 1), ((-1, 0), 1), ((-1, 0, 1), 1), ((-1, 0, 1), 2)],
    [((1,), 3), ((0, 1), 2), ((0,), 1), ((0, 1), 1), ((-1, 0, 1), 1), ((-1, 0, 1), 2)],
    [((0,), 3), ((0,), 2), ((0,), 2), ((0,), 1), ((0, 1), 1), ((-1, 0, 1), 1), ((-1, 0, 1), 2)],
    [((-1,), 3), ((-1, 0), 2), ((-1, 0), 1), ((-1, 0, 1), 1), ((-1, 0, 1), 2)],
]
# the bowl from its rim down: (its first and last column from the middle, tone)
BOWL = [(-5, 5, 3), (-5, 5, 2), (-4, 4, 1), (-3, 3, 1), (-3, 3, 2)]


def lamp_niche(picture, voids):
    """dark courses at its back, the stone's own thickness lit down its right side"""
    left, wide, tall, foot = LAMP
    values = rgba(picture)
    rows, columns = slice(foot + 1 - tall, foot + 1), slice(left + LEAD, left + LEAD + wide)
    inside = voids[rows, columns]
    for y, x in zip(*np.nonzero(inside)):
        course = y // 5
        joint = y % 5 == 4 or (x + course * 4) % 9 == 0
        values[rows.start + y, columns.start + x] = (*BACK[0 if joint or y < 7 else 2 if y % 5 == 0 else 1], 255)

    for y in range(tall):
        seen = np.flatnonzero(inside[y])
        if len(seen) and y > 3:
            for i, tone in enumerate((3, 2, 1) if y % 5 else (1, 1, 0)):
                values[rows.start + y, columns.start + seen[-1] - i] = (*JAMB[tone], 255)

    return image(values)


def lit(values, inside, middle, reach):
    """the flame's light on the stone round it, stone by stone, no ring of it whole"""
    ys, xs = np.nonzero(inside)
    for y, x in zip(ys, xs):
        far = np.hypot(x - middle[0], (y - middle[1]) * 0.9) + 1.1 * np.sin(x * 1.3 + y // 5 * 2.1)
        if far < reach and y % 5 != 4:
            values[y, x, :3] = WARM[min(2, int(far / reach * 3))]


def bowl(values, middle, foot):
    for row, (first, last, tone) in enumerate(BOWL):
        y = foot - len(BOWL) + 1 + row
        for x in range(first, last + 1):
            shade = -1 if x > last - 2 else 1 if x < first + 2 and row < 3 else 0
            values[y, middle + x] = (*CLAY[max(0, min(3, tone + shade))], 255)


def frame(ruins, number):
    left, wide, tall, foot = LAMP
    values = ruins[foot + 1 - tall:foot + 3, left + LEAD:left + LEAD + wide].copy()
    light = values[..., :3] @ (0.3, 0.59, 0.11)
    middle, floor = wide // 2, tall - 1

    flame = FLAMES[number]
    inside = np.zeros(light.shape, bool)
    inside[5:floor + 1, 3:wide - 4] = light[5:floor + 1, 3:wide - 4] < 66
    lit(values, inside, (middle, floor - 8), 6.4 + len(flame) * 0.5)
    bowl(values, middle, floor)
    for row, (columns, tone) in enumerate(flame):
        for column in columns:
            values[floor - len(BOWL) - len(flame) + 1 + row, middle + column] = (*FIRE[0 if tone == 1 and column == 0 else tone], 255)

    return values


def frames():
    ruins = rgba(Image.open(GAME / FOLDER / 'raft-ruins.png'))

    return image(np.concatenate([frame(ruins, number) for number in range(len(FLAMES))], axis=1))


if __name__ == '__main__':
    made = frames()
    save(folded(made), f'{FOLDER}/raft-lamp.png')
    print('raft-lamp', made.size)
