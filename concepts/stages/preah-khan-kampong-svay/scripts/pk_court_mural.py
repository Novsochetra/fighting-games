"""How the Garuda Court's laterite is laid. The kit's wall and kerb go round every 512 columns, more than the court is
wide, so they are one picture for these very columns: long stones among short ones, the tones gathered, brighter to the
right where the sun is, darker to the foot, and wear only here and there. A column here is one of the world less 7168.
"""
from types import SimpleNamespace

import numpy as np

from pk_court_inks import inks
from pk_court_laterite import stone
from pk_court_worn import JOINT
from pk_sheet import clear, solid

WIDTH, PITCH, COURSES = 512, 16, 10
KERB = 7
# the courses that are seen, from the first row of the world at 184 less 16: (first column of each stone, its tone, its
# wear). In the second the right base shows only its lower half, which is a thin course of its own
SEEN = {
    1: ((444, 'dusk', ''), (480, 'dusk', 'pits'), (499, 'foot', ''), (18, 'dusk', 'chip-r'), (38, 'dusk', '')),
    2: (
        (464, 'foot', ''), (505, 'foot', 'pits'), (13, 'foot', ''), (51, 'foot', 'stain'), (90, 'dusk', ''),
        (107, 'dusk', ''), (148, 'dusk', 'chip-l'), (190, 'dusk', ''), (214, 'dusk', ''), (262, 'dusk', 'pits'),
        (283, 'dusk', ''), (338, 'day', 'crack'), (357, 'dusk', ''), (400, 'dusk', ''), (425, 'foot', 'stain'),
    ),
}
THIN = ((272, 'day', ''), (316, 'day', 'pits'), (331, 'day', ''), (384, 'day', ''), (400, 'dusk', ''))
THIN_COURSE, THIN_TO = 1, 444
# the kerb: laterite in long pieces, a few of them the red of a fresh break. A joint lies where the drawer sets the end
# of a step on it: at 32, 48, 272 and 288
KERB_STONES = (
    (0, 'dusk', ''), (32, 'dusk', ''), (48, 'day', ''), (87, 'red', 'chip-r'), (103, 'dusk', ''), (118, 'day', ''),
    (171, 'day', ''), (214, 'day', 'pits'), (252, 'red', ''), (272, 'sun', ''), (288, 'sun', ''), (341, 'red', 'pits'),
    (358, 'sun', ''), (384, 'day', ''), (416, 'dusk', ''), (448, 'dusk', ''), (464, 'dusk', ''), (483, 'red', ''),
)
# where nobody looks but through the kit's own preview
UNSEEN = (('day', 0.34), ('dusk', 0.5), ('sun', 0.08), ('red', 0.08))
WORN = ('', '', '', '', 'pits', 'stain', 'chip-r')


def by_chance(rng):
    """A course nobody planned: long stones and short ones by turns."""
    out, x = [], int(rng.integers(0, 24))
    start = x
    names, shares = zip(*UNSEEN)
    while x < WIDTH + start - 60:
        out.append((x, str(rng.choice(names, p=shares)), str(rng.choice(WORN))))
        x += int(rng.integers(34, 62) if len(out) % 2 else rng.integers(14, 28))

    return tuple(out)


def laid(canvas, stones, y, tall, until=None):
    """Stones side by side from their first columns on, each up to the next one's joint; the last meets the first."""
    ends = [first for first, *_ in stones[1:]] + [until or stones[0][0]]
    for i, ((first, tone, wear), end) in enumerate(zip(stones, ends)):
        wide = (end - first) % WIDTH
        columns = (np.arange(wide) + first) % WIDTH
        rows = (np.arange(tall + 1) + y) % len(canvas)
        canvas[np.ix_(rows, columns)] = [*inks(tone)[JOINT], 255]
        made = stone(wide - 1, tall, tone, wear, seed=first * 7 + y + i)
        at = np.ix_(rows[:-1], columns[:-1])
        canvas[at] = np.where(solid(made)[..., None], made, canvas[at])


def wall(seed=11):
    rng = np.random.default_rng(seed)
    out = clear(COURSES * PITCH, WIDTH)
    for course in range(COURSES):
        laid(out, SEEN.get(course) or by_chance(rng), course * PITCH, PITCH - 1)
    half = PITCH // 2
    for row in (0, half):
        laid(out, THIN, THIN_COURSE * PITCH + row, half - 1, until=THIN_TO)

    return out


def kerb():
    out = clear(KERB + 1, WIDTH)
    laid(out, KERB_STONES, 0, KERB)

    return out


class Layer(SimpleNamespace):
    """In the place of a `Mason`: whatever stone it is handed, it gives one of the court's laterite of that size."""

    def finished(self, _, size, place=(0, 0)):
        self.laid += 1

        return stone(*size, self.tone, self.wear.get(self.laid, ''), seed=self.seed + self.laid * 13)


def layer(tone, seed, wear=None):
    """`wear`: what the first, the second, the third stone it gives has suffered, by number."""
    short = [clear(8, wide) for wide in (14, 22, 12, 30, 17)]

    return Layer(tone=tone, seed=seed, wear=wear or {}, laid=0, short=short, random=np.random.default_rng(seed))
