"""What hangs from the ends of the raiders' rope bridge once its planks are gone: a splintered board at either end,
unlike in length, out of the torn bridge painted in `pk-works`; the snapped rope, long at the near post and short
over the last tie at the far one; and frayed strands under the boards. `pk_shared_bridge.py` lays them out and saves
them, so they share the bridge's own palette.
"""
import math

from pk_shared_lib import inked, lined, set_on
from pk_sheet import clear, cut, sheet
from pk_wall_painted_bridge import level_rope, upright_rope

HEIGHT = 62
# the ends of the torn boards on the halved sheet, as long as they stick out over the gap
SPLINTERS = ((74, 68, 83, 74), (174, 68, 181, 74))
STRANDS = ((37, 35, 43, 43), (159, 35, 165, 41))
# the rope that whips down, then sways: from where, how long, and how it leans at its two ends in every frame,
# 0 level and 90 straight down
NEAR = {'at': (-14, -16), 'length': 38, 'tips': (5, 3, 4)}
FAR = {'at': (8, -11), 'length': 11, 'tips': (6, 3, 5)}
WHIP = (((20, 30), (-20, 5)), ((24, 62), (0, 30)), ((16, 108), (20, 84)))
SWAY = (0, 1, 2, 1)
TIE = 9


def works(box):
    return inked(cut(sheet('pk-works'), box))


def path(length, first, last):
    """The rope's own pixels from where it is tied, one step after another, bending from one lean to the other."""
    x = y = 0.0
    points = [(0, 0)]
    for step in range(length):
        # it bends most where it is tied, and hangs straight from there on
        share = min(1, 2.2 * step / length)
        lean = math.radians(first + (last - first) * share)
        x, y = x + math.cos(lean), y + math.sin(lean)
        points.append((round(x), round(y)))

    return points


def dot(out, x, y, colour):
    if 0 <= y < out.shape[0] and 0 <= x < out.shape[1]:
        out[y, x] = colour


def rope(out, tied, points, facing):
    """The painted rope, two pixels thick; a level run is thick downward, a hanging one across."""
    lit, dark = level_rope(len(points))
    for i, (x, y) in enumerate(points):
        before = points[max(0, i - 2)]
        level = abs(x - before[0]) > abs(y - before[1])
        beside = (0, 1) if level else (1, 0)
        dot(out, tied[0] + facing * x, tied[1] + y, lit[i])
        dot(out, tied[0] + facing * x + beside[0], tied[1] + y + beside[1], dark[i])


def frayed(out, end, tips, push):
    """The strands its end comes apart into, each a pixel wide and of its own length."""
    strands = level_rope(max(tips))
    for i, length in enumerate(tips):
        for step in range(length):
            aside = (i - (len(tips) - 1) / 2) * (0.6 + 0.5 * step) + push * step / 6
            dot(out, end[0] + round(aside), end[1] + 1 + step, strands[i % 2, step])


def strand(box, push):
    """One of the frayed bits under the boards, its lower half blown aside."""
    art = works(box)
    out = clear(len(art), art.shape[1] + 2)
    for row in range(len(art)):
        out = set_on(out, art[[row]], round(push * row / len(art)), row)

    return out


def frame(leans, push, loose, gap, walk):
    left, right = gap[0] - loose[0], gap[1] - loose[0]
    out = clear(HEIGHT, loose[1] - loose[0])
    for box, x in zip(STRANDS, (left + 1, right + 4)):
        out = set_on(out, strand(box, push), x, walk + 6)
    near, far = (works(box) for box in SPLINTERS)
    out = set_on(out, near, left, walk + 1)
    out = set_on(out, far, right - far.shape[1], walk + 1)
    out = set_on(out, upright_rope(7 - FAR['at'][1] - 1), right + TIE, walk + FAR['at'][1] + 1)

    for of, base, facing, lean in ((NEAR, left, 1, leans[0]), (FAR, right, -1, leans[1])):
        tied = (base + of['at'][0], walk + of['at'][1])
        points = path(of['length'], *lean)
        rope(out, tied, points, facing)
        end = points[-1]
        frayed(out, (tied[0] + facing * end[0], tied[1] + end[1]), of['tips'], push)

    return lined(out)


def far_rail(out, loose, gap, walk):
    """The rope still tight between the far post and its last tie."""
    right = gap[1] - loose[0]
    lit, dark = level_rope(12)
    for i in range(12):
        row = walk + FAR['at'][1] - round(i * 0.45)
        dot(out, right + 8 + i, row, lit[i])
        dot(out, right + 8 + i, row + 1, dark[i])

    return out


def torn(loose, gap, walk):
    frames = [frame(leans, 0, loose, gap, walk) for leans in WHIP]
    hangs = lambda push: ((10, 92 - 3 * push), (8, 62 - 7 * push))
    frames += [frame(hangs(push), push, loose, gap, walk) for push in SWAY]

    return [lined(far_rail(art, loose, gap, walk)) for art in frames]
