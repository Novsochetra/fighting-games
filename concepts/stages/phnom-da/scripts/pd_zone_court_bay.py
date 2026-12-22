"""The causeway's last bay under the tower, broken in: the kerb and the wall under it have dropped into
the flood, and what is left is a third arch: bricks that hang ragged under the court's paving, moss and
four roots coming down between them, the dark of its soffit behind, a stepped jamb at each side and the
water of the far side in its shade. One stone of the left jamb has slipped. Row 0 lies on the screen's row 152, column 0 on the court's offset 342."""
import random

import numpy as np
from PIL import Image

from pd_kit_atlas import lay
from pd_kit_court import LATERITE, MOSS, SAND
from pd_kit_matter import calmed, paint
from pd_zone_court_arch_view import opening
from pd_zone_court_blocks import fallen_stone
from pd_zone_court_long_kerb import TORN
from pd_zone_court_root import strand
from pd_zone_court_stone import blank, mossed, stone

FRAMES = 4
WIDTH, TALL = 48, 54
# how far the bricks hang on every column: long teeth by the jamb, the hole high in its middle
HANGS = (16, 17, 19, 20, 20, 19, 23, 23, 22, 15, 14, 14, 11, 11, 10, 10, 17, 19, 19, 18, 11, 8, 8, 7, 7, 12, 14, 14, 13, 8, 6, 6,
         6, 11, 17, 18, 17, 10, 9, 9, 13, 13, 16, 20, 21, 21, 22, 22)
# the column the kerb over it is torn off at
KERB = 5
# the mouth of the hole: its half width, and the water seen through it, in the shade of all that hangs over it
HALF, MOUTH = 19, dict(seed=15, soffit=13, dim=0.8)
# the jamb's stones, [box, tone], in the shade, as the niche's lamp beside them lights them; the second has
# slipped out to the right
JAMB = (((1, 19, 9, 26), 1.7), ((3, 26, 13, 33), 2.1), ((0, 33, 8, 40), 1.6), ((1, 40, 10, 47), 1.6), ((0, 47, 9, 54), 1.2))
# and across from it, stepping out under what hangs over them, no light on them but the water's
FAR_JAMB = (((30, 13, 41, 19), 1.2), ((41, 13, 48, 19), 1.0), ((33, 19, 48, 26), 1.5), ((36, 26, 48, 33), 1.3), ((35, 33, 48, 40), 1.6),
            ((37, 40, 48, 47), 1.3), ((36, 47, 48, 54), 1.1))
# what lies in the water under it: [box, tone, brick or sandstone]
DROPPED = (((13, 42, 25, 54), 2.6, False), ((23, 46, 33, 54), 2.4, True))
# each root: how thick it starts, and the points it runs through (column, row)
ROOTS = ((3, ((12, 0), (13, 9), (11, 18), (13, 27), (12, 38))),
         (4, ((27, 0), (25, 8), (27, 17), (25, 27), (27, 38), (26, 53))),
         (3, ((26, 20), (30, 28), (29, 37), (32, 46), (32, 53))),
         (2, ((38, 4), (39, 14), (37, 24), (38, 31))))


def bricks(seed=11):
    """Courses of the wall's own brick, whole over the hole and broken off along it, each foot in shade."""
    rng = random.Random(seed)
    tones = blank(WIDTH, TALL)
    own = {}
    for x, hangs in enumerate(HANGS):
        for y in range(hangs):
            course = (y + 1) // 4
            brick = (course, (x + course * 4 + 1) // 9)
            tone = own.setdefault(brick, 2.7 + rng.uniform(-0.6, 0.6))
            joint = (y + 1) % 4 == 0 or (x + course * 4 + 1) % 9 == 0
            tones[y, x] = 0.9 if joint else tone + (0.8 if (y + 1) % 4 == 1 else 0) - (1.1 if y < 2 else 0)
        # its broken end: the last of the light on it, then the dark under
        tones[hangs - 2, x] = min(tones[hangs - 2, x], 1.8)
        tones[hangs - 1, x] = 0.3
    for row, left in enumerate(TORN):
        tones[row, :KERB + left] = np.nan
    for x in range(KERB + max(TORN), WIDTH):
        # the side of a tooth that faces the sun
        if HANGS[x] > HANGS[x - 1] + 1:
            tones[HANGS[x - 1]:HANGS[x] - 1, x] = 3.9

    return calmed(tones)


def moss(tones, seed=4):
    """On what juts out, longest where a tooth hangs."""
    green = mossed(tones, seed, 0.3, 9)
    green[:, 36:44] = np.nan

    return green


def jamb(rng):
    tones = blank(WIDTH, TALL)
    for box, base in JAMB + FAR_JAMB:
        stone(tones, box, base, rng)

    return tones


def dropped(rng):
    out = np.zeros((TALL, WIDTH, 4), np.uint8)
    for box, base, red in DROPPED:
        tones = blank(WIDTH, TALL)
        fallen_stone(tones, box, base, rng)
        block = paint(calmed(tones), LATERITE if red else SAND)
        out = lay(out, lay(block, paint(mossed(tones, box[0], 0.4, 4), MOSS)))

    return out


def hanging(pixels):
    for wide, points in ROOTS:
        strand(pixels, wide, points)


def bay(frame):
    rng = random.Random(6)
    picture = lay(opening((WIDTH, TALL), lambda row: HALF, frame, MOUTH), dropped(rng))
    picture = lay(picture, paint(calmed(jamb(rng)), SAND))
    tones = bricks()
    picture = lay(picture, lay(paint(tones, LATERITE), paint(moss(tones), MOSS)))
    hanging(picture)

    return Image.fromarray(picture)


def bays():
    return {f'court-bay-{frame}': bay(frame) for frame in range(FRAMES)}
