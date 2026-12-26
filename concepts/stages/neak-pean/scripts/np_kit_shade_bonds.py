"""How the shaded kits' stones are laid: rubble of every size fitted together, and courses of
blocks. Both give boxes for `field`, wrapping both ways."""
import numpy as np

UNIT = 4
# how tall a stone of the rubble is, in units, for how wide it came out
TALLS = {2: (2, 3), 3: (2, 3, 3), 4: (2, 3, 3, 4), 5: (3, 3, 4), 6: (3, 3, 4, 2), 7: (3, 4), 8: (3, 4)}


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
    across = len(heights)
    low = heights.min()
    if (heights == low).all():
        return 0, across

    starts = [i for i in range(across) if heights[i] == low and heights[i - 1] != low]
    first = starts[0]
    wide = 1
    while heights[(first + wide) % across] == low:
        wide += 1

    return first, wide


def next_stone(room, left, beside, random):
    """A stone for a place `room` wide with `left` units to go to the wall's top over each of them. It
    often ends level with the stone `beside` it, so the next one lies over both and no joint runs up."""
    level = 1
    while level < room and left[level] == left[0]:
        level += 1

    near_top = left[0] <= 5
    room = level if near_top else room
    wide = room if room <= 4 else int(random.choice((3, 4, 4, 5, 5, 6, 6, 7, 8)))
    wide = room if room - wide < 2 else wide
    wide = min(wide, 8) if room - min(wide, 8) != 1 else wide
    tall = beside if 2 <= beside <= 4 and random.random() < 0.6 else int(random.choice(TALLS.get(wide, (2, 3))))
    tall = min(tall, int(left[:wide].min()))
    if near_top:
        tall = int(left[0]) if left[0] <= 3 else int(left[0]) // 2

    return wide, max(1, tall)


def one_wall(size, random):
    """The wall built up from its lowest place each time, from an uneven foot to the same foot one
    sheet higher, so it wraps."""
    across, down = size[0] // UNIT, size[1] // UNIT
    foot = np.concatenate([[int(step)] * wide for step, wide in zip(random.integers(0, 6, 40), lengths(across, (4, 8), random))])
    heights, top, boxes = foot.copy(), foot + down, []
    while (heights < top).any():
        first, room = lowest(np.where(heights < top, heights, 10 ** 6))
        columns = np.arange(first, first + room) % across
        beside = int(heights[first - 1] - heights[first])
        wide, tall = next_stone(room, (top - heights)[columns], beside, random)
        boxes.append((first * UNIT, int(heights[first]) * UNIT, wide * UNIT, tall * UNIT))
        heights[columns[:wide]] += tall

    return boxes


def runs_up(boxes, size):
    """How far joints run straight up past the height of two stones, all together."""
    joints = np.zeros((size[1] // UNIT, size[0] // UNIT), bool)
    for x, y, _, tall in boxes:
        joints[np.arange(y // UNIT, (y + tall) // UNIT) % len(joints), x // UNIT % joints.shape[1]] = True

    long = joints
    for step in range(1, 7):
        long = long & np.roll(joints, step, 0)

    return int(long.sum())


def rubble(size, seed, tries=400):
    """The wall of `tries` with the fewest slivers and the fewest joints that run on straight."""
    random = np.random.default_rng(seed)
    thin = lambda boxes: sum(min(wide, tall) <= UNIT for *_, wide, tall in boxes)

    return min((one_wall(size, random) for _ in range(tries)), key=lambda boxes: runs_up(boxes, size) + 3 * thin(boxes))


def blocks(left, top, size, random):
    out, turn = [], int(random.integers(0, 2))
    for i, wide in enumerate(lengths(size[0], (15, 28), random)):
        split = size[1] >= 15 and (i + turn) % 5 == 4
        cut = size[1] // 2 + int(random.integers(-1, 2))
        out += [(left, top, wide, cut), (left, top + cut, wide, size[1] - cut)] if split else [(left, top, wide, size[1])]
        left += wide

    return out
