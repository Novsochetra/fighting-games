"""What each of the Lion Terrace's piers lies down as (`topples/sp-terrace-rubble.png`, `-left.png`): its lowest
courses still standing where it broke off, two lumps of it that parted as they struck and lie aslant with toothed
ends, and its bricks strewn round them, whole, halved and in bats, at every angle, in their own dust. What people have
set at the lions' feet stands clear of it (sp_zone_terrace_clear.py); what had no room there went over the flags' lip
onto the ledge below.
"""
import math

import numpy as np
from scipy import ndimage

from sp_mason import COURSE, rgb
from sp_mason_bricks import edged
from sp_mason_wear import steps
from sp_topples_lean import turned
from sp_topples_shape import picture
from sp_zone_terrace_clear import cleared, ledge
from sp_zone_terrace_heap import Heap, shaded

SIZE, FOOT = (128, 68), (36, 43)
# the pier's foot stands a step over the flags it falls on, which go down this far from it
STEP = 8
DUST = [(236, 204, 158), (212, 172, 130), (168, 134, 112)]
SHADE = (74, 82, 88)
CORE_TONES = [6, 3, 1]
RAW = 3
# where it stands in the zone (`at`) and which way it falls, its stump, then its lumps (courses from its foot, middle,
# how deep they are sunk, how they lean), then loose bricks: (x, long, thick, degrees), each let down on whatever lies
# there already; the first ones lie behind the lumps, `below` on the ledge under the flags, `drifts` runs of its dust;
# `core` darker bricks from its middle, the box (left, right, top, bottom) whose far lower corner is in `shade`, and the
# one where a lump shows its `raw` broken end: brick, never so dark that it looks burnt
LEFT = dict(
    at=(100, 1),
    step=FOOT[0] + 12,
    stump=(22, [(0, 0), (4, 4), (8, 11), (14, 6), (18, 13), (22, 17)]),
    lumps=[((6, 10), 39, -7, 14), ((1, 4), 38, -1, -10)],
    behind=[(5, 8, 4, 0), (8, 6, 4, 30), (52, 8, 4, 0), (72, 8, 4, 0), (75, 7, 4, 14), (84, 9, 4, 0), (94, 7, 4, 0), (102, 7, 4, 6)],
    before=[(2, 5, 3, 0), (11, 5, 3, 0), (39, 7, 4, 0), (47, 8, 4, 8), (50, 5, 3, 62), (73, 5, 3, -30), (103, 5, 3, 40)],
    below=[(41, 8, 4, 0), (48, 7, 4, 18), (46, 6, 4, -8), (57, 8, 4, 0), (66, 6, 4, -26), (79, 8, 4, 0), (86, 5, 3, 48), (98, 7, 4, 0)],
    drifts=[(40, 60), (66, 82), (94, 107)],
    core=[(31, 8, 4, 0), (41, 7, 4, 8), (35, 7, 4, -14)],
    shade=(28, 52, 15, 36),
    raw=(24, 29, 19, 31),
)
RIGHT = dict(
    at=(272, -1),
    step=FOOT[0] + 16,
    stump=(26, [(0, 0), (6, 8), (11, 4), (17, 13), (23, 19)]),
    lumps=[((1, 5), 43, -6, -12)],
    behind=[(2, 6, 4, 0), (52, 7, 4, 0), (64, 8, 4, 0), (76, 8, 4, 0), (77, 7, 4, -20), (99, 7, 4, 8), (98, 5, 3, -40)],
    before=[(39, 7, 4, 0), (45, 8, 4, -10), (48, 6, 4, 34), (75, 5, 3, 0), (79, 7, 4, 16), (96, 6, 4, 0), (101, 4, 3, 26)],
    below=[(38, 7, 4, 0), (45, 8, 4, 0), (43, 6, 4, 14), (57, 7, 4, -20), (70, 8, 4, 0), (76, 6, 4, 30), (92, 8, 4, 0), (90, 6, 4, -12)],
    drifts=[(40, 56), (70, 104)],
)
# how much of a lump, from its upper side, stands out of the heap
SHOWN = 17


def standing(shell, rows, outline):
    """its lowest courses, broken off along `outline`"""
    wall = shell.wall()
    wall.without(0, wall.height - rows)
    for x, top in enumerate(steps([point for point in outline if point[0] < wall.width], wall.width)):
        wall.kind[:top, x] = 0
        if top < rows:
            wall.tone[top, x] = min(8, wall.tone[top, x] + 2)

    return edged(wall.pixels()).astype(np.uint8)


