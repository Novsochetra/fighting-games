"""Laying a brick tower as the Ravine sees it from the road, further off than what the hero fells
(`sp_mason.py`), so its courses are three rows and not five. Every part is a slab of bricks at a depth of its
own under one sun from the upper left: what stands out is lit on its left and throws its shade to the right and
down. Tones run from teal shade through the clay to pale light, a few clean colours each.
"""
import numpy as np

COURSE = 3
STEPS = 9
CLAY, CORE, STONE = range(3)
RAMPS = np.array([
    [(30, 48, 58), (46, 60, 68), (74, 68, 68), (110, 72, 60), (146, 88, 62), (176, 106, 68), (202, 130, 84), (224, 158, 106), (240, 190, 134), (250, 220, 170)],
    [(26, 40, 50), (42, 52, 58), (72, 54, 54), (112, 60, 48), (146, 74, 52), (178, 94, 60), (206, 120, 74), (226, 148, 92), (240, 180, 118), (248, 208, 150)],
    [(38, 56, 64), (58, 74, 78), (82, 94, 92), (110, 116, 104), (140, 140, 118), (170, 164, 134), (196, 186, 150), (218, 206, 168), (236, 224, 188), (248, 240, 212)],
], float)


class Tower:
    def __init__(self, wide, tall, sides, seed):
        self.tone = np.full((tall, wide), np.nan)
        self.ramp = np.zeros((tall, wide), int)
        # (left, right) of what is lit from one to the other
        self.sides, self.chance = sides, np.random.default_rng(seed)

    def light(self, x, y):
        """how much sun a flat brick at a spot has: full on the left third, then turning into the shade"""
        left, right = self.sides
        across = np.clip((x - left) / (right - left), 0, 1)

        return 7.3 - 4.5 * across ** 1.3 - 0.6 * np.clip((y - 60) / 90, 0, 1)

    def inside(self, x, y):
        return 0 <= y < self.tone.shape[0] and 0 <= x < self.tone.shape[1]

    def solid(self, x, y):
        return self.inside(x, y) and not np.isnan(self.tone[y, x])

    def put(self, x, y, tone, ramp=CLAY):
        if self.inside(x, y):
            self.tone[y, x], self.ramp[y, x] = tone, ramp

    def add(self, x, y, step):
        if self.solid(x, y):
            self.tone[y, x] += step

    def brick(self, box, tone, ramp=CLAY):
        """lit along its top and its near end, its joint under and after it, deeper the more sun it stands in"""
        left, top, right = box
        deep = 0.7 + tone / 4.2
        for x in range(left, right):
            end = x == right - 1
            self.put(x, top, tone + (0.9 if not end and x < right - 2 else 0) - deep * end, ramp)
            self.put(x, top + 1, tone - (0.3 if x < right - 2 else 0.8) - deep * end * 0.8, ramp)
            self.put(x, top + 2, tone - deep * (0.62 if self.chance.random() < 0.2 else 1), ramp)

    def slab(self, box, depth=0.0, ramp=CLAY, long=(5, 9), uneven=0.42):
        """a stretch of wall, `depth` lighter or darker than one flat to the sun"""
        left, top, right, foot = box
        for row, y in enumerate(range(foot - COURSE, top - COURSE, -COURSE)):
            x = left - (row % 2) * 3 - int(self.chance.integers(0, 3))
            while x < right:
                end = x + int(self.chance.integers(long[0], long[1] + 1))
                end = right if right - end < 3 else end
                if end > left + 1:
                    first = max(left, x)
                    tone = self.light((first + end) / 2, y) + depth + self.chance.normal(0, uneven)
                    self.brick((first, y, end), np.clip(tone, 1, 8), ramp)

                x = end

    def band(self, span, top, tones, ramp=CLAY, joints=(7, 12)):
        """one moulding of a course: `tones` a row each, from its lit upper edge into the shade under it"""
        left, right = span
        marks, x = set(), left
        while x < right:
            x += int(self.chance.integers(*joints))
            marks.add(x)

        for i, step in enumerate(tones):
            for x in range(left, right):
                tone = self.light(x, top + i) + step + (0.5 if x < left + 2 else -0.8 if x > right - 3 else 0)
                self.put(x, top + i, np.clip(tone - (1.1 if x in marks and i else 0), 0.3, STEPS), ramp)

    def shade(self, box, step):
        """what stands out over it or beside it throws on it"""
        left, top, right, foot = box
        for y in range(top, foot):
            for x in range(left, right):
                self.add(x, y, step)

    def pixels(self):
        out = np.zeros((*self.tone.shape, 4))
        there = ~np.isnan(self.tone)
        step = np.clip(np.rint(np.nan_to_num(self.tone)), 0, STEPS).astype(int)
        out[there, :3] = RAMPS[self.ramp[there], step[there]]
        out[there, 3] = 255

        return out


def stepped(points, wide):
    out = np.zeros(wide, int)
    for (start, row), (end, _) in zip(points, points[1:] + [(wide, 0)]):
        out[start:end] = row

    return out
