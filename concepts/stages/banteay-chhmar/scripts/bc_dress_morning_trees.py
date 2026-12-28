"""Two trees no painting gives, drawn leaf by leaf: the old tamarind that leans over the dike with its
roots out, and the fig of the lotus shore with its roots hanging in the air. Light from the upper
left, four flat greens, never emerald.
"""
import numpy as np

from bc_dress_morning_tools import canvas, finished, hexed, pole

LEAVES = ('#1e3430', '#34524a', '#5c7a3c', '#9aa844', '#ccc862')
BARK = ('#241a20', '#5a3c34', '#8a6450', '#b89270')
PALE = ('#2a2428', '#6c5c54', '#a08c74', '#d4c098')


def leaf(pen, x, y, ink, lean):
    pen.line([(x, y), (x + 2, y + lean)], fill=hexed(ink))
    pen.point((x + 1, y + 1), fill=hexed(ink))


def clump(pen, middle, radii, chance):
    """One heap of leaves, every leaf a dab: the shaded ones first, the lit ones over them."""
    x, y = middle
    across, down = radii
    pen.ellipse((x - across * 0.55, y - down * 0.45 + 2, x + across * 0.55, y + down * 0.6 + 2), fill=hexed(LEAVES[0]))
    dabs = []
    for _ in range(int(across * down * 1.15)):
        side, up = chance.uniform(-1.15, 1.15), chance.uniform(-1.15, 1.1)
        if side * side + up * up <= 1.3:
            dabs.append((-(side * 0.55 + up) + chance.uniform(-0.45, 0.45), side, up))

    for lit, side, up in sorted(dabs):
        tone = int(np.clip((lit + 1.0) * 1.9, 0, 4))
        leaf(pen, int(x + side * across), int(y + up * down), LEAVES[tone], int(chance.integers(-1, 2)))


def crown(pen, clumps, seed):
    chance = np.random.default_rng(seed)
    # the lower clumps first, so that each upper one lays its shade on what is under it
    for x, y, across, down in sorted(clumps, key=lambda each: -each[1]):
        clump(pen, (x, y), (across, down), chance)


def roots(pen, base, foot, spread, inks):
    for reach, bend, width in spread:
        pole(pen, [(base, foot - 14), (base + reach // 3, foot - 8 + bend), (base + reach * 2 // 3, foot - 3),
                   (base + reach, foot)], inks, width)


def tamarind():
    """It leans to the left, over whatever lies before it."""
    picture, pen = canvas(150, 128)
    foot = 127
    roots(pen, 96, foot, ((-42, -3, 3), (-22, 2, 4), (20, -2, 4), (38, 1, 2), (4, 0, 5)), BARK)
    pole(pen, [(97, foot - 8), (94, 96), (84, 76), (70, 62), (60, 50)], BARK, 11)
    pole(pen, [(90, 84), (100, 66), (112, 52), (124, 46)], BARK, 6)
    pole(pen, [(74, 66), (52, 56), (32, 52), (20, 54)], BARK, 5)
    pole(pen, [(62, 52), (58, 36), (62, 24)], BARK, 4)
    pole(pen, [(108, 56), (104, 36), (96, 30)], BARK, 3)
    for y in (108, 92, 80):
        pen.line([(96 - (foot - y) // 5, y), (94 - (foot - y) // 5, y - 7)], fill=hexed(BARK[1]))

    crown(pen, ((22, 50, 18, 10), (38, 34, 19, 12), (62, 22, 20, 13), (86, 14, 18, 11), (104, 28, 19, 12),
                (126, 42, 18, 11), (137, 57, 10, 7), (78, 38, 17, 10), (12, 61, 9, 6), (48, 50, 13, 8),
                (110, 55, 13, 8), (54, 30, 12, 8)), 7)
    pen.ellipse((98, 93, 100, 98), fill=hexed(BARK[0]))
    pen.line([(101, 93), (101, 98)], fill=hexed(BARK[3]))
    for x, y in ((93, 106), (95, 90), (90, 97), (91, 80), (81, 73), (74, 68), (64, 57), (99, 113), (87, 90),
                 (101, 104), (104, 72), (41, 53)):
        pen.line([(x, y), (x - 1, y - 4)], fill=hexed(BARK[1]))
        pen.point((x + 1, y - 2), fill=hexed(BARK[3]))
    # the long leaves and pods that trail from its lowest boughs
    for x, top, long in ((14, 66, 9), (33, 62, 14), (55, 62, 8), (116, 60, 11), (136, 62, 7)):
        pen.line([(x, top), (x + 1, top + long)], fill=hexed(LEAVES[1]))
        for y in range(top + 2, top + long, 3):
            leaf(pen, x - 1 + (y % 2), y, LEAVES[2 + (y % 2)], 1)

    return [finished(picture)]


def air_fig():
    """A broad low fig: many stems, roots let down like ropes."""
    picture, pen = canvas(128, 112)
    foot = 111
    roots(pen, 60, foot, ((-34, -2, 3), (-16, 1, 3), (26, -3, 3), (40, 1, 2)), PALE)
    for path, width in (([(56, foot - 6), (50, 84), (40, 66), (26, 54)], 6),
                        ([(62, foot - 6), (64, 76), (62, 52), (56, 36)], 8),
                        ([(68, foot - 8), (78, 80), (92, 62), (104, 54)], 5),
                        ([(62, 70), (76, 52), (80, 36)], 4)):
        pole(pen, path, PALE, width)

    for x, top, low in ((30, 56, 104), (37, 62, 111), (92, 62, 111), (99, 56, 92), (48, 66, 111)):
        pen.line([(x, top), (x + 1, (top + low) // 2), (x, low)], fill=hexed(PALE[1]))
        pen.line([(x - 1, top), (x, (top + low) // 2)], fill=hexed(PALE[2]))

    for path, width in (([(60, foot - 2), (66, 90), (57, 72), (66, 56), (60, 42)], 3),
                        ([(52, foot - 1), (58, 92), (68, 78), (60, 62)], 2),
                        ([(72, foot - 2), (66, 88), (74, 70), (86, 62)], 2)):
        pole(pen, path, PALE, width)

    crown(pen, ((20, 52, 17, 10), (34, 36, 18, 12), (56, 22, 21, 13), (80, 18, 17, 11), (96, 34, 19, 12),
                (110, 50, 14, 9), (62, 38, 18, 11), (18, 64, 8, 6), (112, 62, 9, 6), (42, 50, 12, 8)), 19)

    return [finished(picture)]


def pieces():
    return {'br-tree': tamarind(), 'cw-tree': air_fig()}
