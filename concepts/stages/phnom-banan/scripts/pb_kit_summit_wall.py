"""The courses under the five towers: laterite cut by hand, no two courses of one height and no two stones
of one length, some stones two courses tall, here and there a run of grey sandstone put in to mend it.
Every stone is worn round and stands a little out or in; the evening is on its left and upper edges.
"""
import numpy as np

from pb_kit_cave_flow import rows_since
from pb_kit_cave_matter import noise

COURSES = (13, 9, 17, 11, 15, 10, 19, 12, 9, 16, 11, 14)
LENGTHS = (11, 14, 18, 22, 27, 33, 41)


def courses_of(height, random):
    """The heights of the courses, one after the other, that fill the sheet to its last row."""
    out, left = [], height
    while left:
        tall = int(random.choice(COURSES))
        tall = left if left - tall < 8 else tall
        out.append(tall)
        left -= tall

    return out


def joints_of(width, over, random):
    """Where the stones of a course end: never within five pixels of a joint of the course over it."""
    while True:
        ends = np.cumsum(random.choice(LENGTHS, 60))
        ends = ends[ends < width - 10] + int(random.integers(0, 12))
        ends = np.append(ends[(ends > 10) & (ends < width - 10)], width)
        clear = [end for end in ends if end == width or all(abs(end - other) > 4 for other in over)]
        if len(clear) > width / 34:
            return clear


def laid(size, seed):
    """Which stone each pixel is of. Course lines wander, ends lean, and one stone in nine goes down
    through the course under it too."""
    width, height = size
    random = np.random.default_rng(seed)
    flat, over, top, number = np.zeros((height, width), int), [], 0, 0
    tall = []
    for deep in courses_of(height, random):
        joints, start = joints_of(width, over, random), 0
        for end in joints:
            number += 1
            flat[top:top + deep, start:end] = number
            if random.random() < 0.11 and end - start < 26 and top + deep < height - 24:
                tall.append((slice(top, top + deep + int(random.integers(8, 15))), slice(start, end), number))
            start = end
        over, top = joints, top + deep
    for rows, columns, one in tall:
        flat[rows, columns] = one

    y, x = np.mgrid[0:height, 0:width]
    down = (noise(size, (64, 40), seed + 1) * 1.7 + noise(size, (11, 9), seed + 2) * 0.7).round().astype(int)
    across = (noise(size, (30, 11), seed + 3) * 1.5).round().astype(int)

    return flat[(y + down) % height, (x + across) % width]


def edges_of(stone):
    """How far each pixel is from its stone's upper, lower, left and right edge."""
    up = rows_since(stone != np.roll(stone, 1, 0))
    down = rows_since((stone != np.roll(stone, -1, 0))[::-1])[::-1]
    left = rows_since((stone != np.roll(stone, 1, 1)).T).T
    right = rows_since((stone != np.roll(stone, -1, 1)).T[::-1])[::-1].T

    return dict(up=up, down=down, left=left, right=right)


def worn(stone, edges, seed, base=3.7):
    """The tones of the courses, and which of them are joint rather than stone."""
    size, random = stone.shape[::-1], np.random.default_rng(seed)
    own, stand, bow = (random.normal(0, 0.42, stone.max() + 1)[stone], random.uniform(0, 1, stone.max() + 1)[stone],
                       random.uniform(0, 1, stone.max() + 1)[stone])
    up, down, left, right = (edges[name] for name in ('up', 'down', 'left', 'right'))

    tones = base + own + noise(size, (90, 70), seed + 1) * 0.55 + noise(size, (4, 3), seed + 2) * 0.45
    tones += np.interp(up, (0, 1, 2, 5), (1.5, 0.8, 0.3, 0)) * (0.45 + stand * 1.2) + np.interp(left, (0, 1, 2), (1.2, 0.6, 0)) * (0.35 + stand * 1.2)
    tones -= np.interp(down, (1, 2, 3, 6), (1.3, 0.8, 0.4, 0)) * (0.5 + stand * 0.7) + np.interp(right, (1, 2, 4), (1.0, 0.5, 0)) * (0.4 + stand * 0.7)

    # one stone in three stands proud and takes the low sun along its upper and its left edge
    tones += (stand > 0.66) * (np.interp(up, (0, 1), (1.1, 0)) + np.interp(left, (0, 1), (1.3, 0)))

    corner = np.minimum(up, down) + np.minimum(left, right)
    bitten = np.minimum(np.minimum(up, down), np.minimum(left, right)) + noise(size, (5, 4), seed + 3) * 1.5
    joint = (down == 0) | (right == 0) | (corner < 1.4 + bow * 1.6) | (bitten < -0.35)
    deep = 0.9 + noise(size, (26, 14), seed + 4) * 1.1

    return np.where(joint, np.clip(deep, 0.2, 2.2), tones), joint


def pitted(tones, joint, where, seed):
    """Laterite is full of small holes: a dark pixel or two with a lit one under it, thick on some
    stones and thin on others."""
    size, random = tones.shape[::-1], np.random.default_rng(seed)
    thick = np.clip(noise(size, (30, 22), seed + 1) * 0.05 + 0.028, 0.004, 0.07)
    hole = (random.uniform(0, 1, tones.shape) < thick) & where & ~joint & ~np.roll(joint, -1, 0)
    wide = hole | (np.roll(hole, 1, 1) & (random.uniform(0, 1, tones.shape) < 0.45) & ~joint)
    out = np.where(wide, tones - 1.5, tones)

    return np.where(np.roll(wide, 1, 0) & ~wide & ~joint, out + 0.8, out)
