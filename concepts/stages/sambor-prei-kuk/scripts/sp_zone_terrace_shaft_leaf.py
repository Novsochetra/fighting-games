"""The two stone leaves of the false door the last hoist passes (sp_zone_terrace_shaft_door.py): each a panel sunk in
its frame with lozenges up its middle, and the band with its bosses standing out where they meet. Every tone is a
number of steps from the wall's own light there.
"""

BOSS = ['..1..', '.123.', '12333', '.133.', '..3..']
# how far down the split has gone, column by column
FALL = [0, 0, 1, 1, 2, 4, 5, 5, 6, 8, 9, 9, 10, 10, 11, 13, 14, 14, 15, 17, 18]
CARVED = {'1': 2.0, '2': 0.7, '3': -0.9, '.': -2.6}


def leaves(door, box):
    """the two stone leaves, each a sunk panel in a frame, and the band with its bosses standing out where they meet"""
    left, top, right, foot = box
    middle = (left + right) // 2
    for y in range(top, foot):
        for x in range(left, right):
            side = min(x - left, right - 1 - x)
            within = abs(x - middle)
            if within <= 4:
                step = {4: -2.8, 3: -1.2}.get(within, 0.9) if x > middle else {4: -0.4, 3: 1.9}.get(within, 0.9)
            else:
                step = panel(side, y - top, foot - 1 - y, x < middle)

            door.put(x, y, step)

    for y in range(top + 9, foot - 6, 14):
        for row, line in enumerate(BOSS):
            for column, mark in enumerate(line):
                if mark != '.':
                    door.put(middle - 2 + column, y + row, CARVED[mark] + 0.6)

    # the foot of one leaf split from it long ago
    for i, x in enumerate(range(right - 22, right - 1)):
        y = foot - 26 + FALL[i]
        door.put(x, y, -3.8)
        door.put(x, y + 1, 1.2 if i % 6 else -2.4)


def panel(side, down, up, left_leaf):
    """a leaf's frame, the panel sunk in it, and the raised frame of a smaller one inside that, lozenges up its middle"""
    edge = min(side, down, up)
    if edge < 4:
        return -0.5 if edge else -2.2

    if edge == 4:
        return -3.4 if down == 4 or (left_leaf and side == 4) else 0.6

    if edge in (7, 8):
        return -0.4 if edge == 7 else -2.9

    return lozenge(side - 13, (down - 8) % 18 - 9) if edge > 8 else -1.8


def lozenge(across, down):
    far = abs(across) + abs(down) * 0.7
    if far > 4.2:
        return -2.0

    return 0.4 if across + down < 0 and far > 1 else -3.0 if far > 3 or far < 1 else -0.9
