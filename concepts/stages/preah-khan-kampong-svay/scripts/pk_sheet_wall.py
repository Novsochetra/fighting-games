"""A long wall laid from whole stones of the painting, in courses 16 rows apart, so a step of the ground always
starts a new course. Big stones two courses tall and patches of three thin courses break the lines. It runs
round both ways: a stone that crosses an edge comes in whole on the other side.
"""
from dataclasses import dataclass, field

import numpy as np

from pk_sheet import solid
from pk_sheet_stones import INK, bared, grained, mended, relit, rounded, sized, toned

PITCH, HALF_STEP = 16, 8
# no joint stands closer than this to one in the course above, and no stone returns closer than this
APART, RETURN, RETURN_ACROSS = 3, 130, 64
# three thin courses in the room of two
THIN = (10, 9, 10)


@dataclass
class Mason:
    """What a wall is laid from. `short`: its lowest stones, for thin courses; `big`: stones two courses tall,
    given a thin course under or over them; `thin`: how wide each patch of thin courses is. `tones`: (share of the
    stones, brightness, tint, its share), the first ones lying together in one part of the wall and the last ones in
    another. `pits`: the share of a stone's dark holes that stay. `halves`: small stones lie on courses of half a step."""
    stones: list
    short: list = field(default_factory=list)
    big: list = field(default_factory=list)
    thin: tuple = ()
    tones: tuple = ((1.0, 1.0, None, 0.0),)
    lit: dict = field(default_factory=dict)
    pits: float = 0.5
    seed: int = 1
    halves: bool = False

    def __post_init__(self):
        self.random = np.random.default_rng(self.seed)
        # [stone, course, middle] of all that is laid
        self.laid = []

    def tone_at(self, x, y):
        """Tones lie in drifts, as damp and sun do, never one stone in five all over."""
        drift = 0.5 + 0.22 * np.sin(4 * np.pi * x + 6 * y + self.seed) + 0.16 * np.sin(6 * np.pi * x - 2 * np.pi * y)
        drawn = np.clip(drift + self.random.normal(0, 0.2), 0, 0.999)
        shares = np.cumsum([tone[0] for tone in self.tones])

        return self.tones[int(np.searchsorted(shares / shares[-1], drawn, side='right'))]

    def finished(self, stone, size, place=(0, 0)):
        _, brightness, tint, share = self.tone_at(*place)
        lit = relit(grained(sized(mended(bared(stone), self.pits, self.random), *size)), **self.lit)

        return rounded(toned(lit, brightness * self.random.uniform(0.95, 1.05), tint, share), steps=(2, 1))


class Wall:
    def __init__(self, mason, width, courses, mortar=INK):
        self.mason, self.width, self.courses = mason, width, courses
        self.canvas = np.zeros((courses * PITCH, width, 4))
        self.canvas[:] = [*mortar, 255]
        self.taken = {course: [] for course in range(courses)}
        self.joints = {course: [] for course in range(courses)}

    def lay(self, stone, x, y, size):
        height, width = self.canvas.shape[:2]
        made = self.mason.finished(stone, size, (x / width, y / height))
        at = np.ix_((np.arange(size[1]) + y) % height, (np.arange(size[0]) + x) % width)
        self.canvas[at] = np.where(solid(made)[..., None], made, self.canvas[at])

    def take(self, course, x, width):
        for row in (course, (course + 1) % self.courses):
            self.taken[row].append((x, x + width))
            self.joints[row] += [x - 1, (x + width) % self.width]


def far(one, other, width):
    gap = abs(one - other) % width

    return min(gap, width - gap)


def is_fresh(wall, index, course, middle):
    def is_near(place):
        stone, at, x = place
        limit = RETURN if at == course else RETURN_ACROSS

        return stone == index and far(at, course, wall.courses) <= 3 and far(x, middle, wall.width) < limit

    return not any(is_near(place) for place in wall.mason.laid)


def next_stones(wall, plan, span, rules):
    """Every stone that may come next, at every width it may have there: [index, from, width]."""
    (at, end), (course, joints, fresh, apart) = span, rules
    recent = {index for index, _, _ in plan[-6:]}
    found = []
    for index, stone in enumerate(wall.mason.stones):
        for size in range(stone.shape[1] - 1, stone.shape[1] + 4):
            left = end - at - size - 1
            if left < 0 or 0 < left < 11 or index in recent:
                continue
            if left and any(far(at + size + 1, joint, wall.width) < apart for joint in joints):
                continue
            if not fresh or is_fresh(wall, index, course, at + size / 2):
                found.append((index, at, size))

    return found


