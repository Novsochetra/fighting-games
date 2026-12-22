"""The causeway's two arches: low corbelled openings of sandstone blocks set in the laterite, looked
straight through to the gold water on the far side (`pd_zone_court_arch_view.py`). The first is clear
but for the panel of the kerb that lies at its foot,
the second steps in to a narrow crown and is half choked with its own fallen stones and a lotus. Row 0 lies on the screen's row 166; the water's own line in front of it is the flood's."""
import random

import numpy as np
from PIL import Image

from pd_kit_atlas import lay
from pd_kit_court import LATERITE, MOSS, SAND
from pd_kit_matter import calmed, paint
from pd_zone_court_arch_view import opening
from pd_zone_court_blocks import fallen_stone
from pd_zone_court_ink import dot, hexed
from pd_zone_court_long_kerb import fallen_panel
from pd_zone_court_stone import blank, mossed, stone

FRAMES = 4
# how big a corner of the first arch's picture the kerb's fallen panel lies in
PANEL = 24
TALL = 38
QUOIN = 5
RUNS = (7, 4, 6, 5, 7, 4)
PAD = hexed('#27381f', '#46592a', '#6f8038', '#b4b45a')
BUD = hexed('#8a4452', '#d07f8a', '#f4c0bc')


def half_at(courses, row):
    return max((half for first, half, _ in courses if row >= first), default=0)


def frame_stones(spec):
    """The lintel, the corbels stepping in to it and the quoins of both sides down into the water."""
    rng = random.Random(spec['seed'])
    courses = spec['courses']
    width = 2 * (courses[-1][1] + max(RUNS))
    tones, middle = blank(width, TALL), width // 2
    reach = courses[0][1] + 6
    boxes = [(middle - reach, 0, middle - 2, 4), (middle - 2, 0, middle + reach, 4)]
    for first, half, runs in courses[:-1]:
        boxes += [(middle - half - runs, first, middle - half, first + QUOIN),
                  (middle + half, first, middle + half + runs, first + QUOIN)]
    first, half, _ = courses[-1]
    for i, runs in enumerate(RUNS):
        top = first + i * QUOIN
        if top < TALL:
            boxes += [(middle - half - runs, top, middle - half, min(TALL, top + QUOIN)),
                      (middle + half, top, middle + half + RUNS[(i + 1) % len(RUNS)], min(TALL, top + QUOIN))]
    for i, box in enumerate(boxes):
        if i not in spec.get('missing', ()):
            base = 3.4 if box[0] < middle else 3.0
            stone(tones, box, base + rng.uniform(-0.35, 0.25), rng)

    return tones


# [box in the opening, its tone, of the wall's laterite rather than sandstone]
RUBBLE = (((-17, 22, -6, 31), 2.6, False), ((-8, 25, 3, 34), 2.5, True), ((-17, 15, -8, 23), 3.0, True),
          ((-18, 30, 8, 38), 1.6, False))


def rubble(width, seed):
    """What fell out of the vault: four blocks lying in the water, one on another, moss on the top one."""
    rng = random.Random(seed)
    out = np.zeros((TALL, width, 4), np.uint8)
    for (left, top, right, foot), base, red in RUBBLE:
        tones = blank(width, TALL)
        middle = width // 2
        fallen_stone(tones, (middle + left, top, middle + right, foot), base, rng)
        block = paint(calmed(tones), LATERITE if red else SAND)
        out = lay(out, lay(block, paint(mossed(tones, seed + top, 0.5, 4), MOSS)))

    return out


def lotus_pad(pixels, x, line):
    """A leaf lying on the water at the rubble's foot, and a bud over it."""
    for i in range(-6, 8):
        dot(pixels, x + i, line, PAD[3 if i < 1 else 2])
        dot(pixels, x + i + 1, line + 1, PAD[1 if i < 5 else 0])
    for step in range(5):
        dot(pixels, x + 3, line - 1 - step, PAD[1])
    for dy, row in enumerate(((3,), (2, 3), (2, 3, 4), (2, 3, 4))):
        for column in row:
            dot(pixels, x + column, line - 9 + dy, BUD[2 if column == 2 else 1 if column == 3 else 0])


def arch(name):
    spec = ARCHES[name]
    tones = calmed(frame_stones(spec))
    stones = lay(paint(tones, SAND), paint(mossed(tones, spec['seed'], spec['moss'], 7), MOSS))
    width = stones.shape[1]
    fallen = rubble(width, spec['seed']) if spec.get('choked') else None
    frames = []
    for frame in range(FRAMES):
        picture = opening((width, TALL), lambda row: half_at(spec['courses'], row), frame, spec)
        if fallen is not None:
            picture = lay(picture, fallen)
            lotus_pad(picture, width // 2 + 7, 25)
        picture = lay(picture, stones)
        if spec.get('panel'):
            picture[-PANEL:, -PANEL:] = lay(picture[-PANEL:, -PANEL:], fallen_panel((PANEL, PANEL)))
        frames.append(Image.fromarray(picture))

    return frames


# courses: the opening's half width from the crown down, [first row, half width, how far its stone runs out]
ARCHES = {
    'court-arch-whole': dict(seed=4, moss=0.5, panel=True, courses=((4, 11, 9), (9, 14, 8), (14, 17, 0))),
    'court-arch-worn': dict(seed=9, moss=0.36, courses=((4, 5, 9), (9, 10, 9), (14, 14, 8), (19, 17, 0)), missing=(5, 8), choked=True),
}


def arches():
    return {f'{name}-{i}': frame for name in ARCHES for i, frame in enumerate(arch(name))}
