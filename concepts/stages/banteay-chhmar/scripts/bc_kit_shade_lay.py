"""How the shaded kits' stones lie: `ashlar`, old blocks of every size fitted together (the gallery),
and `tumble`, the same wall after it fell in on itself (the heart). Both give `Stone`s in the order they
are laid, for a sheet that wraps both ways."""
import numpy as np

from bc_kit_shade_matter import noise
from bc_kit_shade_stones import Stone

UNIT = 4


def lengths(total, sizes, random):
    """Random lengths that fill `total` exactly."""
    out, left = [], total
    while left > 0:
        size = int(random.integers(sizes[0], sizes[1] + 1))
        size = left if left - size < sizes[0] else size
        out.append(size)
        left -= size

    return out


def lowest(heights):
    """The lowest stretch of a wall going up: its first unit and how wide it is to higher stones."""
    across, low = len(heights), heights.min()
    if (heights == low).all():
        return 0, across

    first = next(i for i in range(across) if heights[i] == low and heights[i - 1] != low)
    wide = 1
    while heights[(first + wide) % across] == low:
        wide += 1

    return first, wide


def next_block(room, left, beside, random, wides):
    """A block for a place `room` wide with `left` units to go to the wall's top. It often ends level
    with the one `beside` it, so the next one lies over both and no joint runs up."""
    least = wides[0]
    wide = room if room < least * 2 else int(random.choice(wides))
    wide = room if room - wide < least else wide
    talls = [max(2, round(wide * share)) for share in (0.4, 0.5, 0.6, 0.75)]
    tall = beside if 3 <= beside <= talls[-1] and random.random() < 0.6 else int(np.clip(random.choice(talls), 3, 7))
    tall = min(tall, int(left[:wide].min()))
    if left[0] <= 8:
        level = next((i for i in range(1, wide) if left[i] != left[0]), wide)
        wide, tall = level, int(left[0]) if left[0] <= 5 else int(left[0]) // 2

    return wide, max(1, tall)


def one_wall(size, random, wides):
    """Built up from its lowest place each time, from an uneven foot to the same foot a sheet higher."""
    across, down = size[0] // UNIT, size[1] // UNIT
    foot = np.concatenate([[int(step)] * wide for step, wide in zip(random.integers(0, 7, 99), lengths(across, (5, 11), random))])
    heights, top, boxes = foot.copy(), foot + down, []
    while (heights < top).any():
        first, room = lowest(np.where(heights < top, heights, 10 ** 6))
        columns = np.arange(first, first + room) % across
        wide, tall = next_block(room, (top - heights)[columns], int(heights[first - 1] - heights[first]), random, wides)
        boxes.append((first * UNIT, int(heights[first]) * UNIT, wide * UNIT, tall * UNIT))
        heights[columns[:wide]] += tall

    return boxes


def poor(boxes, size):
    """Slivers, and joints that run straight up past the height of two blocks."""
    joints = np.zeros((size[1] // UNIT, size[0] // UNIT), bool)
    for x, y, _, tall in boxes:
        joints[np.arange(y // UNIT, (y + tall) // UNIT) % len(joints), x // UNIT % joints.shape[1]] = True
    long = joints
    for step in range(1, 8):
        long = long & np.roll(joints, step, 0)

    return int(long.sum()) + 4 * sum(min(wide, tall) <= UNIT or wide * tall < 120 for *_, wide, tall in boxes)


def worn(box, spec, random):
    """A block in its place in a wall, a little out of true: no two joints alike."""
    x, y, wide, tall = box
    lean = lambda: tuple(random.uniform(-spec['lean'], spec['lean'], 4))
    off = random.uniform(-0.6, 0.6, 2)
    chip = (int(random.integers(0, 4)), random.uniform(0.16, 0.34) * min(wide, tall)) if random.random() < spec['chips'] and min(wide, tall) > 11 else ()

    return Stone(
        x + wide / 2 + off[0], y + tall / 2 + off[1], wide - 0.8, tall - 0.8, random.normal(0, spec['tilt']),
        random.uniform(*spec['corner']), chip, int(random.choice(len(spec['mix']), p=spec['mix'])),
        random.normal(0, spec['own']), random.uniform(spec['shy'], 1), random.uniform(0.3, 1), lean(),
    )


def broken_up(boxes, share, random):
    """Some of the bigger places are filled with small stones instead: two to five pieces in two courses,
    so no part of a wall is all of one size."""
    out = []
    for x, y, wide, tall in boxes:
        if random.random() > share or wide < 20 or tall < 14:
            out.append((x, y, wide, tall))
            continue
        cut = int(random.integers(6, tall - 6))
        for top, high in ((y, cut), (y + cut, tall - cut)):
            left = x
            for piece in lengths(wide, (9, max(12, wide * 2 // 3)), random):
                out.append((left, top, piece, high))
                left += piece

    return out


def ashlar(size, seed, spec, tries=30):
    random = np.random.default_rng(seed)
    boxes = min((one_wall(size, random, spec['wides']) for _ in range(tries)), key=lambda one: poor(one, size))
    boxes = broken_up(boxes, spec.get('small', 0), random)

    return [worn(box, spec, random) for box in boxes]


def tumble(size, seed, spec, tries=30):
    """The same wall after it fell: whole groups of blocks lean one way (`lean_by` degrees at most),
    each a little more or less, some slid down or aside, one lying before the other."""
    random = np.random.default_rng(seed + 1)
    stones = ashlar(size, seed, spec, tries)
    leans, slid = noise(size, (90, 60), seed + 2), noise(size, (60, 50), seed + 3)
    for stone in stones:
        at = int(stone.y) % size[1], int(stone.x) % size[0]
        stone.tilt = float(leans[at] * spec['lean_by'] * 1.6 + random.normal(0, spec['lean_by'] * 0.35))
        stone.y += slid[at] * 4 + random.normal(0, 1.2)
        stone.x += random.normal(0, 1.5)
        stone.wide += 1.5
        stone.tall += 1.5

    return [stones[i] for i in random.permutation(len(stones))]
