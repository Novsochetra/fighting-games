"""What grows on the causeway and hangs or stands in the wind (`fx/moat-sway-<stretch>-0..5`): grass over the
lip, creepers down from it, tufts on it. Every plant swings about its own root, on a beat of its own."""
import numpy as np
from PIL import Image

from bm_inks_zones import LEAF
from bm_scene_causeway_block import Sheet, outlined
from bm_scene_causeway_green import creeper, spill, tuft
from bm_scene_causeway_growth import ROW, COLUMN
from bm_scene_causeway_road import TALL, WIDE, road

FRAMES = 6
TOP, FOOT = 132, 206
# each stretch of the road: from and to, one picture a frame
STRETCHES = dict(stair=(48, 160), lookout=(224, 350), pier=(410, 472), steps=(552, 714), camp=(766, 944))
# (from, to, rise, how long)
SPILLS = (
    (92, 101, 24, 9), (283, 291, 24, 11), (436, 446, 40, 14), (571, 578, 40, 8), (664, 673, 32, 9), (801, 809, 16, 9),
    (883, 891, 40, 12),
)
# (x, rise, how long)
CREEPERS = (
    (66, 18, 17), (103, 18, 10), (141, 18, 14), (274, 18, 12), (334, 25, 24), (340, 26, 14), (424, 25, 21), (560, 33, 9),
    (653, 33, 15), (704, 9, 15), (776, 9, 14), (838, 34, 15), (870, 24, 12), (904, 33, 12), (909, 33, 8),
)
# (x, rise, how tall)
TUFTS = (
    (57, 24, 5), (148, 24, 6), (230, 8, 5), (303, 24, 6), (338, 32, 7), (421, 32, 6), (455, 40, 5), (676, 24, 7), (706, 16, 5),
    (774, 16, 5), (819, 42, 6), (893, 40, 6), (913, 40, 5),
)


def wind(x, frame, reach):
    """How far each part of the plant at `x` has gone: nothing at its root, `reach` at its tip."""
    turn = np.sin(2 * np.pi * (frame / FRAMES + (x * 0.0173) % 1))

    return lambda share: int(round(turn * reach * share ** 1.4))


def plants(frame):
    sheet = Sheet(WIDE, TALL, 23)
    for left, right, rise, long in SPILLS:
        sheet.random = np.random.default_rng(left)
        spill(sheet, COLUMN(left), COLUMN(right), ROW(rise), long, wind(left, frame, 1.5))

    for x, rise, long in CREEPERS:
        creeper(sheet, COLUMN(x), ROW(rise), long, x, wind(x, frame, 1 + long / 12))

    for x, rise, tall in TUFTS:
        sheet.random = np.random.default_rng(x)
        tuft(sheet, COLUMN(x), ROW(rise), 6, tall, 5, push=wind(x, frame, 1.4))

    return sheet


def whole_leaves(sheet):
    """Every blade two pixels wide where it touches the next only by a corner, so its line goes on unbroken."""
    solid = sheet.solid
    for side in (1, -1):
        below = np.roll(solid, (-1, side), (0, 1))
        broken = solid & below & ~np.roll(solid, side, 1) & ~np.roll(solid, -1, 0)
        rows, columns = np.nonzero(broken)
        fresh = (rows + 1 < len(solid)) & ~solid[np.minimum(rows + 1, len(solid) - 1), columns]
        sheet.tone[rows[fresh] + 1, columns[fresh]] = sheet.tone[rows[fresh], columns[fresh]] - 0.6
        sheet.ink[rows[fresh] + 1, columns[fresh]] = sheet.ink[rows[fresh], columns[fresh]]

    return sheet.solid


def sway(stretch, frame):
    """One stretch of it: outlined against the air, but not where stone lies behind it, in the leaves' own
    dark green, and with no single pixels of it round their points: black ones, one on and one off, read as a chequer."""
    sheet = plants(frame)
    leaf = whole_leaves(sheet)
    pixels = np.asarray(outlined(sheet.painted())).copy()
    stone = np.asarray(road())[..., 3] > 0
    line = (pixels[..., 3] > 0) & ~leaf
    held = sum(np.roll(line, by, (0, 1)).astype(int) for by in ((0, 1), (0, -1), (1, 0), (-1, 0)))
    pixels[(stone & ~leaf) | (line & (held == 0))] = 0
    pixels[line & (pixels[..., 3] > 0), :3] = LEAF['moat'][1]
    left, right = STRETCHES[stretch]

    return Image.fromarray(pixels[TOP:FOOT, COLUMN(left):COLUMN(right)])
