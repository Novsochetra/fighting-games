"""Where the Laterite Cut's thin falls come from, so none of them starts on bare rock: a rill of rain water along
the ledge to its lip, and the spout stone in the notch of the yard's wall. Rows are the screen's."""
import numpy as np

from pd_hill_kit import picture_of, rgba

FRAMES = 4
# the storm's sky in shallow water, dark to light
SKYLIT = [(72, 86, 92), (104, 122, 130), (142, 160, 166), (206, 214, 208)]
RILL = (20, 4)
STONE = [(52, 24, 22), (96, 46, 32), (150, 82, 54), (206, 134, 84), (236, 178, 116)]
FOAM = (232, 232, 216)


def rill(frame):
    """`cut-rill`: water gathered on the ledge, widest behind its lip on the right, its glints on their way
    there, and the bright bend where it goes over."""
    wide, tall = RILL
    out = np.zeros((tall, wide, 4))
    for x in range(wide):
        deep = 1 + (x > 5) + (x > 12)
        for row in range(4 - deep, 4):
            tone = 1 if row > 4 - deep else 2
            out[row, x] = (*SKYLIT[tone - (row == 3 and deep > 2)], 235)
        if (x - frame * 2) % 8 < 2 and x > 1:
            out[4 - deep, x] = (*SKYLIT[3], 255)
    out[1, wide - 2:] = (*FOAM, 255)
    out[2, wide - 1] = (*SKYLIT[3], 255)

    return picture_of(out)


def spouted(picture, x, top):
    """A notch the water has worn through the wall's top and the dressed stone set in it to throw the fall clear:
    water standing in the notch, foam where it bends over, the stone's lit nose and the wet under it."""
    pixels = rgba(picture)
    for down in range(5):
        half = 6 - down // 3
        pixels[top + down, x - half:x + half] = (*SKYLIT[(2, 1, 1, 0, 0)[down]], 255)
        pixels[top + down, x - half - 1, :3] = STONE[3 if down < 3 else 2]
        pixels[top + down, x + half, :3] = STONE[0]
    pixels[top - 1:top, x - 6:x + 6, 3] = 0
    pixels[top, x - 4:x + 1, :3] = SKYLIT[3]
    pixels[top + 3, x - 4:x + 4, :3] = FOAM
    pixels[top + 2, x - 2:x + 3, :3] = FOAM
    for down, tone in enumerate((4, 3, 1, 0)):
        pixels[top + 5 + down, x - 7 + down // 2:x + 7 - down // 2, :3] = STONE[tone]
    pixels[top + 5, x + 4:x + 7, :3] = STONE[2]
    for down in range(38):
        half = 4 + down // 9
        area = pixels[top + 9 + down, x - half:x + half, :3]
        area += (np.array((40, 28, 28)) - area) * 0.42 * (1 - down / 38)

    return picture_of(pixels)


# the dark of a drain, the day on its inner side, its wet stone lip; and the stain on either side of what it pours
DRAIN = [(20, 13, 20), (44, 29, 36), (96, 66, 66), (186, 150, 130)]


def drained(picture, x, foot):
    """A square drain cut through the wall, five rows tall over `foot`, where a fall `x` in its middle starts, and
    the wall wet down both sides of that."""
    pixels = rgba(picture)
    pixels[foot - 5:foot, x - 5:x + 5, :3] = DRAIN[0]
    pixels[foot - 3:foot, x - 3:x + 3, :3] = DRAIN[1]
    pixels[foot - 5:foot, x + 4, :3] = DRAIN[2]
    pixels[foot - 6, x - 5:x + 5, :3] *= 0.7
    pixels[foot, x - 6:x + 6, :3] = DRAIN[3]
    for down in range(24):
        half = 6 - (down > 8) - (down > 17)
        pixels[foot + 1 + down, x - half:x + half, :3] *= 0.72

    return picture_of(pixels)


def dribble(frame):
    """`cut-dribble`: what the trough spills, down the face of the shelf under it, never whole."""
    out = np.zeros((20, 3, 4))
    for row in range(20):
        beat = (row - frame * 2) % 8
        if beat < 5:
            out[row, 1 + (row > 8) - (row > 15)] = (*SKYLIT[3 if beat == 4 else 2], 240 - row * 6)

    return picture_of(out)


CHUTE = (20, 21)
CANE = [(40, 30, 22), (82, 64, 40), (124, 102, 62), (166, 142, 92), (196, 176, 124)]


def chute(frame):
    """`cut-chute`: a split bamboo wedged into the rock, the drain's water leaving its lip in a thin arc and
    breaking on the spur's top; its last row is the top's."""
    wide, tall = CHUTE
    out = np.zeros((tall, wide, 4))
    for x in range(10):
        row = 3 + x // 4
        for down, tone in enumerate((4, 3, 2, 0)):
            out[row + down, x] = (*CANE[max(tone - (x == 5) * 2, 0)], 255)
    out[4:9, 0] = (*STONE[0], 255)
    for step in range(24):
        share = step / 23
        x, row = round(9 + 6 * share), round(4 + 14 * share ** 1.7)
        if (step + 23 - frame * 3) % 12 < 10:
            out[row, x] = (*(FOAM if (step - frame * 3) % 6 < 3 else SKYLIT[3]), 255)
            out[row, x - 1] = (*SKYLIT[2], 210)
    for x, up in ((11, 0), (12, 1), (13, 1), (14, 2), (15, 2), (16, 1), (17, 1), (18, 0)):
        for row in range(tall - 1 - max(up - (x + frame) % 2, 0), tall):
            out[row, x] = (*FOAM, 255 if row == tall - 1 else 220)

    return picture_of(out)


def springs():
    return {f'{name}-{frame}': draw(frame) for name, draw in (('cut-rill', rill), ('cut-chute', chute), ('cut-dribble', dribble))
            for frame in range(FRAMES)}
