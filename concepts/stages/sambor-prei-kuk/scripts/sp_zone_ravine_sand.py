"""Sand running off the Ravine's rims (`dress/ra-sand-<fall>-<frame>.png`): two grains wide where it leaves the
lip, falling faster and further apart the lower it is, in grains and in clots of a few, thin enough to see the rock
through; it starts, runs and stops, and leaves a cone where it lands, with a little dust over it.

    <fall>-0..7   it runs, a loop      -8..11   it starts      -12..15   it stops      -16   the cone alone
"""
import numpy as np

from sp_layers_west_kit import image

SAND = np.array([(255, 232, 170), (242, 196, 118), (206, 146, 84)], float)
SHADE = (150, 104, 72)
FLOW, STEPS, WIDE = 8, 4, 21
MIDDLE = WIDE // 2
# rows it keeps together in
THREAD = 7


def grains_of(tall, seed):
    """each grain: when in the loop it leaves the lip, where it strays to, its shade"""
    chance = np.random.default_rng(seed)
    count = round(tall * 0.62)

    return [(i * FLOW / count + chance.uniform(0, 0.3), chance.normal(0, 2.3), int(chance.choice(3, p=(0.3, 0.5, 0.2)))) for i in range(count)]


def fall_of(values, frame, tall, seed):
    floor = values.shape[0] - 3
    for y in range(THREAD):
        # it leaves the lip two grains wide and is one here, two there, before it breaks up
        for x in (0, 1) if y < 3 or (y + frame) % 5 < 2 else ((y + frame) // 5 % 2,):
            if (y * 3 + x * 5 - frame * 2) % 7 or y < 2:
                values[y, MIDDLE + x] = (*SAND[(y + x - frame) % 2], 235 - y * 9)

    for i, (leaves, strays, shade) in enumerate(grains_of(tall, seed)):
        share = ((frame - leaves) % FLOW) / FLOW
        y = THREAD - 1 + (floor - THREAD + 1) * share ** 1.45
        x = MIDDLE + (1 if strays > 0 else 0) + round(strays * share)
        long = 1 + round(share * 2)
        for row in range(int(y) - long + 1, int(y) + 1):
            # every third is a clot, two grains wide
            for column in (x, x + 1) if i % 3 == 1 else (x,):
                if 0 <= row < floor and 0 <= column < WIDE:
                    values[row, column] = (*SAND[shade], 205 - 80 * share)


def cone(values):
    foot = values.shape[0] - 1
    for row, (left, right) in enumerate(((-6, 7), (-4, 5), (-2, 3), (0, 1))):
        for x in range(left, right + 1):
            shade = SAND[0] if x <= left + 1 or row == 3 else SHADE if x >= right - 1 else SAND[1]
            values[foot - row, MIDDLE + x] = (*shade, 255 if row else 225)


def bounce(values, frame, thick):
    """what the cone throws up: grains that hop to both sides and die"""
    foot = values.shape[0] - 4
    for i in range(round(7 * thick)):
        age = (frame + i * 3) % FLOW
        side = -1 if i % 2 else 1
        x = MIDDLE + side * (1 + round(age * (0.7 + 0.12 * (i % 3))))
        y = foot - round(age * (5 - age) * 0.55 * (0.7 + 0.2 * (i % 3)))
        if 0 <= x < WIDE and age < 7:
            values[min(y, foot + 1), x] = (*SAND[i % 2], 215 - age * 24)


def puff(values, frame, thick):
    """dust that lifts off the cone, widens and is gone, one breath after the other"""
    foot = values.shape[0] - 3
    for start in (0, FLOW // 2):
        age = (frame + start) % FLOW
        reach, up = 3 + age * 0.7, 1 + age // 2
        for x in range(-round(reach), round(reach) + 1):
            for row in range(up, up + 3 - abs(x) // 3):
                if (x * 3 + row * 5 + start) % 4 and row >= 0:
                    values[foot - row, MIDDLE + x] = (*SAND[int(row > 2)], (124 - age * 14) * thick)


def frame_of(tall, seed, frame, rows=None):
    """`rows` as shares of its height: the stretch of the fall that has sand in it"""
    values = np.zeros((tall, WIDE, 4), float)
    first, last = rows or (0, 1)
    if last > first:
        fall_of(values, frame % FLOW, tall, seed)
        values[:round(first * tall)] = 0
        values[round(last * tall):] = 0

    if last >= 1:
        puff(values, frame, 1 if first == 0 else 0.6)

    cone(values)
    if last >= 1:
        bounce(values, frame, 1 if first == 0 else 0.5)

    return image(values)


def sand_fall(tall, seed):
    runs = [frame_of(tall, seed, frame) for frame in range(FLOW)]
    starts = [frame_of(tall, seed, frame + 4, (0, (frame + 0.6) / STEPS)) for frame in range(STEPS)]
    stops = [frame_of(tall, seed, frame, ((frame + 0.5) / STEPS, 1)) for frame in range(STEPS)]

    return [*runs, *starts, *stops, frame_of(tall, seed, 0, (0, 0))]
