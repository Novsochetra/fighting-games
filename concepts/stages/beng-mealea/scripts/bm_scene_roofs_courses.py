"""The broken top of the gallery's wall, stone by stone, and the doors that stand one behind another in
it: what the roofs' cold heart, the undercroft and the fall are all drawn with."""
import numpy as np

from bm_inks import MOSS
from bm_kit_matter import ramp

COLD = ramp('#17324c', '#1f4160', '#2a5378', '#38668b', '#4c7d9e', '#6d9db6', '#9bc2d0', '#cfe6e6')
SUNLIT = ramp('#8a775c', '#c09152', '#e9b957', '#fddb7c')
COURSE = 8
# the cold wall, step for step, in the shade and in three strengths of the evening: a ray lifts the blue
# through a pale green-grey to gold, never through brown
EVENINGS = np.stack([
    COLD,
    ramp('#1f4560', '#2b5670', '#3b6b82', '#528393', '#739da0', '#9cb9ab', '#c8d3b4', '#e9e9cc'),
    ramp('#315f73', '#45768a', '#628f98', '#86a89f', '#adbe9f', '#d3d2a0', '#eee3ab', '#fbf2cd'),
    ramp('#5b8a90', '#7ba298', '#a1b89a', '#c7ca96', '#e7d990', '#f8e59b', '#fff0b8', '#fff9de'),
])
# and of the pale day far down, where the last of the gold has gone out of it
DAYS = np.stack([
    COLD,
    ramp('#1f3e59', '#2c5270', '#3b6988', '#51809c', '#6d9bb0', '#91b8c5', '#b9d5d8', '#dcece8'),
    ramp('#2b5069', '#3c6880', '#518297', '#6c9dad', '#8db8c0', '#b1d0d1', '#d0e4df', '#e9f3ea'),
    ramp('#3d667a', '#528091', '#6d9aa8', '#8db5bd', '#aecdce', '#cbe1dc', '#e2efe7', '#f5faf0'),
])


def broken_courses(rgb, solid, line, spans):
    """The wall's upper courses stone by stone, so it breaks off in whole stones: one is there where its
    middle lies under `line`. The last of the sun is on the open top and left of each."""
    random = np.random.default_rng(14)
    for first, last, foot in spans:
        solid[:foot, first:last] = False
        for row in range(int(line[first:last].min()) // COURSE * COURSE, foot, COURSE):
            x = first - int(random.integers(0, 12))
            while x < last:
                wide = int(random.integers(10, 20))
                left, right = max(x, first), min(x + wide, last)
                if right - left > 3 and line[min((left + right) // 2, len(line) - 1)] <= row + 3:
                    stone(rgb, solid, (left, row, right, min(row + COURSE, foot)), int(random.integers(2, 4)))

                x += wide

    lit_by_sun(rgb, solid, spans)


def stone(rgb, solid, box, tone):
    left, top, right, bottom = box
    solid[top:bottom, left:right] = True
    rgb[top:bottom, left:right] = COLD[tone]
    rgb[top + 1:bottom - 1, left + 1] = COLD[tone + 1]
    rgb[top + 1, left + 1:right - 1] = COLD[tone + 2]
    rgb[bottom - 2, left + 2:right - 1] = COLD[tone - 1]
    rgb[bottom - 1, left:right] = COLD[0]
    rgb[top:bottom, right - 1] = COLD[0]


def lit_by_sun(rgb, solid, spans):
    """Gold on the open top and left of the wall, in the dark line that parts it from the gold behind."""
    for first, last, foot in spans:
        area = slice(0, foot), slice(first, last)
        part, here = rgb[area], solid[area].copy()
        around = np.pad(here, 1, mode='edge')
        around[0] = False
        above, below = around[:-2, 1:-1], around[2:, 1:-1]
        left, right = around[1:-1, :-2], around[1:-1, 2:]
        over = np.pad(above, ((1, 0), (0, 0)))[:-1]
        part[here & ~over] = SUNLIT[1]
        part[here & ~left] = SUNLIT[2]
        part[here & ~above] = SUNLIT[3]
        line = ~here & (below | left | right)
        part[line] = COLD[0]
        solid[area] |= line
        grown_over(part, here & ~above, first)


def grown_over(part, tops, seed):
    """Dry moss on some of the broken stones, down over their edge."""
    random = np.random.default_rng(seed + 3)
    rows, columns = np.nonzero(tops)
    for start in random.choice(len(rows), 5, replace=False):
        for across in range(int(random.integers(5, 10))):
            x = columns[start] + across
            if x < tops.shape[1] and tops[rows[start], x]:
                for down in range(int(random.integers(1, 5))):
                    part[rows[start] + down, x] = MOSS['roof'][max(2, 5 - down)]


def doors(pixels, box, last, tones=COLD):
    """The temple's doors stand one behind another: each frame narrower and paler than the one before,
    with its lintel and its sill, down to `last`, the colours of what is seen through the furthest."""
    left, top, right, bottom = box
    down = min(5, (bottom - top - 12) // 6)
    for step, tone in enumerate((1, 2, 1, 3, 2)):
        inset = step * 5
        head = top + step * down
        foot = bottom - step
        area = pixels[head:foot, left + inset:right - inset]
        area[..., :3] = tones[tone]
        area[:, 0, :3] = tones[0]
        area[:, -1, :3] = tones[0]
        area[0, :, :3] = tones[0]
        area[1:3, 1:-1, :3] = tones[tone + 2]
        area[2:, 1, :3] = tones[tone + 1]
        area[-2:, 1:-1, :3] = tones[tone + 2]

    inside = pixels[top + down * 5:bottom - 5, left + 25:right - 25]
    share = np.linspace(0, len(last) - 1, inside.shape[0]).round().astype(int)
    inside[..., :3] = np.array(last)[share][:, None]
    middle = inside.shape[1] // 2
    inside[-(inside.shape[0] * 3 // 5):, middle - 2:middle + 2, :3] = last[-1]
