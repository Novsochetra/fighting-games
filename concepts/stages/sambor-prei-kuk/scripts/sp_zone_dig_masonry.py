"""Bare walls under the temple laid one brick or block at a time, for what stands behind the Dig and beside its rides
(sp_zone_dig_piers.py): no two of one length or one tone, each lit along its top and left end, a cool side to every pier,
some gone, some standing proud. Nothing on them is carved."""
from dataclasses import dataclass

import numpy as np


def rgb(tone):
    return tuple(int(tone[i:i + 2], 16) for i in (1, 3, 5))


@dataclass
class Bond:
    """How a wall is laid: its course and the lengths of its bricks in pixels, its tones from teal shade to full light,
    and how lit it is, as (share of its width, 0 to 1) from the left."""
    course: int
    long: tuple
    ramp: list
    light: list
    uneven: float = 0.55
    pores: float = 0
    seed: int = 1
    joint: int = 1  # rows and columns between two of its bricks


class Masonry:
    """The tone of every pixel as a step of the bond's ramp, and which are stone. Courses count from the foot."""

    def __init__(self, bond, size):
        self.bond, (self.height, self.width) = bond, size
        self.random = np.random.default_rng(bond.seed)
        self.step, self.solid = np.zeros(size), np.ones(size, bool)
        self.bricks = []
        for number, top in enumerate(range(self.height - bond.course, -bond.course, -bond.course)):
            self.lay_course(number, top)

    def lay_course(self, number, top):
        low, high = self.bond.long
        x = -int(self.random.integers(0, high)) if number % 2 else -int(low // 2)
        while x < self.width:
            long = int(self.random.integers(low, high + 1))
            self.lay_brick(number, top, (x, min(self.width, x + long)))
            x += long

    def lay_brick(self, number, top, ends):
        """Its joint is the row under it and the column after it."""
        left, right = max(0, ends[0]), ends[1]
        rows = slice(max(0, top), top + self.bond.course)
        if right - left < 1:
            return

        shares, lights = zip(*self.bond.light)
        lit = np.interp((left + right) / 2 / self.width, shares, lights) * (len(self.bond.ramp) - 1)
        tone = lit + self.random.normal(0, self.bond.uneven)
        self.step[rows, left:right] = tone
        self.pitted(rows, (left, right))
        self.edged(top, (left, right), tone)
        self.bricks.append((number, top, left, right))

    def pitted(self, rows, ends):
        """The pores of laterite, or a brick's few worn grains."""
        part = self.step[rows, ends[0]:ends[1]]
        part[self.random.random(part.shape) < max(0.04, self.bond.pores)] -= 1.1

    def edged(self, top, ends, tone):
        (left, right), wide = ends, self.bond.joint
        foot = top + self.bond.course - wide
        body = slice(max(0, top), max(0, foot))
        if top >= 0:
            self.step[top, left:right - wide - int(self.random.integers(0, 3))] += 1.1

        self.step[body, left] += 0.7
        if foot >= 1:
            self.step[foot - 1, left + 1:right - wide] -= 0.7
            self.step[foot:foot + wide, left:right] = tone - 1.6 - wide + (self.random.random() < 0.2)

        self.step[body, right - wide:right] = tone - 1.4 - wide + (self.random.random() < 0.2)
        if wide > 1:
            self.rounded((max(0, top), foot - 1), (left, right - wide - 1), tone - 1.6 - wide)

    def rounded(self, rows, columns, tone):
        for y in rows:
            for x in columns:
                if 0 <= y < self.height and 0 <= x < self.width:
                    self.step[y, x] = tone

    def recess(self, brick, deep=2.4):
        """A brick gone: the core in shade under the lip over it, the brick below catching the light."""
        _, top, left, right = brick
        first = max(0, top)
        self.step[first:top + self.bond.course - 1, left:right - 1] -= deep
        self.step[first:first + 1, left:right - 1] = 0
        self.step[first:top + self.bond.course - 1, left] = 0
        if top + self.bond.course < self.height:
            self.step[top + self.bond.course, left:right - 1] += 1.2

    def worn(self, share, clear=()):
        """That share of its bricks gone from its face, none of them in the rows of `clear`."""
        for brick in self.bricks:
            within = any(first <= brick[1] <= last for first, last in clear)
            if self.random.random() < share and not within and brick[3] - brick[2] > 3:
                self.recess(brick)

    def toothed(self, side, reach, clear=()):
        """That side ends course by course where its own bricks did, up to `reach` in, two courses alike now and then."""
        course, deep = self.bond.course, 0
        for number, top in enumerate(range(self.height - course, -course, -course)):
            if self.random.random() < 0.72:
                deep = int(self.random.integers(0, reach + 1))

            lost = min(deep, 1) if any(first <= top <= last for first, last in clear) else deep
            rows = slice(max(0, top), top + course)
            if side == 'left':
                self.solid[rows, :lost] = False
                self.step[rows, lost] += 0.6
            else:
                self.solid[rows, self.width - lost:] = False
                self.step[rows, self.width - lost - 1] -= 0.8

    def stained(self, streaks):
        """Rain's way down the face: (x, top, wide, long), broken at its edges."""
        for x, top, wide, long in streaks:
            for i in range(long):
                for column in range(x, x + wide - (i > long * 0.6)):
                    row = top + i
                    if 0 <= row < self.height and 0 <= column < self.width and self.random.random() < 0.86:
                        self.step[row, column] -= 1.2 * (1 - 0.6 * i / long)

    def kept(self, middle, reach):
        """Only its bricks within an oval, whole bricks at a time, so its edge steps as the wall round it would break."""
        (y, x), (tall, wide) = middle, reach
        kept = np.zeros(self.solid.shape, bool)
        for _, top, left, right in self.bricks:
            away = np.hypot((top + self.bond.course / 2 - y) / tall, ((left + right) / 2 - x) / wide)
            if away < 1 + self.random.uniform(-0.2, 0.2):
                kept[max(0, top):top + self.bond.course, left:right] = True

        self.solid &= kept

    def picture(self):
        tones = np.array([rgb(tone) for tone in self.bond.ramp], float)
        at = np.clip(np.rint(self.step), 0, len(tones) - 1).astype(int)

        return np.dstack([tones[at], np.where(self.solid, 255.0, 0.0)])


def outlined(values, dark=(20, 28, 34)):
    """One pixel of cool shade down its right side and under it, where it meets what is behind."""
    solid = values[..., 3] > 0
    right = solid & ~np.pad(solid, ((0, 0), (0, 1)))[:, 1:]
    out = values.copy()
    out[right, :3] = dark

    return out
