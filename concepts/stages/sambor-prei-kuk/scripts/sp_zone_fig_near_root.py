"""The great root nearest the eye at the start of the Fig Ruin, for the dark things in front of the fight
(`sp_layers_east_fig_front.py`): grey-brown bark in long furrows, a knuckle where it once forked, a thin warm
rim where the sun finds its upper left, and dark leaf litter under its arches, so that nothing shows through it. Both its
ends come down to the ground inside the picture: it is seen whole on the walk in from the ravine.

    python3 sp_zone_fig_near_root.py --look
"""
import numpy as np
from PIL import Image

from sp_dress_kit import dice
from sp_zone_fig_draw import along, blank, dot, grown, looked
from sp_zone_fig_ledge import bent, rimmed

# lighter than they will be seen: the layer's haze takes them down to the shade before the fight
BARK = [(204, 174, 134), (156, 126, 98), (114, 92, 76), (72, 64, 58), (32, 40, 42)]
FAR = [(120, 100, 82), (88, 76, 66), (62, 58, 54), (42, 46, 46), (26, 34, 38)]
RIM = (255, 228, 158)
MOSS = [(150, 148, 78), (104, 112, 62)]
LITTER = [(26, 34, 34), (40, 42, 34), (74, 58, 38)]
LIGHT = (-0.5, -0.866)
SIZE = (112, 44)
# the great one: x, y and how thick, from its left foot over its knuckle down to its thin right end
GREAT = [(3, 43, 1.6), (9, 36, 3.6), (14, 26, 5.2), (23, 17, 5.8), (34, 15, 7.4), (45, 15, 6), (60, 18, 5), (76, 26, 3.8), (91, 35, 2.6), (104, 43, 1.4)]
# the swellings along its back: x, y, half as wide, half as high
KNUCKLES = [(37, 11, 8, 5), (66, 18, 5, 3.4)]
BEHIND = [
    [(30, 44, 3.2), (32, 34, 3.4), (40, 23, 4), (54, 15, 3.4), (67, 11, 2.6), (78, 14, 2.1), (86, 23, 1.7), (91, 34, 1.4), (98, 44, 1)],
]
ARMS = [
    [(17, 27, 3.4), (22, 33, 3), (21, 40, 2.8), (25, 46, 2.6)],
    [(44, 18, 4), (49, 26, 3.2), (47, 35, 2.8), (52, 46, 2.4)],
    [(68, 21, 3), (70, 29, 2.4), (66, 37, 2.1), (68, 46, 1.8)],
]
FURROWS = (-0.7, -0.4, -0.08, 0.24, 0.54, 0.8)


def littered(values, rng):
    """earth and old leaves up under the roots, higher where they arch higher"""
    line = bent(GREAT)
    for x in range(8, SIZE[0] - 12):
        top = int(np.interp(x, [point[0] for point in line], [point[1] for point in line])) + 3
        for y in range(top, SIZE[1]):
            dot(values, x, y, LITTER[2 if rng.random() < 0.06 else int(rng.random() < 0.3)])


def cells(points, rng, size):
    """every pixel of a root: how far along it is, how far across (-1 to 1, the sun's side first) and its light"""
    axis = grown(along(points), rng)
    for y in range(size[1]):
        for x in range(size[0]):
            apart = np.hypot(x - axis[:, 0], y - axis[:, 1])
            at = int(np.argmin(apart / axis[:, 2]))
            radius = axis[at, 2]
            if apart[at] > radius:
                continue

            after, before = axis[min(at + 3, len(axis) - 1)], axis[max(at - 3, 0)]
            dx, dy = after[0] - before[0], after[1] - before[1]
            long = np.hypot(dx, dy) or 1
            off = ((x - axis[at, 0]) * -dy + (y - axis[at, 1]) * dx) / long / radius
            turned = ((x - axis[at, 0]) * LIGHT[0] + (y - axis[at, 1]) * LIGHT[1]) / radius
            yield x, y, at, off, turned, radius


def grooved(at, off, radius, waves):
    """how near a pixel is to a furrow: each runs with the root, wanders, and is lost now and then"""
    for i, across in enumerate(FURROWS):
        phase, slow, skip = waves[i]
        line = across + 0.12 * np.sin(at / slow + phase)
        if radius > 2.4 and np.sin(at / (slow * 1.7) + phase * 2.3) > skip:
            near = (off - line) * radius
            if 0 <= near < 1:
                return 1

            if -1 <= near < 0:
                return -1

    return 0


def barked(points, rng, tones, size=SIZE):
    values = blank(*size)
    waves = [(rng.uniform(0, 6.3), rng.uniform(9, 17), rng.uniform(-1.05, -0.6)) for _ in FURROWS]
    for x, y, at, off, turned, radius in cells(points, rng, size):
        step = int(np.digitize(-turned, [-0.6, 0.02, 0.5, 0.84]))
        step += grooved(at, off, radius, waves) if step < 4 else 0
        dot(values, x, y, tones[int(np.clip(step, 0, 4))])

    return values


def knuckled(values):
    """bark that has closed over an old fork: a swelling with its own light, folded in a ring round its foot"""
    for cx, cy, wide, high in KNUCKLES:
        for y in range(int(cy - high), int(cy + high) + 2):
            for x in range(int(cx - wide), int(cx + wide) + 1):
                across, down = (x - cx) / wide, (y - cy) / high
                far = np.hypot(across, down)
                turned = -(across * LIGHT[0] + down * LIGHT[1])
                if far < 0.98:
                    fold = 1 if 0.44 < far < 0.62 and turned > -0.3 else 0
                    dot(values, x, y, BARK[min(4, int(np.digitize(turned, [-0.42, 0.12, 0.58, 0.86])) + fold)])


def lit(values, rng):
    """one warm pixel along what faces the sun, broken where the bark is, and moss where the wet lies on its back"""
    solid = values[..., 3] > 0
    for x in range(1, SIZE[0] - 1):
        y = int(np.argmax(solid[:, x])) if solid[:, x].any() else 0
        if y and x < 84 and (x * 5 // 3) % 9 < 6:
            values[y, x, :3] = RIM

        if 49 < x < 60 or 20 < x < 27:
            for down in range(1, int(rng.integers(2, 5))):
                values[y + down, x, :3] = MOSS[int(rng.random() < 0.5)]


def near_root():
    rng, out = dice('fig-near-root'), blank(*SIZE)
    littered(out, rng)
    for tones, points in (*((FAR, far) for far in BEHIND), *((BARK, arm) for arm in ARMS), (BARK, GREAT)):
        values = rimmed(barked(bent(points), rng, tones))
        out[values[..., 3] > 0] = values[values[..., 3] > 0]

    knuckled(out)
    lit(out, rng)

    return Image.fromarray(out, 'RGBA')


if __name__ == '__main__':
    looked({'near-root': near_root()}, 10)
