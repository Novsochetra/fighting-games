"""Draws one of Krut's wings feather by feather in any pose, after the wings of `pk-boss-fly-b` and
`pk-boss-parts`: an arm of three bones, a fan of flight feathers and three rows of coverts over it.

A pose is a dict of angles (degrees, 90 up, 180 out to his back) and lengths in pixels:
  bones  [(angle, length)] shoulder to elbow, elbow to wrist, wrist to the hand's end
  fan    the feathers' angles at the hand's end, the wrist and the shoulder
  reach  the feathers' lengths there; bend: how far the tips curl, + against the clock
Every feather keeps its number, so its marks stay on it from frame to frame.
"""

import numpy as np

from pk_krut_pixels import ID, commonest, noise, peeled

SAMPLES = 3
RUST = [ID[n] for n in ('out', 'r0', 'r0', 'r2', 'r3', 'r4', 'r5', 'r6', 'g3', 'g4', 'g5', 'g6')]
DUSK = [ID[n] for n in ('out', 'r0', 'r0', 'r0', 'r1', 'r1', 'r2', 'r3', 'r4', 'g2', 'g3', 'g4')]
# rows from the longest up: feathers, share of the flight feathers' length, half width, tone of the
# root and of the tip, where the tip's gold starts
ROWS = [
    (21, 1.00, 4.3, 2.0, 5.6, 0.80),
    (19, 0.60, 3.7, 1.6, 5.0, 0.80),
    (16, 0.36, 3.4, 1.8, 5.2, 0.74),
    (13, 0.19, 3.0, 2.4, 5.6, 0.66),
]
LIGHT = np.array([0.55, -0.83])


def heading(degrees):
    return np.array([np.cos(np.radians(degrees)), -np.sin(np.radians(degrees))])


def arm_points(pose):
    points = [np.zeros(2)]
    for angle, length in pose['bones']:
        points.append(points[-1] + heading(angle) * length)
    return np.array(points)


def along(points, share):
    """The point a share of the way from the hand's end back to the shoulder."""
    line = points[::-1]
    lengths = np.hypot(*(line[1:] - line[:-1]).T)
    marks = np.concatenate([[0], np.cumsum(lengths)]) / lengths.sum()
    return np.array([np.interp(share, marks, line[:, axis]) for axis in (0, 1)]), marks[1]


def outline_half(t, half, fingered):
    """The feather's half width along it: narrow at the root, a rounded point at the tip."""
    body = half * np.minimum(1, 0.62 + 0.9 * t)
    if fingered:
        body = body * (1 - 0.28 * np.clip((t - 0.55) / 0.3, 0, 1))
    tip = np.clip((t - 0.80) / 0.20, 0, 1)
    return body * np.sqrt(np.clip(1 - tip ** 2, 0, 1))


class Feather:
    def __init__(self, root, angle, length, half, bend, number, row):
        self.root, self.length, self.half, self.bend = root, length, half, bend
        self.way = heading(angle)
        self.side = np.array([-self.way[1], self.way[0]])
        self.number, self.row = number, row
        self.gilt = 0
        self.lit = 1 if self.side @ LIGHT > 0 else -1

    def box(self):
        spread = self.half + abs(self.bend) + 3
        ends = np.array([self.root, self.root + self.way * self.length])
        return np.floor(ends.min(0) - spread).astype(int), np.ceil(ends.max(0) + spread).astype(int)

    def local(self, x, y):
        dx, dy = x - self.root[0], y - self.root[1]
        t = (dx * self.way[0] + dy * self.way[1]) / self.length
        across = dx * self.side[0] + dy * self.side[1] - self.bend * np.clip(t, 0, 1.2) ** 2
        return t, across


def feather_tone(feather, t, across, half, depth):
    """Which step of the ramp each sample takes, by where on the feather it lies."""
    _, _, _, root_tone, tip_tone, gold = ROWS[feather.row]
    lit = across * feather.lit > 0
    slant = t + np.abs(across) / feather.length * 1.2
    tone = root_tone + (tip_tone - root_tone) * np.clip((slant - 0.25) / 0.55, 0, 1) - depth
    tone = tone + np.where(lit, 0.55, -0.45)

    barb = np.floor((t * 34 * (feather.length / 100) ** 0.5) + np.abs(across) * 0.55)
    chance = noise(barb, feather.number * 1.7 + feather.row * 9.1, np.where(lit, 1.0, 2.0))
    tone = tone - np.where(chance < 0.17, 1.0, 0) + np.where(chance > 0.88, 0.8, 0)

    edge = gold + feather.gilt + 0.05 * noise(feather.number, feather.row + 3.0) + np.where(lit, -0.05, 0.03)
    tip = np.where(lit, 9.2, 8.2) - depth * 1.5 - [0, 0.5, 1.0, 1.4][feather.row]
    tone = np.where(slant > edge, tip, tone)
    rim = lit & (half - np.abs(across) < 1.0) & (t > 0.45)
    return tone + np.where(rim, 1.2, 0)


