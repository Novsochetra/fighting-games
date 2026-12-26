"""The hornbill of the Lion Terrace, out of the road's own (`hornbill-sit`), darker for a white sky, with no perch of its
own as it sits on the hoist's boom. The dove on the pavilion's roof is cut in sp_painted_birds.py.
"""
import numpy as np
from PIL import Image

import sp_art as art
from sp_dress_kit import FOLDER

# the hornbill's dark plumage darker still, and its casque brighter, so it reads on a white sky
DARKER, CASQUE = 0.72, (1.12, 1.08, 0.9)
# the row its own branch lies on, and the columns of it either side of its feet
BRANCH, FEET = slice(14, 18), (6, 13)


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