def course_plan(wall, course, gap):
    """Stones and widths that fill a gap exactly, no joint over a joint: tried at random until one fits."""
    start, end = gap
    joints = [*wall.joints[(course - 1) % wall.courses], *wall.joints[(course + 1) % wall.courses]]
    for attempt in range(400):
        at, plan = start, []
        # after many tries the rules give way a little, the stones' return first
        rules = (course, joints, attempt < 200, APART if attempt < 330 else 1)
        while at < end:
            choices = next_stones(wall, plan, (at, end), rules)
            if not choices:
                break
            plan.append(choices[int(wall.mason.random.integers(len(choices)))])
            at = plan[-1][1] + plan[-1][2] + 1
        if at == end:
            return plan

    raise SystemExit(f'course {course} would not close over {gap}')


def lay_thin(wall, span, y, tall):
    """One thin course over a span, its last stone wide enough to be one."""
    mason, (x, end) = wall.mason, span
    before = None
    while x < end:
        index = int(mason.random.integers(len(mason.short)))
        if index == before:
            continue
        before, natural = index, mason.short[index].shape[1]
        size = natural + int(mason.random.integers(-1, 3))
        left = end - x - size - 1
        size = size if left >= 11 else end - x
        if size > natural + 6:
            size = (end - x) // 2
        wall.lay(mason.short[index], x, y, (size, tall))
        x += size + 1


def lay_halves(wall, course, x, width, big=None, is_under=False):
    """A patch or a big stone once more, its small stones on courses of half a step (`halves`): a floor half a step up or
    down then cuts the wall between two of them and leaves no sliver of one under it. It is chosen by numbers of its own,
    so every other stone of the wall stays the one it was."""
    mason, top = wall.mason, course * PITCH
    kept, mason.random = mason.random, np.random.default_rng(x * 31 + top)
    rows, columns = np.arange(top, top + PITCH * 2) % len(wall.canvas), np.arange(x, x + width) % wall.width
    wall.canvas[np.ix_(rows, columns)] = [*INK, 255]
    lows = range(4)
    if big is not None:
        wall.lay(big, x, top + (HALF_STEP if is_under else 0), (width, PITCH * 2 - HALF_STEP - 1))
        lows = (0,) if is_under else (3,)
    for low in lows:
        lay_thin(wall, (x, x + width), top + low * HALF_STEP, HALF_STEP - 1)
    mason.random = kept


def lay_big(wall, course, x, big):
    """A big stone with a thin course over or under it, two courses tall in all."""
    width, tall = big.shape[1], PITCH * 2 - 2 - THIN[0]
    wall.take(course, x, width)
    y, is_under = course * PITCH, bool(wall.mason.random.integers(2))
    wall.lay(big, x, y + (THIN[0] + 1 if is_under else 0), (width, tall))
    lay_thin(wall, (x, x + width), y + (0 if is_under else tall + 1), THIN[0])
    if wall.mason.halves:
        lay_halves(wall, course, x, width, big, is_under)


def lay_patch(wall, course, x, width):
    wall.take(course, x, width)
    y = course * PITCH
    for tall in THIN:
        lay_thin(wall, (x, x + width), y, tall)
        y += tall + 1
    if wall.mason.halves:
        lay_halves(wall, course, x, width)


def broken_courses(wall):
    """The big stones and the thin patches, spread over the wall so no two stand near each other."""
    mason = wall.mason
    odd = [*[(lay_big, big) for big in mason.big], *[(lay_patch, width) for width in mason.thin]]
    order = mason.random.permutation(len(odd))
    for turn, at in enumerate(order):
        lay, what = odd[at]
        course = (turn * 3) % (wall.courses - wall.courses % 2)
        lay(wall, course, int((turn * 0.618 % 1) * wall.width), what)


def gaps_of(taken, width):
    spans = sorted(taken)
    ends = [spans[(i + 1) % len(spans)][0] + (width if i == len(spans) - 1 else 0) for i in range(len(spans))]

    return [(high + 1, end) for (_, high), end in zip(spans, ends) if end - high > 1]


def laid_wall(mason, width=512, courses=10):
    wall = Wall(mason, width, courses)
    broken_courses(wall)
    for course in range(courses):
        start = int(mason.random.integers(width))
        gaps = gaps_of(wall.taken[course], width) if wall.taken[course] else [(start, start + width)]
        for gap in gaps:
            for index, x, size in course_plan(wall, course, gap):
                low = int(mason.random.integers(3) == 0)
                wall.lay(mason.stones[index], x, course * PITCH + low, (size, PITCH - 1 - low))
                mason.laid.append((index, course, (x + size / 2) % width))
                wall.joints[course].append((x + size + 1) % width)

    return wall.canvas
