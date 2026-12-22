"""What the Fig Ruin's hand-drawn pieces are drawn with: a length of root as a round body under the ruin's
one light, from the upper left, its bark in broken streaks; plain broken bricks and blocks; and a look at
what came out.
"""
import os
import sys

import numpy as np
from PIL import Image

LIGHT = np.array((-0.55, -0.835))
# full light, body, half shade, shade, and the teal the far side ends in
BARK = [(206, 200, 170), (164, 160, 132), (126, 128, 100), (86, 100, 90), (50, 62, 62)]
CLAY = [(178, 126, 86), (146, 98, 68), (120, 82, 60), (92, 68, 58), (60, 58, 60)]
LATERITE = [(150, 112, 86), (124, 88, 68), (100, 72, 60), (78, 62, 58), (52, 54, 58)]
EARTH = [(118, 98, 72), (90, 74, 58), (68, 60, 52), (48, 50, 50), (34, 40, 44)]
MORTAR = (40, 49, 53)
MOSS = [(158, 158, 88), (118, 124, 70), (84, 96, 64)]


def blank(width, height):
    return np.zeros((height, width, 4), np.uint8)


def dot(values, x, y, colour):
    if 0 <= y < values.shape[0] and 0 <= x < values.shape[1]:
        values[int(y), int(x)] = (*colour, 255)


def along(points, step=0.5):
    """the root's axis as many small steps: x, y and radius on each, and how far along it is"""
    rows = []
    for (x0, y0, r0), (x1, y1, r1) in zip(points, points[1:]):
        count = max(2, int(np.hypot(x1 - x0, y1 - y0) / step))
        shares = np.arange(count) / count
        rows.append(np.stack([x0 + (x1 - x0) * shares, y0 + (y1 - y0) * shares, r0 + (r1 - r0) * shares], axis=1))

    return np.concatenate([*rows, np.array([points[-1]], float)])


def grown(axis, rng):
    """no root is a drawn curve: it wanders off its line and swells and pinches as it goes, but for its tip"""
    steps = np.arange(len(axis))
    waves = [sum(np.sin(steps / rng.uniform(5, 14) + rng.uniform(0, 6.3)) for _ in range(2)) / 2 for _ in range(3)]
    room = np.minimum(1, axis[:, 2] / 2.5)
    axis[:, 0] += 0.9 * waves[0] * room
    axis[:, 1] += 0.6 * waves[1] * room
    axis[:, 2] *= 1 + 0.16 * waves[2] * room

    return axis


def root(values, points, rng, tones=BARK, rough=1.15):
    """`rough` is how deep the furrows of its bark are"""
    axis = grown(along(points), rng)
    wide = axis[:, 2].max() + 1

    # only the part of the picture it lies in, as a shaft's wall is large
    (left, top), (right, foot) = (np.maximum(0, (axis[:, :2].min(axis=0) - wide)).astype(int), (axis[:, :2].max(axis=0) + wide + 1).astype(int))
    values = values[top:foot, left:right]
    axis[:, :2] -= (left, top)

    ys, xs = np.mgrid[0:values.shape[0], 0:values.shape[1]]
    offsets = np.stack([xs[..., None] - axis[:, 0], ys[..., None] - axis[:, 1]])
    apart = np.hypot(*offsets)
    nearest = np.argmin(apart / axis[:, 2], axis=2)

    pick = np.take_along_axis
    near = pick(apart, nearest[..., None], axis=2)[..., 0]
    radius = axis[nearest, 2]
    inside = near <= radius
    turned = sum(pick(offsets[i], nearest[..., None], axis=2)[..., 0] * LIGHT[i] for i in range(2)) / np.maximum(radius, 0.6)

    # the bark's own furrows run with it, each for a while
    furrow = rng.random((len(axis) // 11 + 2, 9))
    across = np.clip(((turned + 1) * 4.5).astype(int), 0, 8)
    grain = (furrow[(nearest + across * 5) // 11 % len(furrow), across] - 0.5) * np.where(radius > 1.8, rough, 0.3)
    marks = np.digitize(-(turned + grain), [-0.62, -0.08, 0.34, 0.76])
    values[inside] = [(*tones[mark], 255) for mark in marks[inside]]


def brick(values, box, rng, tones=CLAY, chipped=0.3):
    """one bare brick or block, its top lit, its foot and right side in shade, a corner gone from some"""
    x0, y0, wide, high = box
    body = 1 if rng.random() < 0.6 else 2
    for y in range(high):
        for x in range(wide):
            mark = 0 if y == 0 else 3 if y == high - 1 or x == wide - 1 else body + (rng.random() < 0.12)
            dot(values, x0 + x, y0 + y, tones[mark])

        dot(values, x0 + wide, y0 + y, MORTAR)

    for x in range(wide + 1):
        dot(values, x0 + x, y0 + high, MORTAR)

    if rng.random() < chipped:
        side = 0 if rng.random() < 0.5 else wide - 1
        dot(values, x0 + side, y0, MORTAR)
        dot(values, x0 + side, y0 + 1, tones[3])


def tuft(values, x, foot, rng, tones=MOSS):
    for blade in range(int(rng.integers(3, 6))):
        tall, lean = int(rng.integers(2, 6)), int(rng.integers(-1, 2))
        for up in range(tall):
            dot(values, x + blade - 2 + (lean if up > tall // 2 else 0), foot - up, tones[0 if up == tall - 1 else 1 + (blade % 2)])


def looked(made, scale=6, ground=(120, 116, 90, 255)):
    """writes the pictures side by side to the file named in LOOK"""
    if not os.environ.get('LOOK'):
        return

    images = [image if isinstance(image, Image.Image) else Image.fromarray(image, 'RGBA') for image in made.values()]
    sheet = Image.new('RGBA', (sum(image.width + 6 for image in images), max(image.height for image in images) + 4), ground)
    x = 2
    for image in images:
        sheet.alpha_composite(image, (x, sheet.height - 2 - image.height))
        x += image.width + 6

    sheet.resize((sheet.width * scale, sheet.height * scale), Image.Resampling.NEAREST).save(os.environ['LOOK'])


def only_looking():
    return '--look' in sys.argv
