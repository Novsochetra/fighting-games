"""The niche in the enclosure's wall that a fig root holds (`dress/fi-root-niche.png`, 60 x 74): the root of a young
fig on the crest (`fi-seedling`, laid over its top) comes down, parts round a corbelled hole in the brick, meets again under its sill and stands on the floor.
On the sill burns a clay lamp under a pierced lid, two figs beside it. `held()` is the same for the fall past the
cellar (`sp_ride_fall_room.py`).

    python3 sp_zone_fig_hold.py [--look]
"""
import numpy as np
from PIL import Image

from sp_dress_kit import dice, save
from sp_zone_fig_draw import BARK, blank, dot, looked, only_looking
from sp_zone_fig_ledge import DEEP, bent, layered
from sp_zone_fig_niches import FLAME, JOINT, back_wall, frame

SIZE = (60, 74)
# the young fig's own foot takes this much of the picture's top
CREST = 8
LAMP = (29, 41 + CREST)
SILL = 48 + CREST
LID = [(222, 160, 104), (188, 122, 78), (146, 90, 64), (102, 70, 60), (64, 58, 60)]
STONE = [(214, 190, 146), (176, 152, 112), (138, 120, 92), (92, 88, 78), (54, 62, 66)]
FIG = [(238, 150, 86), (196, 92, 60), (138, 62, 54)]
GLOW = np.array((255, 176, 92), float)

# never two limbs alike, one each side: a root with two arms and two legs would stand there as a figure
GREAT = [(45, 3, 3), (44, 6, 4.4), (42, 10, 5), (41, 14, 5.2), (44, 23, 4.6), (49, 33, 4), (47, 45, 3.6), (50, 56, 3.6), (47, 65, 3.8), (49, 73, 4)]
OVER = [(41, 14, 4), (33, 19, 3.5), (22, 21, 3.2), (14, 26, 3), (10, 36, 2.7), (12, 47, 2.5), (8, 58, 2.2), (9, 66, 2), (5, 73, 1.6)]
NET = [
    [(11, 44, 1.9), (16, 55, 1.9), (24, 61, 2), (35, 62, 2), (46, 68, 1.8)],
    [(9, 58, 1.5), (15, 65, 1.4), (24, 68, 1.2), (28, 73, 0.9)],
    [(34, 62, 1.4), (37, 68, 1.2), (34, 73, 0.9)],
]
TOES = [[(50, 58, 2.2), (54, 66, 1.8), (57, 73, 1.2)], [(47, 65, 2.4), (42, 70, 1.7), (38, 73, 1)]]
BEHIND = [
    [(44, 4, 2), (37, 6, 1.6), (31, 5, 1.2), (24, 8, 0.7)],
    [(45, 10, 2), (54, 14, 1.7), (58, 23, 1.3), (59, 34, 0.8)], [(30, 19, 1.8), (20, 14, 1.6), (9, 15, 1.3), (1, 20, 0.9)],
    [(12, 32, 1.6), (5, 39, 1.3), (3, 48, 0.8)],
]
STRANDS = [[(24, 22, 1), (23, 31, 0.7), (25, 37, 0.5)], [(36, 21, 1), (37, 30, 0.6), (36, 34, 0.5)]]


def hole(rng):
    """the brick of its jambs and its stepped head, the lamplit wall at its back"""
    values = blank(*SIZE)
    back_wall(values, (18, CREST + 24, 41, SILL), LAMP)
    back_wall(values, (22, CREST + 20, 37, CREST + 24), LAMP)

    jambs = [(left - (i % 2), CREST + 24 + i * 5, wide - (i % 2) * (left < 20), 4) for left, wide in ((12, 6), (41, 6)) for i in range(5)]
    head = [(x, CREST + y, 7, high) for x, y, high in ((15, 20, 3), (37, 20, 3), (18, 16, 3), (26, 15, 4), (34, 16, 3))]
    frame(values, [*jambs, *head], rng)
    for x in range(18, 41):
        for row in range(2):
            y = CREST + (24 if x < 22 or x >= 37 else 20) + row
            values[y, x, :3] = values[y, x, :3] * (0.62 + 0.18 * row)

    return values


def sill(values, rng):
    for x in range(13, 46):
        for row in range(4):
            tone = row + (x > 38) + int(rng.random() < 0.12)
            dot(values, x, SILL + row, STONE[min(4, tone)])

    for x, row in ((24, 1), (24, 2), (25, 3), (37, 0), (37, 1), (36, 2)):
        dot(values, x, SILL + row, JOINT)