def paint_feather(canvas, origin, feather, ramp, depth):
    low, high = feather.box()
    low = np.maximum(low, -origin)
    high = np.minimum(high, np.array(canvas.shape[::-1]) - origin)
    if (high <= low).any():
        return
    offsets = (np.arange(SAMPLES) + 0.5) / SAMPLES
    x = (np.arange(low[0], high[0])[:, None] + offsets).reshape(1, -1)
    y = (np.arange(low[1], high[1])[:, None] + offsets).reshape(-1, 1)
    t, across = feather.local(x, y)
    half = outline_half(np.clip(t, 0, 1), feather.half, feather.row == 0 and feather.number < 7)
    inside = (t >= 0) & (t <= 1) & (np.abs(across) <= half)

    tone = feather_tone(feather, t, across, np.maximum(half, 0.01), depth)
    colour = np.array(ramp)[np.clip(np.round(tone), 1, len(ramp) - 1).astype(int)]
    seam = (across * feather.lit < 0) & (half - np.abs(across) < 0.95)
    seam |= (1 - t) * feather.length < 0.8
    samples = np.where(inside, np.where(seam, ramp[0], colour), 0)

    rows, cols = high[1] - low[1], high[0] - low[0]
    grid = commonest(samples.reshape(rows, SAMPLES, cols, SAMPLES).transpose(0, 2, 1, 3)
                     .reshape(rows, cols, -1))
    top, left = low[1] + origin[1], low[0] + origin[0]
    spot = canvas[top:top + rows, left:left + cols]
    spot[grid > 0] = grid[grid > 0]


def row_feathers(pose, points, row):
    count, share, half, *_ = ROWS[row]
    reach, fan = pose['reach'], pose['fan']
    _, wrist = along(points, 0)
    for number in range(count):
        s = (number / (count - 1)) ** 0.92
        spot, _ = along(points, 0.02 + 0.96 * s)
        marks = [0, wrist, 1]
        angle = np.interp(s, marks, fan)
        length = np.interp(s, marks, reach) * share * (0.97 + 0.06 * noise(number, row + 0.5))
        curl = pose.get('bend', 0) * share * np.interp(s, marks, [1, 0.55, 0.1])
        wide = half * pose.get('width', 1) * (1.0 if row else np.interp(s, marks, [1.0, 1.0, 0.95]))
        feather = Feather(spot, angle, length, wide, curl, number, row)
        feather.gilt = pose.get('gilt', 0)
        yield feather, 1.3 * max(0, s - 0.45) + pose.get('shade', 0)


def paint_arm(canvas, origin, points, ramp, thick):
    """The arm's own short feathers, a smooth band whose upper edge takes the light."""
    height, width = canvas.shape
    x, y = np.arange(width) + 0.5 - origin[0], (np.arange(height) + 0.5 - origin[1])[:, None]
    best = np.full(canvas.shape, 1e9)
    tone = np.zeros(canvas.shape)
    total, walked = np.hypot(*(points[1:] - points[:-1]).T).sum(), 0
    for start, end in zip(points[:-1], points[1:]):
        step = end - start
        length = max(np.hypot(*step), 1e-6)
        way = step / length
        side = np.array([way[1], -way[0]])
        side = side * (1 if side @ LIGHT > 0 else -1)
        reach = np.clip((x - start[0]) * way[0] + (y - start[1]) * way[1], 0, length)
        away = np.hypot(x - start[0] - way[0] * reach, y - start[1] - way[1] * reach)
        across = (x - start[0]) * side[0] + (y - start[1]) * side[1]
        share = (walked + reach) / total
        band = thick * (1 - 0.35 * share)
        here = (away < band) & (away < best)
        shine = np.clip(1.6 - np.abs(share - 0.72) * 3.2, 0, 1.6)
        scale = np.modf((walked + reach) / 5.5 + np.where(across > 0, 0.5, 0))[0] < 0.2
        scale = np.where(scale & (across < band * 0.45), 1.7, 0)
        tone[here] = (5.4 + across / band * 2.1 + shine - scale)[here]
        best = np.where(here, away, best)
        walked += length
    drawn = best < 1e9
    canvas[drawn] = np.array(ramp)[np.clip(np.round(tone[drawn]), 1, len(ramp) - 1).astype(int)]


def draw_wing(pose, dusk=False, size=(460, 420)):
    """The wing on a clear grid, and where its shoulder lies on it; drawn out to the left."""
    canvas = np.zeros((size[1], size[0]), int)
    origin = np.array([size[0] // 2, size[1] // 2])
    ramp = DUSK if dusk else RUST
    points = arm_points(pose)
    for row in range(len(ROWS)):
        feathers = list(row_feathers(pose, points, row))
        for feather, depth in reversed(feathers):
            paint_feather(canvas, origin, feather, ramp, depth)
    paint_arm(canvas, origin, points, ramp, pose.get('thick', 5.0))
    return peeled(canvas, 1), tuple(origin)


def draw_tail(pose, size=(220, 220)):
    """The tail, seven feathers from one root in the shade of his back."""
    canvas = np.zeros(size, int)
    origin = np.array(size) // 2
    first, last = pose['fan']
    order = [0, 1, 2, 3, 4, 5, 6]
    for number in order:
        angle = first + (last - first) * number / 6
        length = pose['length'] * (1.06 - 0.03 * (number - 2) ** 2)
        feather = Feather(np.zeros(2), angle, length, 4.2, pose.get('bend', 0), number + 30, 0)
        feather.gilt = 0.08
        paint_feather(canvas, origin, feather, DUSK if number > 4 else RUST, 0.8)
    return peeled(canvas, 1), tuple(origin)
