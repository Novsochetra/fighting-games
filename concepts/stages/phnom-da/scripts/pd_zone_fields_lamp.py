"""The gate keeper's corner under the sluice: a square hole left in the wall for his clay oil lamp, its
spout to the gate, and his spare rope in a hank on a peg beside it."""
import numpy as np

from pd_kit_matter import noise, paint
from pd_zone_fields_kit import STONE

# the hole: its left and right columns, its first row and its sill's
HOLE = (70, 88, 6, 21)
# where the lamp's flame stands, on its spout
SPOUT = (76, 14)
GLAZE = ((150, 88, 54), (84, 44, 32), (56, 28, 24), (30, 17, 18))
HEMP = ((158, 128, 88), (126, 98, 66), (100, 76, 52), (48, 34, 28))
IRON = ((112, 104, 96), (52, 46, 44))
DEEP, BACK, FLOOR = (30, 21, 20), (50, 32, 26), (76, 46, 32)


def framed(pixels):
    """Its stones: one long lintel, two on end down each side, a worn sill that stands out a little."""
    left, right, top, sill = HOLE
    wide = right - left
    rough = noise((32, 32), (4, 3), 221)
    for box, tone in (((left - 2, top - 4, wide + 4, 4), 3.4), ((left - 1, top, 3, 8), 3.0), ((left - 1, top + 8, 3, sill - top - 8), 2.5),
                      ((right - 2, top, 3, 6), 2.7), ((right - 2, top + 6, 3, sill - top - 6), 3.1), ((left - 2, sill, wide + 4, 3), 3.8)):
        x, y, across, tall = box
        tones = tone + rough[:tall, :across] * 0.7
        tones[0] += 0.9
        tones[-1] -= 1.5
        tones[:, -1] -= 0.8
        pixels[y:y + tall, x:x + across] = paint(tones, STONE)

    return pixels


def hollowed(pixels):
    """Its inside: soot at its top, the lamp's light lying on its back wall and its floor."""
    left, right, top, sill = HOLE
    box = pixels[top:sill, left + 2:right - 2]
    rows, columns = np.mgrid[0:box.shape[0], 0:box.shape[1]]
    far = np.hypot(columns - (SPOUT[0] - left - 2), (rows - (SPOUT[1] - top - 3)) * 1.1)
    box[..., :3] = np.where(far[..., None] < 6, FLOOR, np.where(far[..., None] < 10, BACK, DEEP))
    box[0, :, :3] = DEEP
    box[..., 3] = 255
    soot = pixels[top - 6:top - 2, left + 4:right - 6, :3]
    pixels[top - 6:top - 2, left + 4:right - 6, :3] = (soot * 0.66).astype(np.uint8)

    return pixels


def lamp(pixels):
    """A clay bowl on a foot, drawn out to a spout on its left, black with oil at its lip."""
    sill, x = HOLE[3], SPOUT[0]
    for row, (start, end, tone) in enumerate(((-1, 8, 0), (0, 8, 1), (1, 7, 2), (3, 6, 3), (3, 6, 2), (2, 7, 1))):
        pixels[sill - 6 + row, x + start:x + end, :3] = GLAZE[tone]
        pixels[sill - 6 + row, x + end - 1, :3] = GLAZE[min(3, tone + 1)]
    pixels[sill - 6, x + 2:x + 7, :3] = GLAZE[3]

    return pixels


def hank(pixels, x=58, y=8):
    """The winch's spare rope, folded over an iron peg and bound round its middle: its strands hang
    straight, spread a little at the foot, lit on the side of the lamp."""
    halves = (2, 3, 3, 3, 3, 2, 2, 3, 3, 3, 4, 4, 4, 4, 3, 2)
    for row, half in enumerate(halves):
        for column in range(-half, half + 1):
            tone = 2 if (column + (row > 6)) % 3 == 0 else 1 if column < 1 else 0
            pixels[y + row, x + column, :3] = HEMP[tone]
        pixels[y + row, x - half - 1, :3] = HEMP[3]
        pixels[y + row, x + half + 1, :3] = HEMP[3]
    for row, tone in ((5, 0), (6, 1), (7, 3)):
        pixels[y + row, x - 2:x + 3, :3] = HEMP[tone]
    for column in (-3, 0, 2):
        pixels[y + len(halves), x + column, :3] = HEMP[2]
    pixels[y - 2:y, x - 1:x + 2, :3] = [[IRON[0]] * 3, [IRON[1]] * 3]

    return pixels


def keepers_corner(pixels):
    return lamp(hollowed(framed(hank(pixels))))