def lamp(values):
    """a saucer, a domed lid with three slits the flame is seen through, a knob on top"""
    middle, foot = LAMP[0], SILL - 1
    halves = (1, 1, 2, 4, 5, 6, 6, 6, 6, 6, 6, 5)
    for up, half in enumerate(reversed(halves)):
        y = foot - 2 - up
        for dx in range(-half, half + 1):
            turn = (dx + half * 0.35) / (half + 0.5)
            tone = 0 if -0.35 < turn < 0.1 else 1 if turn < 0.45 else 2 if turn < 0.85 else 3
            dot(values, middle + dx, y, LID[tone if dx > -half else 2])

    for slit in (-3, 0, 3):
        for y in range(foot - 9, foot - 3):
            high = foot - 4 - y
            dot(values, middle + slit, y, FLAME[2] if 0 < high < 4 or slit == 0 and high < 5 else FLAME[1])
            dot(values, middle + slit + 1, y, FLAME[0])

    for dx in range(-8, 9):
        dot(values, middle + dx, foot - 1, LID[0 if dx < 2 else 1 if dx < 6 else 2])
        if abs(dx) < 7:
            dot(values, middle + dx, foot, LID[3])


def figs(values):
    for cx in (21, 38):
        for dy, half in enumerate((0, 1, 2, 2, 1)):
            for dx in range(-half, half + 1):
                tone = 0 if dx + dy < 1 else 1 if dx + dy < 4 else 2
                dot(values, cx + dx, SILL - 5 + dy, FIG[tone])

        dot(values, cx, SILL - 6, STONE[3])


def warmed(values, reach=22):
    """the roots' inner sides take the lamp's colour in three whole steps, nearest first"""
    y, x = np.mgrid[0:values.shape[0], 0:values.shape[1]]
    away = np.hypot(x - LAMP[0], (y - LAMP[1]) * 0.9)
    lit = np.select([away < reach * 0.6, away < reach * 0.8, away < reach], [0.42, 0.26, 0.12], 0)
    light = values[..., :3].mean(axis=2) / 255
    solid = values[..., 3] > 0
    share = (lit * np.clip(light + 0.25, 0, 1))[..., None]
    values[..., :3] = np.where(solid[..., None], values[..., :3] * (1 - share) + GLOW * share, values[..., :3]).round()

    return values


def furrowed(values, points, rng, sides=(-0.45, 0.05, 0.45)):
    """a thick root's bark is split along it: broken dark lines that keep their place across it, a lit lip on some"""
    line = bent(points, 14)
    for side in sides:
        split, left = False, 0
        for (x0, y0, wide), (x1, y1, _) in zip(line, line[1:]):
            if left == 0:
                split, left = not split, int(rng.integers(4, 14))

            left -= 1
            long = max(0.1, np.hypot(x1 - x0, y1 - y0))
            x, y = round(x0 - (y1 - y0) / long * side * wide), round(y0 + (x1 - x0) / long * side * wide)
            if split and 0 <= y < SIZE[1] and 0 < x < SIZE[0] and values[y, x, 3]:
                values[y, x, :3] = BARK[3]
                values[y, x - 1, :3] = BARK[0 if side < 0 else 1]


def held():
    rng = dice('fi-root-niche')
    out = layered(SIZE, 'fi-root-niche-far', [(DEEP, BEHIND)])
    values = hole(rng)
    sill(values, rng)
    lamp(values)
    figs(values)

    out.alpha_composite(Image.fromarray(values, 'RGBA'))

    roots = layered(SIZE, 'fi-root-niche-near', [(BARK, STRANDS), (BARK, NET), (BARK, [OVER]), (BARK, [*TOES, GREAT])])
    bark = np.asarray(roots).copy()
    furrowed(bark, GREAT, rng)
    furrowed(bark, OVER, rng, (0.1,))
    out.alpha_composite(Image.fromarray(warmed(bark), 'RGBA'))

    return out


def main():
    made = {'fi-root-niche': held()}
    looked(made, 12, (112, 84, 66, 255))
    if not only_looking():
        save(made['fi-root-niche'], 'fi-root-niche')

    print(made['fi-root-niche'].size)


if __name__ == '__main__':
    main()
