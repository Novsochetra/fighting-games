"""The raiders' lookout on the Ravine's rim (`decks/sp-ra-lookout-64.png`): a floor of poles 48 over the ground on
two stands of three thin ones, each three lashed where they cross and splayed to feet of their own heights, one
brace from stand to stand. And their shelter under it (`dress/ra-shelter.png`): old ochre cloth over a pole, faded.
"""
import numpy as np

from sp_dress_kit import grounded
from sp_layers_west_kit import image

WIDE, TALL = 68, 51
POLE = np.array([(236, 206, 144), (198, 162, 102), (146, 112, 74), (76, 72, 66)], float)
ROPE = np.array([(226, 206, 160), (150, 116, 78), (86, 70, 60)], float)
EDGE = np.array([32, 42, 50], float)
# from faded cloth in the sun to what lies in its folds, and the ground's shade under it
CLOTH = np.array([(48, 60, 66), (92, 82, 70), (138, 110, 72), (176, 140, 86), (206, 170, 110), (232, 202, 146)], float)
# the pole, the foot's x and row, the head's x and row: the farthest of each three first
STANDS = [
    [((28, 47), (11, 6)), ((4, 50), (22, 6)), ((15, 49), (18, 6))],
    [((62, 48), (46, 6)), ((40, 46), (55, 6)), ((52, 50), (50, 6))],
]
BRACE = ((26, 40), (46, 15))
LASHED = [(17, 14), (50, 14)]
STONE = np.array([(204, 156, 110), (146, 98, 72), (70, 70, 70)], float)


def pole(values, ends, chance, dim=0):
    """three rows thick, lit on its upper left, a ring at every node"""
    (x0, y0), (x1, y1) = ends
    steps = max(abs(x1 - x0), abs(y1 - y0))
    node = int(chance.integers(4, 9))
    level = abs(x1 - x0) > abs(y1 - y0)
    for i in range(steps + 1):
        x, y = round(x0 + (x1 - x0) * i / steps), round(y0 + (y1 - y0) * i / steps)
        for across in range(-1, 4):
            row, column = (y + across, x) if level else (y, x + across)
            if not (0 <= row < TALL and 0 <= column < WIDE):
                continue

            if across in (-1, 3):
                if values[row, column, 3] == 0 or across == 3:
                    values[row, column] = (*EDGE, 255)

                continue

            step = across + dim + (1 if i == node else -1 if i == node + 1 else 0)
            values[row, column] = (*POLE[int(np.clip(step, 0, 3))], 255)

        if i > node:
            node += int(chance.integers(8, 13))


def lashing(values, x, y):
    """turns of rope both ways over the crossing, their ends left hanging"""
    for dy in range(-3, 4):
        for dx in range(-3, 5 - abs(dy) // 3):
            if (dx + dy) % 3 != 2:
                values[y + dy, x + dx] = (*ROPE[0 if dx < 0 else 1], 255)
            else:
                values[y + dy, x + dx] = (*ROPE[2], 255)

    for down, dx in ((4, 1), (5, 1), (6, 2), (7, 2), (4, -1), (5, -2)):
        values[y + down, x + dx] = (*ROPE[1], 255)


def floor(values, chance):
    """poles laid side by side, seen from their sawn ends, over two that carry them"""
    for x in range(3, WIDE - 4):
        for down, tone in enumerate((1, 2, 3)):
            values[6 + down, x] = (*POLE[tone], 255)

        values[9, x] = (*EDGE, 255)

    x = 0
    while x < WIDE:
        wide = min(int(chance.choice((4, 5, 5, 6))), WIDE - x)
        long = int(chance.integers(0, 2))
        for column in range(x, x + wide):
            for row in range(1, 6 + long):
                last, first = column == x + wide - 1, column == x
                step = (0 if row == 1 else 1 if row < 4 else 2) + (1 if last else 0) - (1 if first and row > 1 else 0)
                values[row, column] = (*POLE[int(np.clip(step, 0, 3))], 255)

            values[6 + long, column] = (*EDGE, 255)

        # the hollow of the cane
        if wide > 4:
            values[3, x + wide // 2] = values[3, x + wide // 2 - 1] = (*POLE[3], 255)

        x += wide


def lookout():
    values, chance = np.zeros((TALL, WIDE, 4), float), np.random.default_rng(12)
    for stand in STANDS:
        for ends in stand[:2]:
            pole(values, ends, chance, dim=1)

    pole(values, BRACE, chance, dim=1)
    for stand in STANDS:
        pole(values, stand[2], chance)

    for x, y in LASHED:
        lashing(values, x, y)

    floor(values, chance)

    return image(values)


def shelter():
    """cloth over a sagging pole on two forked sticks, seen from its side: folds from the pole down, a patch, its
    foot held by stones, the open end dark"""
    values, chance = np.zeros((30, 58, 4), float), np.random.default_rng(5)
    drift = np.cumsum(chance.choice((-1, 0, 0, 1), 30))
    for x in range(1, 57):
        share = (x - 1) / 55
        # its two ends slope out from the pole's, and the pole sags between
        ridge = 6 + round(3.2 * (1 - (2 * share - 1) ** 2)) if 9 <= x <= 46 else 6 + round(23 * ((9 - x) / 9 if x < 9 else (x - 46) / 11))
        for y in range(ridge, 29 - (x * 7 % 5 == 0)):
            down = (y - ridge) / 23
            spread = (x - 28) / (1 + 0.32 * down)
            fold = np.sin(spread * 0.62 + drift[y] * 0.05) + 0.55 * np.sin(spread * 1.7 + 1)
            tone = 3.5 + 1.1 * fold * (0.35 + 0.65 * down) - 1.2 * share - 0.7 * down
            tone = 4.6 - share if y - ridge < 2 else tone
            tone = tone - 2.6 if x < 9 and y - ridge > 1 else tone
            values[y, x] = (*CLOTH[int(np.clip(round(tone), 0, 5))], 255)

    # a patch sewn on with long stitches
    for y in range(15, 22):
        for x in range(30, 38):
            stitched = (y in (15, 21) and x % 2 == 0) or (x in (30, 37) and y % 2 == 0)
            values[y, x] = (*CLOTH[1 if stitched else 4 if y < 18 else 3], 255)

    for x, top in ((9, 0), (46, 1)):
        for y in range(top, 8):
            values[y, x:x + 2] = [(*POLE[1], 255), (*POLE[3], 255)]

        values[top:top + 2, x - 1] = values[top, x + 2] = (*POLE[2], 255)

    for x, wide in ((3, 6), (22, 5), (41, 6), (51, 5)):
        for column in range(wide):
            for up in range(3 if 0 < column < wide - 1 else 2):
                values[29 - up, x + column] = (*STONE[min(2, 2 - up + (column > wide - 3))], 255)

    return image(values)


def build():
    return {'ra-shelter': grounded(shelter(), 'ra', 'ra-shelter')}
