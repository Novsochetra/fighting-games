"""Water that is touched: glints that open and close, rings, splashes small and large, the raft's wake
and its bow, single drips that fall and ring. Whole pixels of the water's own ramp, for the moat
(gold on green) and for the flooded gallery (white on blue)."""
import numpy as np

from bm_fx_splash import LARGE, SMALL, splash

GLINTS = (128, 17)
RINGS = ((5, 3), (11, 3), (18, 5), (26, 5), (34, 7), (40, 7))
DRIPS = dict(short=(48, 3), mid=(80, 4), long=(112, 5))


def clear(width, height):
    return np.full((height, width), np.nan)


def dash(tones, middle, row, long, tone):
    """A level stroke, its ends one tone darker; it goes round the picture's side."""
    if long < 1:
        return

    start = round(middle - long / 2)
    for i in range(long):
        end = long > 2 and i in (0, long - 1)
        tones[row, (start + i) % tones.shape[1]] = tone - 2 * end


def glints(count=6):
    """A strip that tiles: short close strokes far off, long ones near, each on its own beat."""
    frames = [clear(*GLINTS) for _ in range(count)]
    random = np.random.default_rng(9)
    for row in range(0, GLINTS[1], 2):
        near = row / GLINTS[1]
        spots = round(9 - 5 * near)
        for i in range(spots):
            middle = (i + random.uniform(0.1, 0.9)) * GLINTS[0] / spots
            long, beat = random.uniform(3, 6) + 7 * near, random.integers(count)
            for frame, tones in enumerate(frames):
                open_wide = max(0, np.cos((frame - beat) / count * 2 * np.pi) + 0.35) / 1.35
                dash(tones, middle, row, round(long * open_wide), 4 + round(3 * open_wide))

    return frames


def ring_line(tones, place, size, tone, broken=0.0):
    """A flat ring seen edge on, its near side brighter; as it breaks, arcs of it go and arcs stay."""
    (middle, row), (wide, tall) = place, size
    if wide < 7:
        dash(tones, middle, row, wide, tone)
        return

    for column in range(-(wide // 2), wide // 2 + 1):
        lift = round((tall // 2) * np.sqrt(max(0, 1 - (2 * column / wide) ** 2)))
        for side in (-1, 1):
            arc = 0.5 + 0.5 * np.cos(column * (0.62 + 0.1 * side) + wide + side)
            if arc >= broken:
                tones[row + side * lift, middle + column] = tone - (side < 0) * 2


def rings():
    frames = []
    for i, size in enumerate(RINGS):
        tones = clear(43, 9)
        if 1 < i < 5:
            ring_line(tones, (21, 4), RINGS[i - 2], 4, 0.2)

        ring_line(tones, (21, 4), size, 7 - i // 2, max(0, i - 1) * 0.17)
        frames.append(tones)

    return frames


class Foam:
    """What a splash leaves on the water: a ring that opens and breaks up."""

    def __init__(self, count, widths):
        self.count, self.widths = count, widths

    def ring(self, tones, i, foot):
        wide = self.widths[i]
        share = i / self.count
        ring_line(tones, (tones.shape[1] // 2, foot), (wide, 5 if wide > 20 else 3), 6 - round(share * 2), max(0, share * 1.1 - 0.25))


def small_splash():
    """(how fast across, when it is highest, when it is thrown, whether it is a big one) of each drop."""
    drops = [(-1.5, 1.7, 0, True), (1.7, 2.1, 0, True), (-0.6, 2.3, 0.3, False), (0.7, 1.5, 0, False), (2.6, 1.3, 0.4, False),
             (-2.6, 1.2, 0.2, False)]

    return splash((21, 13), SMALL, drops, Foam(6, (7, 9, 13, 15, 17, 19)))


def large_splash():
    """The stone went in a little to the left, so the right side is thrown higher and further."""
    drops = [
        (-5.4, 1.7, 0, False), (-4.1, 2.3, 0.1, True), (-3.0, 2.9, 0, False), (-2.3, 2.2, 0.5, True), (-1.3, 3.1, 0.2, True),
        (-0.4, 2.5, 0.4, False), (0.5, 3.7, 0, True), (1.2, 3.0, 0.5, False), (1.9, 4.2, 0.1, True), (2.6, 3.3, 0, True),
        (3.1, 2.4, 0.3, False), (3.4, 3.0, 0.2, False), (4.6, 2.0, 0, True), (6.6, 1.5, 0.1, False),
    ]

    return splash((49, 36), LARGE, drops, Foam(9, (15, 21, 27, 31, 35, 39, 42, 45, 47)))
