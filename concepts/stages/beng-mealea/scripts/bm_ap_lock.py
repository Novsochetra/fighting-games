"""One lock of her hair, pixel by pixel along a curve: a body in steps of her ramp, lit on the side
toward the light, which runs out to a tip and ends in a line one pixel thick.
"""
from dataclasses import dataclass

import numpy as np

from bm_ap_curve import around, line_through, measured, smooth
from bm_ap_flash import flashed
from bm_ap_inks import HAIR_INKS, WARM_INKS

LIGHT_FROM = np.array([-0.66, -0.75])
# a lock keeps its width so far, then runs out to its tip
FULL = 0.4
# from where to where along it takes the light as a lock of its own
OWN = (0.4, 0.86)
# thinner than this it is only a line
THIN = 1.3
# two locks part where the way between them is wider than this, the notch closing toward each of them
PARTS = 7.5
# each strand darkens toward its tip a little sooner or later than the one beside it
SOONER = np.array([0.0, 0.13, -0.07, 0.08, 0.17, -0.03, 0.1])


@dataclass(frozen=True)
class Lock:
    """`tone` is the step of the ramp its middle has; `strands` are thin lines in it: where across
    (-1 to 1), from and to where along, and how many steps lighter or darker; `streak` is a pale one, which
    has a step of the ramp in place of a change of it.
    A `lifted` lock begins as a hair's breadth, where it leaves her scalp; a `short` one ends beside a
    longer one and has no line of its own at its tip. One that strikes `flashes`: where along it the light
    begins on its outer edge, where all of it is pale, and its palest step of the ramp. It `parts` from the one
    beside it where the way between them is wider than that."""

    wide: float
    tone: int
    strands: tuple = ()
    streak: tuple = ()
    lifted: bool = False
    short: bool = False
    flashes: tuple = ()
    parts: float = PARTS


def widths(along, lock):
    rest = np.clip((along - FULL) / (1 - FULL), 0, 1)
    root, whole = (0.2, 0.3) if lock.lifted else (0.55, 0.16)

    return lock.wide * (1 - rest**1.35) * (root + (1 - root) * np.clip(along / whole, 0, 1))


def fading(offset, along, half):
    """How many steps darker a strand is so far down: every one of them on its own row."""
    late = SOONER[np.round(offset + 70).astype(int) % len(SOONER)] * (half > 1.6)

    return (along > 0.72 + late).astype(int)


def haired(tone, offset, along, warm):
    """The inks of these steps of her ramp; the green-grey she goes home in has come so far down the lock,
    on one strand further than on the next."""
    cool = np.array(HAIR_INKS)[np.clip(tone, 0, 7)]
    if not warm:
        return cool

    late = SOONER[np.round(offset / 2 + 70).astype(int) % len(SOONER)] * 2 * warm * (1 - warm) * 2
    gone = (along < warm + late) & (tone < 5)

    return np.where(gone, np.array(WARM_INKS)[np.clip(tone, 0, 3)], cool)


def shone(tone, offset, along, shine):
    """The light on her crown runs a way down her hair, on one strand further than on the next. With a place it begins
    at, the lock comes up dark from her scalp and takes the light as it bends."""
    if not shine:
        return tone

    begins, long = shine
    down = along - begins - long * SOONER[np.round(offset * 0.8 + 73).astype(int) % len(SOONER)] * 6
    palest = 4 if begins else 5
    lit = np.select([down < long * 0.35, down < long * 0.7, down < long], [palest, 4, 3], 0)
    if begins:
        tone = np.where(down < -0.5 * begins, np.minimum(tone, 1), np.where(down < 0, np.minimum(tone, 2), tone))
        lit = np.where(down < 0, 0, lit)

    return np.where(tone > 0, np.maximum(tone, lit), tone)


def streaks(points, lock):
    """The pixels of its pale streaks and their steps: each unbroken however the lock bends, the palest two wide
    until it dims, any other one."""
    # close enough that none skips a column where a long lock is stretched
    curve = smooth(points, 16)
    along, left = measured(curve)
    half = widths(along, lock)[:, None] / 2
    for place, start, end, bright in lock.streak:
        for first, last, step in ((start, end - 0.14, bright), (end - 0.14, end, bright - 1)):
            part = (along >= first) & (along <= last)
            upright = np.abs(np.diff(curve[part], axis=0)).sum(0) @ (-1, 1) > 0
            for x, y in line_through((curve + left * half * place)[part]):
                yield x, y, step
                if step == 6:
                    yield (x + 1, y, step) if upright else (x, y + 1, step)


def toned(lock, across, along, half, lit):
    """The step of the ramp of each body pixel: `across` runs from -1 to 1, `lit` toward the light."""
    tone = np.full(across.shape, lock.tone)
    # the edge toward the light is a step paler again, so each lock stands off the one behind it
    edge = (lit > 0.42) & (np.abs(across) * half > half - 1.1) & (half > 1.6)
    tone += (lit > 0.42).astype(int) + edge - (lit < -0.4) - fading(across * half, along, half)
    for i, (place, start, end, step) in enumerate(lock.strands):
        ends = end - 0.12 * ((i + lock.tone + lock.wide) % 2)
        tone += step * ((np.abs(across - place) * lock.wide / 2 < 0.55) & (along > start) & (along < ends))

    # the deepest tone lies only on the side turned from the light
    return np.clip(tone, np.where(lit > -0.25, 2, 1), 4)


def lock_on(grid, points, lock, leans=0, shine=0, warm=0):
    """The body of the lock and the thin line it ends in: rows, columns, inks and how far along, then the
    dots of the line. `leans` is where across its broad lock it lies, -1 to 1, `shine` where on it her crown's
    light begins and how far it runs and `warm` how far the green-grey."""
    rows, columns, nearest, offset, left, along, curve = around(grid, points, lock.wide / 2 + 1.5)
    wide = widths(along, lock)
    half = wide[nearest] / 2
    body = (np.abs(offset) <= half) & (wide[nearest] >= THIN)
    # the last of the body is two pixels, then one
    body |= (wide[nearest] >= THIN / 2) & (wide[nearest] < THIN) & (np.abs(offset + 0.3) < 0.55)

    place = offset / np.maximum(half, 0.5)
    far = along[nearest]
    # as one with its broad lock at first, and a lock of its own by the time it parts from it: the shade
    # draws back to its far side little by little and ends in a point
    own = np.clip((far - OWN[0]) / (OWN[1] - OWN[0]), 0, 1)
    side = place * (0.5 + 0.5 * own) + 0.9 * leans * (1 - own)
    tone = shone(toned(lock, place, far, half, side * (left @ LIGHT_FROM)), offset, far, shine)
    tone = flashed(tone, offset, far, half, lock.flashes)

    inks = haired(tone, offset, far, warm)

    return (rows[body], columns[body], inks[body], far[body]), curve[(wide < THIN) & (not lock.short)]
