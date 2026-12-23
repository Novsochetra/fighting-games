"""What time has done to the temple across the moat: the dressed stones gone from the great tower's right
side, so its rough core stands bare down to the heap they fell in, the galleries at its foot. All of it is
set down once, as it is close by, and drawn from as far as `away` says, so every size of it is the same ruin."""
import numpy as np

from bm_scene_crossing_tower import cornice, corner_tower, gable, lay_row

# from the tower's middle to the right, under its last cornice: (row, how far out). Its dressed face holds
# as far as the first, its core stands behind that as far as the second, wider toward its foot
FACE = ((93, 30), (96, 23), (102, 15), (110, 17), (118, 21), (126, 28), (136, 36))
CORE = ((93, 31), (101, 33), (109, 33), (117, 37), (126, 43), (136, 50))


def core_course(tones, rows, span, away, random):
    """One rough course of the core, in the shade: small stones, no two as long, dark between them."""
    (top, foot), (left, right) = rows, span
    x = left
    while x < right:
        end = min(right, x + max(2, away.long(random.uniform(4, 8))))
        tones[top:foot, x:end] = random.choice((2.5, 3.0, 3.0))
        tones[top, x:end] = random.choice((3.5, 3.5, 4.0))
        tones[top:foot, end - 1] = 2.0
        x = end


def breached(tones, away, seed=5):
    """The dressed courses end where they broke, no two alike: some stick out with the light on them, some
    have a stone gone, and beside them the core goes on down into the heap."""
    random = np.random.default_rng(seed)
    row, above = FACE[0][0], None
    while row < FACE[-1][0]:
        tall = int(random.integers(3, 6))
        out = np.interp(row + tall / 2, *zip(*FACE)) + random.uniform(-2.6, 2.6)
        core = np.interp(row + tall / 2, *zip(*CORE)) + random.uniform(-1.4, 1.4)
        stone, gone = random.uniform(4, 8), random.uniform()
        top, foot = away.row(row), min(tones.shape[0], away.row(row + tall))
        edge, first = away.across(out), away.across(out - stone)
        row += tall
        if foot <= top:
            continue

        tones[top:foot, away.across(core):away.across(48)] = np.nan
        core_course(tones, (top, foot), (edge, away.across(core)), away, random)
        kept = tones[top:foot]
        kept[:, first:edge] = 3.5
        kept[0, first:edge] = 5.5 if above is None or edge >= above else 4.5
        kept[:, edge - 1] = 3.0
        if gone < 0.4:
            kept[-1 if foot - top < 3 else 1:, first:first + max(1, away.long(3))] = 2.0

        above = edge

    return tones


def block(tones, left, foot, wide, tall, tilt=0, face=4.0):
    """One squared stone where it fell: the sun along its top and down its left end, shade under it."""
    for up in range(tall):
        slip = round(tilt * up)
        row = foot - up
        if not (0 <= row < tones.shape[0]):
            continue

        tones[row, left + slip:left + slip + wide] = face if up < tall - 1 else face + 2
        tones[row, left + slip] = face + 1
        tones[row, left + slip + wide - 1] = 3.0

    if foot + 1 < tones.shape[0]:
        tones[foot + 1, left:left + wide] = 2.5


def slope(tones, away, first, last, foot=144, seed=11):
    """Blocks poured down from `first` (out from the tower's middle, row) to `last`, the upper ones first."""
    random = np.random.default_rng(seed)
    (left, high), (right, low) = first, last
    tops = lambda x: np.interp(x, (left - 14, left, left + 14, right), (high + 9, high, high + 3, low)) + 3 * np.sin(x * 0.31)
    # nothing is seen through it: between its stones lies their own shade
    for out in np.arange(left - 14, right, 0.5):
        tones[away.row(tops(out) + 1):, away.across(out)] = 2.5

    for row in range(high, foot, 3):
        x = left - 16 + int(random.integers(0, 5))
        while x < right:
            wide, tall, step = int(random.integers(5, 11)), int(random.integers(3, 7)), int(random.integers(-1, 3))
            # the slope looks away from the sun: only what stands out of it takes the light
            face, tilt = float(random.choice((3.0, 3.5, 3.5, 4.0, 5.0))), float(random.choice((-0.5, 0, 0, 0, 0.5)))
            if row - tall >= tops(x + wide / 2) - 2:
                block(tones, away.across(x), away.row(row), max(3, away.long(wide)), max(2, away.long(tall)), tilt, face)

            x += wide + step

    return tones


def gallery(tones, away, span, row):
    """A length of roofed gallery: its crest of stone buds, its courses of roof, a wall with windows; its far
    end has gone down in steps."""
    left, right, top = away.across(span[0]), away.across(span[1]), away.row(row)
    keep = tones.copy()
    courses = ((3, 6.5), (2, 5.5), (1, 5.0), (0, 6.0), (-1, 5.0), (-2, 6.5), (0, 3.0)) if away.size > 0.75 else ((2, 6.5), (1, 5.0), (0, 5.5), (-1, 6.5), (0, 3.0))
    for down, (inset, tone) in enumerate(courses):
        lay_row(tones, top + down, left + inset, right, tone, tone, right)

    wall = top + len(courses)
    tones[wall:, left:right] = 5.0
    for step, x in enumerate(range(left + 4, right - 1, 5 if away.size < 0.75 else 6)):
        tones[top - 1 - (away.size > 0.75):top, x] = 6.5
        tones[top - 1, x + 1] = 4.0

    for out in range(span[0] + 7, span[1] - 5, 10):
        x = away.across(out)
        tones[wall + 2:wall + 2 + away.long(6), x:x + away.long(4)] = 2.5
        tones[wall + 2:wall + 2 + away.long(6), x + 1] = 4.5
        tones[wall + 1, x - 1:x + away.long(4) + 1] = 6.5

    for down in range(tones.shape[0] - top + 2):
        torn = left + away.long(12) - round((down // 4) * 2.6 + (down // 4 % 2) * 1.5)
        line = top - 2 + down
        tones[line, :max(0, torn)] = keep[line, :max(0, torn)]

    return tones


def corner_pavilion(tones, away, out, head):
    """The gallery's corner tower, its own lotus long fallen."""
    middle, deep = away.across(out), 3 if away.size > 0.7 else 2
    lows = [away.row(head + down) for down in (12, 22)] + [tones.shape[0]]
    for row, low, half in zip([away.row(head + down) for down in (4, 12, 22)], lows, [away.long(half) for half in (5, 8, 10)]):
        tones[row:low, middle - half:middle + half + 1] = 5.0
        tones[row:low, middle - half:middle - half // 2] = 6.0
        tones[row:low, middle + half // 3:middle + half + 1] = 3.5
        cornice(tones, middle, row, half, deep)
        tones[row + deep + 1:low, middle - 1:middle + 2] = 3.0

    gable(tones, middle, away.row(head + 20), away.long(5), away.long(9))
    for x, lit in ((-8, True), (8, False)):
        corner_tower(tones, middle + away.long(x), away.row(head + 21), lit, away.long(6))

    return tones
