"""Roots that lie flat on a wall: each runs along a joint, drops down the next and runs on, thinner every
time it parts. Two of them: a young fig's, over the ridge's kerb, and one that has pushed two stones apart."""
import numpy as np
from PIL import Image

from bm_art import BACKDROPS, home_of
from bm_kit_matter import noise
from bm_scene_roofs_courses import COLD
from bm_scene_roofs_roots import COLD_ROOT, DAY_ROOT

LINE = (20, 38, 58)
# [how thick at its head, at its tip, its way], the thinnest first: they part from those that come after
OVER = (
    (1.4, 1, [(7, 58), (13, 63), (14, 78)]), (1.5, 1, [(43, 66), (38, 71), (37, 84)]), (1.5, 1, [(28, 82), (35, 88), (34, 100)]), (1.4, 1, [(57, 50), (51, 55), (52, 67)]),
    (2, 1, [(29, 60), (21, 65), (22, 80), (16, 86), (17, 104)]), (2.6, 1, [(33, 45), (43, 51), (42, 67), (48, 73), (46, 95)]),
    (3.4, 1.1, [(28, 33), (17, 34), (8, 35), (5, 44), (8, 58), (3, 66), (4, 90)]), (2.2, 1, [(20, 35), (18, 46), (21, 53), (15, 60), (13, 64)]),
    (4.4, 1.2, [(29, 32), (42, 34), (54, 34), (59, 40), (57, 51), (63, 60), (62, 84)]),
    (6.5, 1.5, [(29, 26), (30, 34), (34, 43), (30, 58), (31, 70), (27, 82), (26, 108)]),
)
SQUEEZED = (
    (1.6, 1, [(17, 27), (23, 34), (22, 48), (26, 55), (25, 69)]), (2, 1, [(15, 40), (9, 45), (10, 57), (6, 63), (7, 71)]),
    (2.6, 1, [(16, 11), (7, 14), (6, 30), (3, 35), (4, 53)]), (3, 1, [(17, 8), (26, 11), (27, 26), (31, 31), (30, 50)]),
    (5, 1.4, [(17, 4), (14, 14), (18, 27), (15, 41), (18, 57), (15, 73)]),
)


def along(points, seed):
    """Places half a pixel apart from a root's head to its tip, its corners rounded, never quite straight."""
    points = np.array(points, float)
    steps = np.hypot(*np.diff(points, axis=0).T)
    at = np.concatenate([[0], np.cumsum(steps)])
    where = np.arange(0, at[-1], 0.5)
    x, y = np.interp(where, at, points[:, 0]), np.interp(where, at, points[:, 1])
    soft = np.ones(11) / 11
    x, y = (np.convolve(np.pad(line, 5, 'edge'), soft, 'valid') for line in (x, y))
    aside = noise((max(len(where), 24), 24), (14, 24), seed)[0, :len(where)]

    return x + aside * 0.9, y


def laid(pixels, way, tones, seed):
    """One root: lit where it looks up and to the left, a knot here and there."""
    head, tip, points = way
    x, y = along(points, seed)
    row, column = np.mgrid[0:pixels.shape[0], 0:pixels.shape[1]]
    away = np.hypot(column[..., None] - x, row[..., None] - y)
    nearest = away.argmin(-1)
    share = nearest / max(1, len(x) - 1)
    # a trunk's foot widens out of its stem: no knob at the head of the root
    half = np.minimum((head + (tip - head) * share ** 0.7) / 2, 1.3 + nearest * 0.11) + 0.12
    there = away.min(-1) <= half
    lean = ((column - x[nearest]) * 0.85 + (row - y[nearest]) * 0.5) / np.maximum(half, 0.6)
    light = 0.62 - lean * 0.42 + 0.1 * np.sin(nearest * 0.31 + seed) - 0.16 * (nearest % 23 == seed % 23)
    step = np.clip((light * (len(tones) - 1)).round(), 0, len(tones) - 1).astype(int)
    pixels[there] = np.dstack([tones[step], np.full(step.shape, 255)])[there]


def net(ways, size, sunny, seed):
    """All of them, gold down to where the sun still reaches the wall, with the line of shade each lays."""
    wide, tall = size
    warm, cold = np.zeros((tall, wide, 4), np.uint8), np.zeros((tall, wide, 4), np.uint8)
    for number, way in enumerate(ways):
        laid(warm, way, DAY_ROOT, number + seed)
        laid(cold, way, COLD_ROOT, number + seed)

    edge = sunny + noise((wide, 1), (5, 1), 3)[0] * 5
    pixels = np.where((np.arange(tall)[:, None] < edge[None])[..., None], warm, cold)
    solid = pixels[..., 3] > 0
    beside = (np.pad(solid, ((1, 0), (1, 0)))[:-1, :-1] | np.pad(solid, ((0, 0), (1, 0)))[:, :-1]) & ~solid
    pixels[beside] = (*LINE, 255)

    return pixels


def over_ledge():
    """A young fig on the ridge, and its roots over the kerb and down the wall. Its foot is on row 32."""
    out = Image.fromarray(np.zeros((110, 68, 4), np.uint8))
    tree = Image.open(home_of(BACKDROPS / 'dress/roof-sapling-1.png')).convert('RGBA')
    out.alpha_composite(tree.crop((0, 0, tree.width, tree.height - 2)), (15, 0))
    out.alpha_composite(Image.fromarray(net(OVER, out.size, 56, 140)))

    return out


def squeezed():
    """One that found a joint and pushed the stones apart: it comes out from under the upper one."""
    out = net(SQUEEZED, (36, 76), -20, 171)
    y, x = np.mgrid[0:76, 0:36]
    slope = y - (x - 17) * 0.12
    gap = (np.abs(slope - 6) < 2.2 - np.abs(x - 18) / 8) & (out[..., 3] == 0)
    out[gap] = (*COLD[0].astype(int), 255)
    lip = (np.abs(slope - 3) < 1.6) & (np.abs(x - 18) < 13)
    out[lip] = (*COLD[3].astype(int), 255)
    out[lip & (np.abs(slope - 2) < 0.8)] = (*COLD[5].astype(int), 255)

    return Image.fromarray(out)
