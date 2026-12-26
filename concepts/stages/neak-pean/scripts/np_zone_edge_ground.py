"""The firm old land under the door, the spirit house and the cart (`dress/ed-land`): the broken courses of the
dyke's own wall, from the foot of the road's turf down to the screen's last row, that tumble apart where the
land ends and the lake begins."""
import numpy as np
from PIL import Image

import np_zone_edge_age as age
import np_zone_edge_stone as stones
import np_zone_edge_turf as turf
from np_zone_edge_wall import LEFT

# the first row of the screen it shows, the row the road's turf is thick from, and the first offset it lies at
TOP, FOOT, LEVEL, OFFSET = 190, 216, 184, -300
# the wall's stretches it is made of, which join each other: (name, first column, last, first row)
RUN = [('broken', 292, 512, 40), ('slumped', 0, 62, 40)]
# single stones where it ends: (offset of its left edge, row of its top, its spot in the wall's painting)
END = [(-42, 205, (33, 188)), (-12, 209, (50, 80)), (-30, 197, (38, 458)), (-8, 202, (22, 425))]
# no lake has stood here: the earth is dry, and only the picture's foot is left dark and quiet, by steps
STEPS = ((203, 0.88), (207, 0.84), (211, 0.8))
# the grass hangs over the uppermost rows and keeps the sun off them
SHADED = ((190, 0.6), (194, 0.74), (197, 0.86), (199, 1))
# no low sun meets a stone down here: what the painter lit is held down to this much over the stone's own light
LIT, KEPT = 88, 0.4


def courses():
    parts = [stones.stretch(name)[top:top + FOOT - TOP, start:end] for name, start, end, top in RUN]

    return np.concatenate(parts, axis=1)


def ended(canvas):
    for offset, row, spot in END:
        stone = np.asarray(stones.stone(*spot))[:FOOT - row]
        part = canvas[row - TOP:row - TOP + stone.shape[0], offset - OFFSET:offset - OFFSET + stone.shape[1]]
        solid = stone[..., 3] > 0
        part[solid] = stone[solid]


def overhang(width):
    """The foot of the road's own turf once more, before the stones: ragged red earth and roots."""
    out = np.zeros((FOOT, width, 4), np.uint8)
    turf.run(out, -LEFT, width - LEFT, LEVEL, turf.DRY, shift=60)
    out[:LEVEL + 7] = 0

    return out[TOP:]


def aged(canvas):
    """As old as the dyke's own stones are, and in the shade of the grass and of the picture's foot."""
    rows = np.arange(FOOT - TOP)[:, None] * np.ones(canvas.shape[1], int)
    out = age.aged(canvas, stones.joined, rows + age.SUNLIT, rows)
    light = np.maximum(out[..., :3] @ age.LIGHT, 1)[..., None]
    out[..., :3] = (out[..., :3] * np.where(light > LIT, (LIT + (light - LIT) * KEPT) / light, 1)).astype(np.uint8)
    for row, dark in STEPS:
        out[row - TOP:, :, :3] = (out[row - TOP:, :, :3] * dark).astype(np.uint8)

    for (row, dark), (end, _) in zip(SHADED, SHADED[1:]):
        out[row - TOP:end - TOP, :, :3] = (out[row - TOP:end - TOP, :, :3] * dark).astype(np.uint8)

    return out


def land(width=330):
    canvas = np.zeros((FOOT - TOP, width, 4), np.uint8)
    painted = courses()
    canvas[:, :painted.shape[1]] = painted
    ended(canvas)

    picture = Image.fromarray(aged(canvas))
    picture.alpha_composite(Image.fromarray(overhang(320)))

    return picture