def lump(shell, start, end, rng):
    """courses `start` to `end` of it from its foot, both ends and its under side toothed brick by brick"""
    wall = shell.wall(lying=True)
    foot, top = wall.height - COURSE * start, max(0, wall.height - COURSE * end)
    wall.kind[:top] = 0
    wall.kind[foot:] = 0
    wall.kind[:, SHOWN:] = 0
    for low, high in ((0, 6), (6, 12), (12, SHOWN)):
        wall.kind[top:top + int(rng.choice([0, 3, 5])), low:high] = 0
        wall.kind[foot - int(rng.choice([0, 2, 5])):foot, low:high] = 0

    for y in range(top, foot, COURSE):
        wall.kind[y:y + COURSE, SHOWN - int(rng.choice([0, 2, 4])):] = 0

    pixels = edged(wall.pixels()).astype(np.uint8)
    rows = np.nonzero(pixels[..., 3].any(axis=1))[0]

    return pixels[rows[0]:rows[-1] + 1, :SHOWN + 2]


def dusted(out, spans, rng, floor):
    """low drifts of brick dust between the lumps, thin at their ends, lit along their tops"""
    for start, end in spans:
        for x in range(start, end):
            share = (x - start) / (end - start)
            high = round(3.4 * math.sin(math.pi * share) + rng.uniform(-0.6, 0.6))
            for row in range(max(0, high)):
                out[floor[x] - row, x] = (*DUST[0 if row == high - 1 and share < 0.6 else 1 if share < 0.7 else 2], 255)

        for x in range(start - 3, end + 6):
            if 0 <= x < out.shape[1]:
                out[floor[x] + 1, x] = (*SHADE, 255) if rng.random() < 0.72 else out[floor[x] + 1, x]


def warmed(out, shell, box):
    """the darkest of a broken end taken up its own clay's ramp, its lit edge and its deepest joints a step apart"""
    left, right, top, bottom = box
    core = np.array([rgb(tone) for tone in shell.CORE])
    part = out[top:bottom, left:right]
    for y, x in zip(*np.nonzero(part[..., 3])):
        step = int(np.abs(core - part[y, x, :3]).sum(axis=1).argmin())
        if step < RAW:
            part[y, x, :3] = core[RAW + (step > 0) + (step > 1) - (x == part.shape[1] - 1)]


def swept(out, floor):
    """what an offering that stands there leaves of a drift: no shade with nothing over it, no crumb in the air"""
    for x, row in enumerate(floor):
        if not out[row, x, 3]:
            out[row + 1:row + 3, x] = 0

    pieces, count = ndimage.label(out[..., 3] > 0, np.ones((3, 3)))
    for index in range(1, count + 1):
        ys, xs = np.nonzero(pieces == index)
        if len(ys) < 5 and (ys < floor[xs]).all():
            out[ys, xs] = 0


def crumbs(out, rng, floor):
    for _ in range(26):
        x = int(rng.integers(38, 106))
        out[floor[x] + int(rng.integers(0, 3)), x] = (*DUST[int(rng.integers(0, 3))], 255)


def fallen_pier(out, shell, plan, rng, upright):
    """its stump, and the lumps of it that lie before the stump"""
    flat = FOOT[1]
    stump = standing(upright or shell, *plan['stump'])
    turned(out, stump[:, ::-1] if upright else stump, 3, (FOOT[0] - 1, flat - STEP + 1))

    for (start, end), x, sunk, lean in plan['lumps']:
        piece = lump(shell, start, end, rng)
        turned(out, piece, 90 + lean, (x - piece.shape[0] // 2, flat + sunk))


def dropped(heap, spots, tones, every=1):
    for i, spot in enumerate(spots):
        heap.drop(spot, tones[i * every % len(tones)])


def toned(out, shell, plan):
    if 'shade' in plan:
        shaded(out, plan['shade'])

    if 'raw' in plan:
        warmed(out, shell, plan['raw'])


def rubble(shell, plan, seed, upright=None):
    """`plan` as the strip has it, falling right. The pier that falls left is turned round by the game, so its stump
    is that of the pier as it stood (`upright`), in a mirror"""
    rng = np.random.default_rng(seed)
    out = np.zeros((SIZE[1], SIZE[0], 4), np.uint8)
    ground = np.where(np.arange(SIZE[0]) < plan['step'], STEP, 0)
    floor = FOOT[1] - ground
    tones = [[rgb(shell.FACE[i]) for i in ramp] for ramp in ((8, 6, 4), (7, 5, 3), (9, 7, 5))]
    sun = -1 if upright else 1

    dusted(out, plan['drifts'], rng, floor)
    dropped(Heap(out, FOOT[1], ground, sun), plan['behind'], tones[:2])
    fallen_pier(out, shell, plan, rng, upright)
    for x in range(SIZE[0]):
        out[floor[x] + 1:, x] = 0

    dusted(out, plan['drifts'], rng, floor)
    front = Heap(out, FOOT[1], ground, sun)
    dropped(front, plan['before'], tones, every=2)
    dropped(front, plan.get('core', []), [[rgb(shell.CORE[i]) for i in CORE_TONES]])
    toned(out, shell, plan)

    crumbs(out, rng, floor)
    cleared(out, plan['at'], FOOT)
    swept(out, floor)
    dropped(Heap(out, *ledge(plan['at'], FOOT, SIZE[0]), sun), plan['below'], tones)

    return picture(out)
