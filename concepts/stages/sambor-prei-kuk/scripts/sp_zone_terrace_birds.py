"""The two birds of the Lion Terrace: the hornbill, out of the road's own (`hornbill-sit`), darker for a white sky, with
no perch of its own as it sits on the hoist's boom, and a spotted dove on the pavilion's roof, drawn here: it rests, looks
about and pecks at the coping.
"""
import numpy as np
from PIL import Image

import sp_art as art
from sp_dress_kit import FOLDER

# the hornbill's dark plumage darker still, and its casque brighter, so it reads on a white sky
DARKER, CASQUE = 0.72, (1.12, 1.08, 0.9)
# the row its own branch lies on, and the columns of it either side of its feet
BRANCH, FEET = slice(14, 18), (6, 13)
# dark enough that all but the sun's rim on its breast stands out against a white cloud
DOVE = {
    'r': (248, 228, 188), 'g': (146, 142, 140), 'n': (98, 98, 106), 'c': (204, 164, 126), 'b': (164, 124, 96),
    'w': (122, 98, 86), 'v': (94, 80, 78), 'd': (68, 68, 78), 's': (46, 54, 68), 'e': (30, 34, 42), 'k': (62, 58, 62),
    'f': (188, 98, 68), 'p': (226, 214, 188),
}
# plump, its breast to the sun, the speckled patch on its neck, its wing folded over a short tail
BODY = """
...rccnsp.....
..rcccbpsww...
.rccccbwwwww..
.rccccbbwwwwv.
..cccbbbwvvvdd
...cbbbbbdd.ss
....bbbbb.....
.....f.f......
"""
# at rest, its head cocked at the flags, looking back over its shoulder: each head's rows, then where it is laid
HEADS = [
    ("..rgg.\n.rgggn\nkgeggn\n.rggn.", (1, 0)),
    ("..rgg.\n.gggnn\nkgegnn\nk.ggn.", (1, 1)),
    (".rgg..\nrgggn.\nrggegk\n.ggnn.", (3, 0)),
]
# and bowed over a crumb on the coping
PECKING = """
.......wwv....
....nspwwwwv..
...ggspwwwwwvd
..gggnbwwwvvdd
.rgegcbbwwvdss
.kggrccbbbbd..
.k..rcccbbb...
.....ccbbb....
......f.f.....
"""


def sitting(name):
    return np.asarray(Image.open(art.GAME / FOLDER / f'dress/{name}.png').convert('RGBA')).copy()


# how it sits, frame by frame: at rest, its head up, looking back over its shoulder, its bill down in its breast, and
# its tail cocked. Its head is the rows down to the neck, and so far across
NECK, HEAD_END, TURN = 8, 11, 15
TAIL = slice(17, 26)
LIFTED = 2
DEEPEST = np.array([12, 20, 27])


def posed(picture, frame):
    head, body = picture.copy(), picture.copy()
    head[NECK:] = 0
    head[:, HEAD_END:] = 0
    body[:NECK, :HEAD_END] = 0
    if frame == 4:
        body[TAIL, 9:-1] = body[TAIL, 10:].copy()
        body[TAIL, -1] = 0

    down, across = {1: (-1, 0), 3: (2, 2)}.get(frame, (0, 0))
    if frame == 2:
        head = np.concatenate([head[:, TURN - 1::-1], head[:, TURN:]], axis=1)

    out = np.pad(body, ((LIFTED, 0), (0, 0), (0, 0)))
    for y, x in zip(*np.nonzero(head[..., 3])):
        out[y + LIFTED + down, min(out.shape[1] - 1, x + across)] = head[y, x]

    if frame == 1:
        # its neck stretched with it
        out[NECK + LIFTED - 1, 5:9] = head[NECK - 1, 5:9]

    return out


def hornbill(frame):
    picture = sitting('hornbill-sit-0')
    rgb = picture[..., :3].astype(float)
    brown = (rgb[..., 0] > rgb[..., 2] + 14) & (rgb.max(axis=2) < 130)
    for x in range(picture.shape[1]):
        if not FEET[0] <= x < FEET[1]:
            picture[BRANCH, x][brown[BRANCH, x]] = 0

    yellow = (rgb[..., 0] > 150) & (rgb[..., 1] > 110) & (rgb[..., 2] < 110)
    rgb[~yellow] *= DARKER
    rgb[yellow] = np.clip(rgb[yellow] * CASQUE, 0, 255)
    dark = rgb.max(axis=2) < 27
    rgb[dark] = np.maximum(rgb[dark], DEEPEST)
    picture[..., :3] = np.rint(rgb).astype(np.uint8)
    picture[picture[..., 3] == 0] = 0

    return posed(picture, frame)


def stamped(picture, rows, left, top):
    for y, row in enumerate(rows):
        for x, mark in enumerate(row):
            if mark != '.':
                picture[top + y, left + x] = (*DOVE[mark], 255)


def dove(frame):
    picture = np.zeros((11, 15, 4), np.uint8)
    if frame == len(HEADS):
        stamped(picture, PECKING.strip('\n').split('\n'), 0, 2)

        return picture

    stamped(picture, BODY.strip('\n').split('\n'), 0, 3)
    head, (left, top) = HEADS[frame]
    stamped(picture, head.split('\n'), left, top)

    return picture
