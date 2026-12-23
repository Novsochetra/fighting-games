"""The water that runs on under the floors: low arches of it, stubs of columns in them. Part of the gallery's back wall
(bm_scene_pass_wall.py), behind the piers the kit draws; what lies in it is in bm_scene_pass_below.py."""
import numpy as np

from bm_kit_matter import noise
from bm_scene_pass_parts import LEFT, TALL, WIDE
from bm_scene_pass_road import BROKEN, DRAIN, DRAIN_ROOF, DRAIN_WATER, LOW_WATER, UNDERCUT, WATER, columns


def undercut(out):
    """The gallery stands in the same water: low arches of it, the piers mirrored, streaks of the day on it."""
    for span in UNDERCUT:
        flooded(out, span, WATER, 170)

    # the day falls between the hall's two, so the side of each that is turned to it is the light one
    for span, lit_from in zip(BROKEN, ('right', 'left', 'right', 'left')):
        flooded(out, span, LOW_WATER, 197, lit_from)

    # the fall comes down beside the drain's mouth, so its light goes in from the left
    for span in DRAIN:
        flooded(out, span, DRAIN_WATER, DRAIN_ROOF, 'left')

    return out


def flooded(out, span, line, roof, lit_from='right'):
    """One low arch from the row `roof` down, its water from the row `line`."""
    x, y = columns()[None], np.arange(TALL)[:, None]
    long = noise((WIDE, TALL), (17, 1.4), 90)
    near = noise((WIDE, TALL), (7, 1.2), 91)
    first, last = span

    # the farther it goes in the darker, and the day comes in from one side of it
    far = np.clip(1 - ((last - x) if lit_from == 'right' else (x - first)) / 60, 0, 1)
    air = 0.08 + 0.12 * far - 0.06 * ((x // 9 + y // 7) % 2 == 0)
    down = np.clip((y - line) / (TALL - line), 0, 1)
    water = 0.24 + 0.2 * far - 0.1 * down + 0.16 * (long > 0.46) + 0.2 * (near > 0.66) * (1 - down)
    light = np.where(y < line, air, np.where(y == line, 0.86, water))

    inside = (x >= first - 2) & (x < last + 2) & (y >= roof)
    here = np.broadcast_to(inside, light.shape)
    out.light[here] = np.clip(light, 0.06, 0.95)[here]
    out.ink[here] = np.where(np.broadcast_to(y, light.shape) < line, 'slate', 'wet')[here]
    for middle in range(first + 10, last, 24):
        short(out, middle, line, roof)


def short(out, middle, line, roof, wide=7):
    """A stub of a column behind, down into the water and broken up in it."""
    left, head = middle - LEFT - wide // 2, roof + 7
    for row in range(roof + 2, min(TALL, line + 20)):
        sway = 0 if row < line else round(1.4 * np.sin(row * 1.3 + middle))
        if row > line and (row * 7 + middle) % 5 in (0, 2):
            continue

        for i in range(-1 if row < head else 0, wide + (1 if row < head else 0)):
            out.light[row, left + i + sway] = (0.56 if i < 2 else 0.4 if i < wide - 2 else 0.2) if row <= line else 0.36 - 0.03 * (i > 3) - 0.004 * (row - line)
            out.ink[row, left + i + sway] = 'slate' if row <= line else 'wet'
