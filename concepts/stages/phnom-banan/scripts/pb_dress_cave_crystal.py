"""Crystals in aqua, honey and white: the painted clusters, and faceted prisms drawn in code.

Every prism has a lit left face, a middle face and a shaded right face, parted by one bright edge.
A glint walks over each cluster so the cave never stands quite still.
"""
import numpy as np

from pb_dress_cave_draw import dot
from pb_dress_cave_tools import canvas, cut, moving

# dark edge, shaded face, middle face, lit face, bright edge
AQUA = ((14, 52, 66), (26, 104, 120), (52, 164, 168), (132, 224, 208), (232, 255, 240))
HONEY = ((88, 44, 24), (160, 88, 30), (222, 140, 40), (255, 200, 88), (255, 244, 190))
WHITE = ((44, 70, 84), (112, 148, 158), (168, 204, 204), (220, 242, 232), (255, 255, 246))
RAMPS = {'aqua': AQUA, 'honey': HONEY, 'white': WHITE}
ROCK = ((16, 30, 36), (30, 54, 62), (52, 84, 90), (86, 118, 118))


def face_at(across, step, edges, height):
    """Left, ridge, middle and right faces; a chiselled cap above them; all dimmer toward the foot."""
    ridge, turn, cap = edges
    face = 3 if across < ridge else 2 if across < turn else 1
    if step < cap + (across - ridge):
        return 4 if across <= ridge else 3
    if across == ridge:
        return 4 if step < height * 0.55 else 3

    low = step > height * 0.68 or (step > height * 0.55 and (across + step) % 2 == 0)

    return max(1, face - 1) if low else face


def prism(out, foot, height, half, lean, ramp):
    """`foot` is the middle of its base; the top rows close into a point left of the middle."""
    x, y = foot
    point = half + 1
    for step in range(height):
        rise = height - 1 - step
        share = min(1.0, (step + 0.7) / point)
        centre = x + lean * rise
        left = int(round(centre - half * share - 0.35 * half * (1 - share)))
        right = int(round(centre + half * share - 0.35 * half * (1 - share)))
        edges = (int(round(centre - half * 0.3)), centre + half * 0.4, point)
        for across in range(left, right + 1):
            dot(out, across, y - rise, ramp[face_at(across, step, edges, height)])
        dot(out, left - 1, y - rise, ramp[0])
        dot(out, right + 1, y - rise, ramp[0])
        if step == point + 2 and half > 2:
            dot(out, int(round(centre + 1)), y - rise, ramp[4])

    dot(out, int(round(x + lean * height - 0.35 * half)), y - height, ramp[0])


def foot_rock(out, seed):
    rng = np.random.default_rng(seed)
    x = 2
    while x < out.width - 3:
        half, tall = int(rng.integers(2, 5)), int(rng.integers(2, 5))
        for row in range(tall):
            wide = half if row < tall - 1 else half - 1
            for across in range(x - wide, x + wide + 1):
                tone = 3 if row == tall - 1 and across <= x else 2 if across < x else 1
                dot(out, across, out.height - 1 - row, ROCK[tone])
        dot(out, x - half - 1, out.height - 1, ROCK[0])
        dot(out, x + half + 1, out.height - 1, ROCK[0])
        x += half + 2


def cluster(size, spikes, ramp, seed=1):
    """`spikes`: (middle x, height, half width, lean) from the back one to the front one."""
    out = canvas(*size)
    for x, height, half, lean in spikes:
        prism(out, (x, size[1] - 3), height, half, lean, RAMPS[ramp])
    foot_rock(out, seed)

    return out


SHAPES = {
    'tiny': ((11, 10), ((3, 4, 1, -0.3), (8, 3, 1, 0.3), (5, 7, 1, 0.0))),
    'small': ((17, 18), ((4, 8, 2, -0.3), (12, 9, 2, 0.25), (8, 15, 2, 0.05))),
    'fan': ((36, 30), ((10, 13, 3, -0.6), (27, 16, 3, 0.55), (14, 22, 3, -0.25), (24, 20, 3, 0.35),
                       (18, 27, 4, 0.04), (13, 10, 2, -0.5), (23, 9, 2, 0.4))),
    'tall': ((32, 56), ((11, 22, 3, -0.4), (23, 34, 3, 0.2), (19, 50, 4, 0.04), (11, 38, 4, -0.12),
                        (18, 18, 3, 0.1), (24, 12, 2, 0.4))),
    'giant': ((56, 74), ((15, 28, 3, -0.45), (44, 36, 4, 0.26), (37, 56, 5, 0.14), (18, 52, 5, -0.16),
                         (28, 70, 6, -0.02), (21, 28, 4, -0.08), (35, 22, 4, 0.12), (46, 14, 2, 0.5))),
}


def drawn(shape, ramp, seed=1):
    size, spikes = SHAPES[shape]

    return cluster(size, spikes, ramp, seed)


def glints(piece, beats=6):
    """A small cross of light on a lit face: first low on one crystal, then high on another."""
    values = np.asarray(piece).astype(int)
    lit = (values[..., 3] > 0) & (values[..., :3].sum(axis=2) > 520)
    ys, xs = np.nonzero(lit)
    order = np.argsort(ys * 7 + xs * 13)
    spots = [(int(xs[i]), int(ys[i])) for i in order[[len(order) // 7, len(order) // 2, -len(order) // 5]]]
    frames = [piece.copy() for _ in range(beats)]
    for index, (x, y) in enumerate(spots):
        frame = frames[index * 2]
        for across, down in ((0, 0), (-1, 0), (1, 0), (0, -1), (0, 1)):
            dot(frame, x + across, y + down, (255, 255, 246))

    return frames


def shining(piece, period=14, **look):
    return moving(glints(piece), period, **look)


def painted():
    """The clusters of the ordered painting, at their own size."""
    names = ('aqua-low', 'honey-mid', 'aqua-tall', 'white-mid', 'aqua-hang', 'aqua-spray',
             'honey-hang', 'white-big')

    return {name: cut('crystals.png', index, 256) for index, name in enumerate(names)}


def crystal_pieces():
    out = {}
    for name, piece in painted().items():
        out[f'cv-crystal-{name}'] = shining(piece, sink=0 if name.endswith('-hang') else 1)
    for ramp in RAMPS:
        for shape in SHAPES:
            out[f'cv-{ramp}-{shape}'] = shining(drawn(shape, ramp, len(shape)), sink=1)

    return out
