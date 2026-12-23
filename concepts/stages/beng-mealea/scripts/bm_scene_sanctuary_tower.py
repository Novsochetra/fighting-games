"""The last tower of the temple that still stands, far over the hollow: what the middle of the picture is once the
lamps are out. Flat tones and nothing between them, a step for every tier, the moon down its left side, one door. A
niche to a tier and never two side by side: nothing here may look back at anyone."""
import numpy as np
from PIL import Image

from bm_kit_heap_light import patchy
from bm_kit_matter import ramp

# doorway, the side the moon leaves, the front, what looks at the moon, its very edge
TONES = ramp('#12404f', '#195264', '#256778', '#458f95', '#84c1b2')
DARK, AWAY, FRONT, TURNED, EDGE = range(5)
SIZE = (72, 92)
MIDDLE, FOOT = 34, 91
# from its foot up: (half its width, rows of wall, how far the cornice over it stands out, rows of that)
TIERS = ((26, 6, 1, 2), (20, 20, 3, 3), (18, 7, 3, 2), (15, 7, 2, 2), (12, 6, 2, 2), (9, 5, 2, 2), (6, 4, 1, 2))
# what broke off its cornices, from the lowest up: (which, from its middle on, how wide, how many rows of it)
CHIPS = (
    (0, -27, 5, 1), (0, 2, 8, 1), (1, -23, 4, 2), (1, -9, 5, 1), (1, 9, 6, 2), (2, -15, 4, 1), (2, 1, 6, 1), (3, -17, 5, 2), (3, -3, 4, 1),
    (4, -8, 4, 1), (4, 3, 5, 2), (5, -11, 3, 2), (5, -2, 3, 1),
)
# where its right side came down: (row, last column that stands)
FALLEN = ((0, 34), (13, 36), (19, 39), (24, 38), (30, 44), (34, 47), (38, 46), (42, 52), (46, 54), (51, 51), (55, 48), (60, 50), (64, 53), (69, 51), (74, 55), (79, 72), (92, 72))
RUBBLE = ((56, 83, 7, 5), (62, 86, 8, 5), (49, 86, 6, 4), (67, 89, 5, 3), (54, 79, 5, 4), (60, 80, 3, 3))
# what has seeded itself on it, and one small tree near its top: (column, row under its foot, wide, tall)
GREEN = (
    (13, 49, 9, 5), (19, 38, 6, 4), (43, 50, 10, 5), (28, 17, 6, 4), (6, 82, 10, 5), (37, 29, 6, 3), (30, 59, 8, 4), (12, 71, 7, 4), (45, 72, 9, 5), (24, 82, 6, 3),
)
LEAVES = ramp('#174c5f', '#24697b', '#3f8a8a', '#6fb09a')


def slab(out, left, top, right, bottom, tone):
    out[top:bottom, max(0, left):right] = tone


