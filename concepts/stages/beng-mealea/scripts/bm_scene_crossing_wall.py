"""What is left of the temple's outer wall behind the landing: big squared stones, no two of one size, laid
dry and worn round at their corners. The sun takes each on its upper left, its lower right goes cool; a
moulded course runs through them; its broken end steps down to the water."""
import numpy as np

from bm_art import without_specks
from bm_kit_matter import noise
from bm_scene_crossing_parts import aired
from bm_scene_crossing_tower import greened, in_stone

# each course: how tall it is, how far out from the post its broken end lies, how long its stones are, how
# much of its last stone's upper corner is gone (across, down), whether it is the moulded one
COURSES = (
    (9, 23, (10, 17), (7, 5), False), (6, 30, (7, 12), (2, 2), False), (14, 47, (17, 26), (9, 8), False), (7, 41, (12, 19), (0, 0), True),
    (12, 63, (13, 24), (6, 4), False), (7, 57, (8, 13), (2, 3), False), (16, 82, (20, 31), (11, 7), False), (11, 76, (12, 20), (3, 3), False),
)
# the moulded course's rows, from its upper fillet down
MOULDED = (6.5, 5.0, 3.0, 5.5, 5.0, 4.0, 2.0)
TONES = (5.5, 5.0, 4.0, 4.5, 5.5, 3.5, 5.0, 6.0, 4.5)
JOINT = 2.0


def worn_off(across, down, box, corners):
    """Where a stone's own corners are gone: (upper left, upper right, lower right), in pixels."""
    left, top, right, foot = box
    from_left, from_right = across - left, right - 1 - across
    from_top, from_foot = down - top, foot - 1 - down

    return (from_left + from_top < corners[0]) | (from_right + from_top < corners[1]) | (from_right + from_foot < corners[2])


def stone(tones, box, tone, grain, corners):
    """One of them: a lit edge above and at its left, broken where it is worn; a face that turns away from
    the sun in two uneven steps; a dry joint under it and at its right that closes here and there."""
    left, top, right, foot = box
    down, across = np.mgrid[top:foot, left:right]
    mark = grain[top:foot, left:right]
    away = (across - left) / (right - left) * 0.5 + (down - top) / (foot - top) * 0.62 + mark * 0.42
    face = tone - 0.5 * (away > 0.62) - 1.0 * (away > 0.9) + 0.5 * (away < 0.12)
    face = np.where((down == top + 0) & (mark > -0.5), tone + 1.5, face)
    face = np.where((across == left) & (down > top) & (mark < 0.42), tone + 0.8, face)
    closed = mark > 0.34
    face = np.where((down == foot - 1) & ~closed, JOINT, np.where((across == right - 1) & ~closed, JOINT + 0.5, face))
    face[worn_off(across, down, box, corners)] = JOINT
    tones[top:foot, left:right] = np.minimum(face, 7)


def moulded(tones, box, grain):
    """The one course that is carved: fillets along it, chipped off in places."""
    left, top, right, foot = box
    for row in range(top, foot):
        chipped = grain[row, left:right] > 0.36
        tones[row, left:right] = np.where(chipped, 4.0, MOULDED[row - top])

    tones[top + 1:foot, right - 1] = JOINT + 0.5


def broken(tones, box, bite, random):
    """The upper corner of a course's last stone gone, the raw stone inside it in the light."""
    _, top, right, foot = box
    across, deep = bite
    for down in range(deep):
        edge = right - max(1, round(across * (1 - (down / deep) ** 1.5) + random.uniform(-0.9, 0.9)))
        tones[top + down, edge:right] = np.nan
        tones[top + down, edge - 2:edge] = 6.0, 6.5

    tones[foot - 1, right - 1] = np.nan


def lengths(first, reach, sizes, random):
    """Where one stone of a course ends and the next begins, the last of them never a sliver."""
    joints = [first - int(random.integers(0, 8))]
    while joints[-1] < first + reach - sizes[0]:
        joints.append(joints[-1] + int(random.integers(*sizes)))

    joints[-1] = first + reach

    return zip(joints, joints[1:])


def stained(tones, first, random):
    """Dark runs under the ledges, where the rain comes down off them."""
    solid = ~np.isnan(tones)
    for _ in range(13):
        x, wide, long = first + int(random.integers(2, 78)), int(random.integers(1, 4)), int(random.integers(9, 26))
        column = np.flatnonzero(solid[:, x])
        if not len(column):
            continue

        for down in range(long):
            row, thin = int(column[0]) + 1 + down, wide - (down > long * 0.6)
            if row < tones.shape[0] and tones[row, x] > 2.6:
                tones[row, x:x + max(1, thin)] -= 0.5 + 0.5 * (down < long * 0.4)


def wall(tones, first, top, foot, random):
    """From the post's edge `first` on, down from the row `top`."""
    grain = noise(tones.shape[::-1], (6, 4), 21)
    picks = 0
    for tall, reach, sizes, bite, is_moulded in COURSES:
        low = min(foot, top + tall)
        for left, right in lengths(first, reach, sizes, random):
            box = (max(first, left), top, right, low)
            if is_moulded:
                moulded(tones, box, grain)
            else:
                stone(tones, box, TONES[picks % len(TONES)], grain, [int(size) for size in random.integers(0, 4, 3)])

            picks += 1
            if right == first + reach:
                broken(tones, box, bite, random)

        top = low

    stained(tones, first, random)


def heap(wide, tall, seed):
    """What came down of it, further back: great stones thrown on each other, the lower before the upper."""
    random = np.random.default_rng(seed)
    tones = np.full((tall + 8, wide), np.nan)
    grain = noise(tones.shape[::-1], (6, 4), seed)
    for row in range(5, tall + 1, 6):
        reach = wide / 2 * np.clip(row / tall, 0, 1) ** 0.75
        x = wide * 0.46 - reach + random.uniform(0, 6)
        while x < wide * 0.46 + reach - 7:
            own, high = int(random.integers(10, 23)), int(random.integers(7, 12))
            top = row + int(random.integers(-2, 3))
            box = (max(0, round(x)), top, min(wide, round(x) + own), min(tall + 8, top + high))
            stone(tones, box, TONES[int(random.integers(len(TONES)))], grain, [int(size) for size in random.integers(1, 6, 3)])
            x += own - int(random.integers(0, 4))

    # none lies by itself on the air
    return aired(without_specks(in_stone(tones, greened(tones, seed, 0.3)), 400), 0.2)
