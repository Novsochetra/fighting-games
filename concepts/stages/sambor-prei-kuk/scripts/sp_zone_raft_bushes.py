"""What the old moat's far bank grows and what lies fallen on it, each drawn for its place, tuft by tuft, in the one
sun: bushes, a young fan palm, a few courses of a wall. Put together by sp_zone_raft_hedge.py.
"""
import numpy as np

from sp_zone_raft_leaves import put

# blue-teal shade to full sun, the air of this depth in them already
RUST = [(59, 74, 83), (87, 82, 67), (123, 103, 79), (148, 108, 76), (166, 128, 84), (194, 144, 93), (212, 173, 114)]
EMBER = [(59, 74, 83), (87, 82, 67), (112, 90, 72), (136, 100, 76), (160, 116, 82), (188, 138, 94), (212, 173, 114)]
OLIVE = [(59, 74, 83), (66, 83, 87), (92, 96, 78), (112, 116, 86), (128, 135, 95), (158, 158, 102), (186, 184, 126)]
SAGE = [(59, 74, 83), (76, 89, 94), (91, 106, 104), (120, 134, 125), (134, 151, 136), (157, 167, 141), (180, 199, 182)]
TEAL = [(54, 66, 74), (59, 74, 83), (66, 83, 87), (76, 96, 96), (91, 112, 104), (120, 134, 112), (134, 151, 118)]
STRAW = [(66, 83, 87), (92, 96, 78), (123, 103, 79), (166, 128, 84), (194, 160, 104), (212, 186, 126), (230, 208, 158)]
FLOWER = (230, 208, 163)


def tone_of(ramp, step):
    return ramp[int(np.clip(round(step), 0, len(ramp) - 1))]


def tuft(out, x, y, tone, ramp):
    # its shade on what lies under it, its leaves, the ones toward the sun a tone up
    for dx, dy, more in ((0, 1, -1.6), (1, 1, -1.6), (2, 0, -1.2), (0, 0, 0), (1, 0, 0), (0, -1, 0.2), (-1, 0, 0.7), (-1, -1, 0.9)):
        put(out, x + dx, y + dy, tone_of(ramp, tone + more))


def lump(out, box, ramp, rng):
    middle_x, middle_y, wide, tall, tone = box
    count = max(5, round(wide * tall / 1.8))
    angle, far = rng.uniform(0, 2 * np.pi, count), np.sqrt(rng.uniform(0, 1, count))
    spots = np.stack([np.cos(angle) * far, np.sin(angle) * far], axis=1)
    for dx, dy in spots[np.argsort(-(spots[:, 0] * 0.5 + spots[:, 1]))]:
        level = tone - (dx * 0.6 + dy * 0.9) * 1.5 + rng.normal(0, 0.4)
        tuft(out, round(middle_x + dx * wide), round(middle_y + dy * tall), level, ramp)


def bush(out, at, size, ramp, seed, lean=0.0, flowers=0):
    """a bush of leaf masses, the furthest at its crown and the nearest at its foot, each lit on its upper left;
    `lean`: how far its crown lies to one side"""
    (x, foot), (half, tall), rng = at, size, np.random.default_rng(seed)
    for back, (high, tone, share) in enumerate(((0.74, 2.6, 0.34), (0.5, 3.1, 0.32), (0.24, 2.3, 0.3))):
        across = np.arange(-1, 1.01, 0.42 - back * 0.05) + rng.uniform(-0.12, 0.12)
        for u in rng.permutation(across[np.abs(across) < 0.96]):
            crest = (1 - u * u) ** 0.5 * rng.uniform(0.82, 1.08)
            middle = x + u * half * (0.86 + back * 0.06) + lean * high * half
            box = (middle, foot - tall * high * crest, half * share, max(2.4, tall * 0.23), tone - u * 1.1)
            lump(out, box, ramp, rng)

    for _ in range(flowers):
        u, high = rng.uniform(-0.8, 0.5), rng.uniform(0.35, 0.95)
        spot = round(x + u * half), round(foot - tall * high * (1 - u * u) ** 0.5)
        put(out, *spot, FLOWER)
        put(out, spot[0] + 1, spot[1] + (seed + spot[0]) % 2, FLOWER)

    # its foot in its own shade, uneven
    for column in range(round(x - half * 0.94), round(x + half * 0.94)):
        for up in range(int(rng.integers(1, 4))):
            put(out, column, foot - up, ramp[0] if up < 2 else ramp[1])


def fan(out, x, y, reach, turn):
    # a stiff fan of a young palm: its blades out from the stalk's end, the ones toward the sun lit
    for step in range(-4, 5):
        angle = turn + step * 0.33
        dx, dy = np.cos(angle), -np.sin(angle)
        long = reach * (1 - abs(step) * 0.05)
        for i in np.arange(1, long, 0.7):
            tone = 3.4 - dx * 1.5 - dy * 0.9 + (i > long * 0.7) * 0.7 - (step % 2) * 0.8
            put(out, round(x + dx * i), round(y + dy * i), tone_of(OLIVE, tone))


def young_palm(out, x, foot, tall):
    # its oldest fans hang dry
    fans = ((-0.2, 0.34, 2.95), (0.2, 0.36, 0.1), (-0.52, 0.72, 2.5), (0.5, 0.7, 0.62), (0.02, 0.96, 1.62), (-0.1, 0.6, 2.05))
    for across, up, turn in fans:
        end_x, end_y = x + across * tall, foot - up * tall * 0.72
        for i in range(12):
            share = i / 11
            put(out, round(x + (end_x - x) * share ** 1.3), round(foot + (end_y - foot) * share), OLIVE[2 if across > 0 else 4])

        fan(out, round(end_x), round(end_y), tall * 0.4, turn)


# the laterite of the bank's old wall: its joints, its shade, its own reds and the sun on its upper edge
BLOCKS = [(59, 74, 83), (92, 80, 74), (123, 92, 76), (148, 104, 80), (173, 124, 90), (212, 173, 126)]


def fallen_wall(out, at, courses, seed):
    """`courses`: (first column, last column) of each, the lowest first: a wall come down in steps"""
    (x, foot), rng = at, np.random.default_rng(seed)
    for number, (left, right) in enumerate(courses):
        top, start = foot - (number + 1) * 5 + 1, left - (number % 2) * 4
        while start < right:
            long, fired = int(rng.integers(7, 11)), rng.uniform(-0.6, 0.6)
            for column in range(max(left, start), min(right, start + long)):
                shaded = (column - left) / max(1, right - left) > 0.72
                for row in range(5):
                    edge = 1.5 if row == 0 else -2.4 if row == 4 else 0
                    side = 0.8 if column == max(left, start) else -2 if column == start + long - 1 else 0
                    put(out, x + column, top + row, tone_of(BLOCKS, 3 + fired + edge + side - shaded * 1.3))

            start += long


def creeper(out, x, top, long, seed):
    # a few leaves down a face, to one side and the other
    for i in range(long):
        put(out, x + (i // 3 + seed) % 2, top + i, OLIVE[2])
        if i % 2:
            put(out, x + (-1 if i % 4 == 1 else 2), top + i, OLIVE[5 if i % 4 == 1 else 3])
