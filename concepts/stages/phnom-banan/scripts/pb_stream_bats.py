"""The bats of the stream: six poses of one wing beat cut from the painting `life-bats`, five big ones
from `stream-front`, turned from its green to slate and umber, and the same bats made smaller by whole
colours for the planes behind.

    from pb_stream_bats import beat, great_beat
    for picture, nose in beat('mid'): ...     # nose: where the bat's snout is in the picture
"""
import numpy as np
from PIL import Image

from pb_art import painting
from pb_fit import shrunk, toward

# left, top, right, bottom of each pose in the painting, in the order of one beat: up, half down,
# level, down, folding up again, nearly up
POSES = [
    (14, 7, 38, 34),
    (172, 100, 199, 123),
    (99, 17, 136, 35),
    (169, 19, 193, 39),
    (158, 73, 185, 97),
    (138, 102, 163, 126),
]
# the snout's own spot in each of those boxes
NOSES = [(1, 19), (2, 13), (6, 6), (1, 4), (1, 14), (1, 15)]
# the body rises as the wings press down
LIFTS = [1, 0, -1, -2, -1, 0]

INK = (20, 27, 33)
SLATE = [(38, 48, 56), (56, 68, 75), (82, 95, 98)]
UMBER = [(45, 34, 29), (68, 49, 38), (96, 68, 47)]
AMBER = [(150, 98, 56), (208, 146, 84)]
SCALES = {'mid': 1.0, 'back': 0.6}


def kind_of(colour):
    red, green, blue = (int(value) for value in colour)
    light = 0.3 * red + 0.59 * green + 0.11 * blue
    if light < 26:
        return INK

    if red > green + 42:
        return AMBER[1] if light > 125 else AMBER[0]

    if green > red + 12:
        return UMBER[1] if light > 44 else UMBER[0]

    if light > 100:
        return SLATE[2]

    return SLATE[1] if light > 74 else SLATE[0]


def turned(picture):
    values = np.asarray(picture.convert('RGBA')).copy()
    kinds, inverse = np.unique(values.reshape(-1, 4), axis=0, return_inverse=True)
    fresh = np.array([(*kind_of(kind[:3]), 255) if kind[3] else (0, 0, 0, 0) for kind in kinds], np.uint8)

    return Image.fromarray(fresh[inverse.reshape(values.shape[:2])])


def alone(picture):
    # a neighbour's wing tip that reaches into the box goes: only the piece that holds the middle stays
    from pb_art import labelled

    solid = np.asarray(picture)[..., 3] > 0
    labels, count = labelled(solid)
    biggest = max(range(1, count + 1), key=lambda label: (labels == label).sum())
    values = np.asarray(picture).copy()
    values[labels != biggest] = 0

    return Image.fromarray(values)


def beat(plane):
    """Six pictures of one wing beat, each with the spot of its snout."""
    scale = SCALES[plane]
    sheet = painting('life-bats')
    found = []
    for box, (nose_x, nose_y), lift in zip(POSES, NOSES, LIFTS):
        bat = turned(alone(sheet.crop(box)))
        if scale < 1:
            bat = shrunk(bat, width=round(bat.width * scale))

        found.append((bat, (round(nose_x * scale), round((nose_y - lift) * scale))))

    return found


# seven pixels across: too small to be made from a bigger one, so set by hand
SPECKS = [
    ['..k..k.', '..ku.ku', '.kkuku.', 'skkkk..', '..ss...'],
    ['.....kk', '..k.ku.', '.kkku..', 'skkkk..', '..s....'],
    ['kk...kk', '.kkkku.', 'sskkk..', '..ss...'],
    ['.kk....', 'skkkk..', '..kuu..', '..ku...', '...k...'],
    ['...k...', '.kku...', 'skkkkk.', '..s.uu.'],
    ['..k.k..', '..kuku.', 'skkkk..', '.ss....'],
]
SPECK_NOSES = [(0, 3), (0, 3), (0, 2), (0, 1), (0, 2), (0, 2)]
SPECK_INKS = {'k': (34, 45, 53), 'u': (72, 56, 46), 's': (70, 84, 90)}


def drawn(rows, inks=SPECK_INKS):
    out = Image.new('RGBA', (max(map(len, rows)), len(rows)))
    for y, row in enumerate(rows):
        for x, letter in enumerate(row):
            if letter in inks:
                out.putpixel((x, y), (*inks[letter], 255))

    return out


def speck_beat():
    return [(drawn(rows), nose) for rows, nose in zip(SPECKS, SPECK_NOSES)]


# the big ones, near and dark against the picture: wings up, coming down, and level
GREAT = [(3, 6, 58, 61), (154, 2, 210, 46), (184, 58, 243, 101), (47, 57, 111, 97), (96, 32, 162, 63)]
GREAT_NOSES = [(5, 45), (157, 32), (191, 86), (51, 81), (103, 48)]
NEAR_UMBER = [(35, 28, 26), (52, 39, 32), (74, 53, 40), (98, 70, 49)]
NEAR_SLATE = [(18, 25, 31), (27, 36, 43), (39, 51, 58), (62, 74, 78)]
NEAR_AMBER = [(134, 88, 52), (190, 130, 70)]


def near_kind(colour):
    red, green, blue = (int(value) for value in colour)
    light = 0.3 * red + 0.59 * green + 0.11 * blue
    if red > blue + 60 and light > 88:
        return NEAR_AMBER[1] if light > 138 else NEAR_AMBER[0]
    if red > blue + 12:
        return NEAR_UMBER[int(np.searchsorted((30, 48, 72), light))]

    return NEAR_SLATE[int(np.searchsorted((22, 38, 64), light))]


def great_beat():
    """Five pictures from wings up to wings level; the way back up is the same ones again."""
    sheet = painting('stream-front')
    found = []
    for box, (nose_x, nose_y) in zip(GREAT, GREAT_NOSES):
        values = np.asarray(alone(sheet.crop(box))).copy()
        solid = values[..., 3] > 0
        values[solid, :3] = [near_kind(colour) for colour in values[solid][:, :3]]
        found.append((Image.fromarray(values), (nose_x - box[0], nose_y - box[1])))

    return found


# a bat of the farther ranks is hardly more than its dark shape with the light along its wing
PLAIN = {
    INK: (20, 30, 36), SLATE[0]: (30, 41, 48), SLATE[1]: (42, 55, 62), SLATE[2]: (58, 72, 76),
    UMBER[0]: (36, 34, 34), UMBER[1]: (50, 43, 39), UMBER[2]: (66, 53, 44), AMBER[0]: (104, 78, 54), AMBER[1]: (148, 108, 68),
}


def plain(bats):
    found = []
    for picture, nose in bats:
        values = np.asarray(picture).copy()
        solid = values[..., 3] > 0
        values[solid, :3] = [PLAIN[tuple(int(value) for value in colour)] for colour in values[solid][:, :3]]
        found.append((Image.fromarray(values), nose))

    return found


def hazed(bats, colour, share):
    return [(toward(bat, colour, share), nose) for bat, nose in bats]


if __name__ == '__main__':
    from pb_art import sheet

    rows = [bat for bats in (beat('mid'), beat('back'), speck_beat()) for bat, _ in bats]
    sheet(rows, '/private/tmp/claude-501/s/421406288540/scratchpad/work/stream/bats.png', scale=7, across=6, back=(120, 140, 150))