def wall(out, half, top, bottom):
    """A tier of it: its corners step back twice, each step with a lit left side."""
    for inset, front in ((0, AWAY), (3, FRONT), (6, FRONT)):
        reach = half - inset
        if reach < 3:
            continue

        slab(out, MIDDLE - reach, top, MIDDLE + reach, bottom, front)
        slab(out, MIDDLE - reach, top, MIDDLE - reach + 2, bottom, TURNED if inset else EDGE)
        slab(out, MIDDLE + reach - max(2, reach // 3), top, MIDDLE + reach, bottom, AWAY)


def cornice(out, half, top, bottom):
    slab(out, MIDDLE - half, top, MIDDLE + half, bottom, FRONT)
    slab(out, MIDDLE - half, top, MIDDLE + half // 2, top + 1, EDGE)
    slab(out, MIDDLE + half // 2, top, MIDDLE + half, top + 1, TURNED)
    slab(out, MIDDLE - half + 1, bottom - 1, MIDDLE + half - 1, bottom, DARK)
    slab(out, MIDDLE + half // 2, top + 1, MIDDLE + half, bottom - 1, AWAY)


def chipped(out, which, half, top):
    """No cornice of it is one line from end to end: here a corner is gone, and there its edge."""
    for at, left, wide, deep in CHIPS:
        if at != which:
            continue

        first = MIDDLE + left
        outer = left <= -half + 1
        slab(out, first, top, first + wide, top + deep, -1 if outer else AWAY)
        # the break itself is paler than what the weather has had for longer
        out[top + deep - (not outer), first + wide - 1 if outer else first] = TURNED


def buds(out, half, top):
    """The leaf-shaped stones that stand on a cornice, taller at its corners and in its middle."""
    for at, tall in ((-half + 1, 4), (-half // 2, 3), (0, 5), (half // 2, 3), (half - 2, 4)):
        for up in range(tall):
            wide = 1 if up > tall - 3 else 2
            slab(out, MIDDLE + at, top - 1 - up, MIDDLE + at + wide, top - up, TURNED if at < half // 3 else FRONT)

        out[top - tall, MIDDLE + at] = EDGE if at < half // 3 else TURNED


def niche(out, foot, half, tall):
    """A door or a blind one: dark, under a gable that comes to a point."""
    slab(out, MIDDLE - half - 2, foot - tall - 1, MIDDLE + half + 2, foot, FRONT)
    slab(out, MIDDLE - half - 2, foot - tall - 1, MIDDLE - half, foot, EDGE)
    slab(out, MIDDLE - half, foot - tall, MIDDLE + half, foot, DARK)
    for up in range(half + 4):
        reach = half + 3 - up
        slab(out, MIDDLE - reach, foot - tall - 2 - up, MIDDLE + reach, foot - tall - 1 - up, FRONT if up % 3 else TURNED)
        out[foot - tall - 2 - up, max(0, MIDDLE - reach)] = EDGE


def broken(out):
    rows, columns = np.mgrid[:SIZE[1], :SIZE[0]]
    at, last = zip(*FALLEN)
    line = np.array(last)[np.searchsorted(at, rows[:, 0], 'right') - 1] + np.random.default_rng(3).integers(-1, 2, SIZE[1])
    gone = (columns >= line[:, None]) & (rows < 80)
    # the break is a face too, and it is turned away
    lip = ~gone & np.roll(gone, -2, 1) & (out >= 0)
    out[lip] = AWAY
    out[gone] = -1


def worn(out):
    """Its courses, seen here and there, and stones that lost their face."""
    random = np.random.default_rng(12)
    for row in range(6, FOOT - 6, 3):
        for _ in range(4):
            at, long = random.integers(4, SIZE[0] - 14), random.integers(3, 8)
            line = out[row, at:at + long]
            line[line == FRONT] = AWAY
            under = out[row + 1, at:at + 2]
            under[under == FRONT] = TURNED

    out[(out == EDGE) & (random.random(out.shape) < 0.16)] = TURNED


def overgrown(pixels):
    height, width = SIZE[1], SIZE[0]
    y, x = np.mgrid[:height, :width]
    for i, (column, foot, wide, tall) in enumerate(GREEN):
        across, up = (x - column) / (wide / 2), (foot - y) / tall
        rough = patchy(SIZE, (2.4, 2), 5 + i) * 0.4
        tuft = (np.hypot(across, np.maximum(up, 0)) + rough < 1) & (up > -0.5 + rough)
        tone = np.clip((up * 1.7 - across * 0.8 + 0.8 + rough).round(), 0, 3).astype(int)
        pixels[tuft, :3], pixels[tuft, 3] = LEAVES[tone][tuft], 255


def tower():
    out = np.full(SIZE[::-1], -1)
    foot = FOOT
    for i, (half, tall, over, thick) in enumerate(TIERS):
        wall(out, half, foot - tall, foot)
        if i:
            buds(out, half + over, foot - tall - thick)

        cornice(out, half + over, foot - tall - thick, foot - tall)
        chipped(out, i, half + over, foot - tall - thick)
        if i in (1, 2, 3):
            niche(out, foot, *((3, 12), (2, 3), (1, 3))[i - 1])

        foot -= tall + thick

    worn(out)
    broken(out)
    for x, y, wide, tall in RUBBLE:
        slab(out, x, y, x + wide, y + tall, AWAY)
        slab(out, x, y, x + wide - 1, y + 1, TURNED)

    pixels = np.zeros((*out.shape, 4), np.uint8)
    pixels[out >= 0, :3] = TONES[out[out >= 0]]
    pixels[out >= 0, 3] = 255
    overgrown(pixels)

    return Image.fromarray(pixels)
