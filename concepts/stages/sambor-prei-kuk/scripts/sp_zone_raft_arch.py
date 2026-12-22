"""The openings through the Old Moat's embankment, each a culvert with a depth of its own: a stone reveal lit where it
faces the sun, a vault in cool shade, the far mouth's daylight at the end of it and that light broken on the
water inside. Called by sp_zone_raft.py.
"""
import numpy as np
from scipy import ndimage

from sp_layers_west_kit import image, rgba

VAULT = [(20, 40, 52), (28, 52, 64), (38, 64, 74), (52, 80, 86)]
REVEAL = [(74, 58, 58), (122, 86, 70), (172, 128, 92), (222, 190, 138)]
COOL = [(24, 46, 58), (40, 66, 76)]
DAY = [(206, 226, 216), (158, 184, 152), (120, 150, 122)]
WATER = [(30, 72, 82), (46, 100, 106), (84, 146, 144), (150, 200, 184), (228, 240, 208)]
# rows of water seen inside, and how much of the opening its far mouth is
POOL, FAR = 8, 0.42


def far_mouth(width, tall):
    """the culvert's other end, small and round-headed: its columns from the opening's left, its first and last row"""
    wide = round(width * FAR)
    left, high = round((width - wide) * 0.56), round((tall - POOL) * 0.62)
    top = tall - POOL - high

    return left, wide, top, tall - POOL


def in_mouth(x, y, mouth):
    left, wide, top, foot = mouth
    if not (left <= x < left + wide and top <= y < foot):
        return False

    inset = max(0, 3 - (y - top)) if y - top < 3 else 0

    return left + inset <= x < left + wide - inset


def vault_tone(x, y, width, seed):
    # its stones, a course every five rows, paler toward the mouth where the day creeps in
    course = y // 5
    joint = y % 5 == 4 or (x + course * 4 + seed) % 9 == 0
    near = 1 if x > width * 0.62 else 0

    return max(0, min(3, 1 + near - joint + (y % 5 == 0 and not joint)))


def pool_tone(x, down, mouth, seed):
    # level dashes: the far mouth's light in a broken column, the rest the dark of the vault
    left, wide, *_ = mouth
    wave = np.sin(x * 0.55 + down * 2.3 + seed) + np.sin(x * 0.21 - down * 1.1)
    if left - down // 2 <= x < left + wide + down // 2:
        return 4 if wave > 1.1 else 3 if wave > 0.1 else 2

    return 2 if wave > 1.25 else 1 if wave > -0.5 else 0


def reveal(values, inside, rows, columns, seed):
    """the thickness of the wall: its right side faces the sun and is lit course by course, its left one is cool,
    and under the lintel lies a line of shade"""
    for row in range(inside.shape[0]):
        seen = np.flatnonzero(inside[row])
        if not len(seen):
            continue

        y, course = rows.start + row, (row + seed) // 5
        joint = (row + seed) % 5 == 4
        for i in range(4):
            x = columns.start + seen[-1] - i
            tone = max(0, (2, 2, 1, 1)[i] + (course % 3 == 0) - 2 * joint + ((row + seed) % 5 == 0))
            values[y, x, :3] = REVEAL[min(3, tone)] if i < 3 or course % 2 else COOL[0]

        for i in range(2):
            values[y, columns.start + seen[0] + i, :3] = COOL[0 if joint or i else 1]

    under = inside & ~np.roll(inside, 1, axis=0)
    under[1:] |= under[:-1] & inside[1:]
    values[rows, columns][under, :3] = VAULT[0]


def ring(values, inside, rows, columns, solid):
    """the stones set round its head, wider than the wall's, each lit on its upper left and joined toward the middle"""
    reach = 5
    wide, tall = inside.shape[1], inside.shape[0]
    around = np.pad(inside, ((reach, 0), (reach, reach)))
    far = ndimage.distance_transform_edt(~around)

    ys, xs = np.mgrid[0:around.shape[0], 0:around.shape[1]].astype(float)
    ys, xs = ys - reach - tall * 0.62, xs - reach - (wide - 1) / 2
    part = (np.arctan2(-ys, xs) / np.pi * 8.2 + 0.3) % 1
    head = (far > 0) & (far <= 4.3) & (ys < 3)
    tone = 1.6 + (far > 3.3) * (xs < wide * 0.3) + (part > 0.72) * 0.7 - (xs > 0) * 0.7 - (part < 0.17) * 3
    for y, x in zip(*np.nonzero(head)):
        row, column = rows.start + y - reach, columns.start + x - reach
        if solid[row, column]:
            step = int(round(tone[y, x]))
            values[row, column, :3] = COOL[0] if step < 0 else REVEAL[min(3, step)]


def arched(picture, voids, openings, foot, lead):
    """`openings`: (its left side from the zone's wall, how wide, how tall), its shape as cut in `voids`"""
    values = rgba(picture)
    solid = (values[..., 3] > 0) & ~voids
    for number, (left, wide, tall) in enumerate(openings):
        rows, columns = slice(foot + 1 - tall, foot + 1), slice(left + lead, left + lead + wide)
        inside, mouth, seed = voids[rows, columns], far_mouth(wide, tall), number * 3 + 1
        for y, x in zip(*np.nonzero(inside)):
            down = y - (tall - POOL)
            if down >= 0:
                tone = WATER[pool_tone(x, down, mouth, seed)]
            elif in_mouth(x, y, mouth):
                # a far bank under the sky, its crowns lit from the left
                crest = mouth[2] + 4 + abs((x - mouth[0]) % 7 - 3) // 2
                tone = DAY[0 if y < crest else 1 if (x - mouth[0]) % 7 < 4 and y < crest + 4 else 2]
            else:
                tone = VAULT[vault_tone(x, y, wide, seed)]

            values[rows.start + y, columns.start + x] = (*tone, 255)

        reveal(values, inside, rows, columns, seed)
        ring(values, inside, rows, columns, solid)

    return image(values)
