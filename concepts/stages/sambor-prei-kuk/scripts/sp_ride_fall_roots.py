"""The figs' three great roots down the fall's wall (sp_ride_fall.py). The trunk widens into its foot over some
rows, and no toe ends where the painting it is cut from ends: each goes on, thinner and thinner, into a joint of
its own.
"""
import numpy as np
from PIL import Image

import sp_ride_walls as walls
from sp_dress_kit import dice
from sp_zone_fig_draw import blank, root

EASE = 15
# as pale as the painted trunks, before the shaft's shade is on them
TONES = [(200, 204, 178), (150, 160, 132), (104, 118, 92), (56, 84, 82), (26, 46, 56)]
# by which painted foot it is, each toe from inside that foot on: (across, down, radius)
TOES = {
    0: [[(9, 26, 2.4), (6, 35, 2.1), (2, 46, 1.4), (3, 56, 0.6)], [(10, 30, 2.4), (12, 40, 2), (10, 55, 1.4), (13, 69, 0.6)],
        [(12, 31, 1.8), (18, 40, 1.4), (20, 47, 0.6)], [(34, 27, 2.4), (32, 38, 1.9), (30, 50, 1.2), (32, 58, 0.6)],
        [(38, 27, 2.8), (39, 40, 2.3), (43, 58, 1.6), (40, 78, 0.6)], [(43, 28, 2), (46, 39, 1.6), (51, 48, 0.6)]],
    1: [[(6, 30, 2.4), (3, 41, 2), (0, 52, 1.3), (2, 61, 0.6)], [(8, 32, 1.8), (9, 44, 1.4), (7, 50, 0.6)],
        [(22, 30, 2.4), (17, 41, 1.9), (14, 53, 1.2), (15, 66, 0.6)], [(25, 30, 2.8), (26, 44, 2.3), (23, 62, 1.6), (26, 84, 0.6)],
        [(26, 31, 1.8), (32, 42, 1.5), (33, 51, 0.6)], [(37, 28, 2.2), (38, 42, 1.8), (43, 55, 1.2), (42, 70, 0.6)]],
    3: [[(8, 28, 2.4), (4, 39, 2), (1, 49, 1.3), (2, 62, 0.6)], [(9, 29, 2.6), (11, 42, 2.1), (9, 57, 1.4), (12, 74, 0.6)],
        [(10, 30, 1.8), (16, 41, 1.3), (17, 48, 0.6)], [(30, 28, 2.6), (30, 41, 2.1), (27, 52, 1.4), (28, 60, 0.6)],
        [(32, 28, 2.6), (37, 40, 2.1), (39, 56, 1.4), (37, 70, 0.6)]],
}
# this much of a painted foot is left out, as its toes are drawn
CUT = 9


def laid(canvas, piece, left, top):
    height, width = piece.shape[:2]
    first, last = max(0, left), min(canvas.shape[1], left + width)
    part = piece[:, first - left:last - left]
    solid = part[..., 3] > 0
    canvas[top:top + height, first:last][solid] = part[solid]


def neck(foot, narrow):
    """the foot's own bark on up over the trunk, from the foot's width to the trunk's in uneven steps"""
    rows = foot[:EASE][::-1].copy()
    held = np.nonzero(foot[0, :, 3])[0]
    middle, half = (held[0] + held[-1]) / 2, (held[-1] - held[0]) / 2
    across = np.arange(foot.shape[1]) - middle
    for up in range(EASE):
        share = (up / (EASE - 1)) ** 0.8
        left, right = (half + (narrow - 2 - half) * share + (up * step % 3 == 0) for step in (2, 5))
        gone = (across < -left) | (across > right)
        rows[up, gone] = 0
        edge = ~gone & ((across < -left + 1) | (across > right - 1)) & (rows[up, :, 3] > 0)
        rows[up, edge, :3] *= 0.7

    return rows[::-1]


def toed(canvas, index, left, top):
    layer = blank(canvas.shape[1], canvas.shape[0])
    for i, toe in enumerate(TOES[index]):
        root(layer, [(left + x, top + y, r) for x, y, r in toe], dice(f'fall-toe-{index}-{i}'), TONES)

    solid = layer[..., 3] > 0
    # the wall is in its shade to the lower right
    under = np.roll(np.roll(solid, 1, axis=1), 1, axis=0) & ~solid & (canvas[..., 3] == 0)
    canvas[under] = (16, 30, 38, 255)
    canvas[solid] = layer[solid]


def rooted(image, places, light=0.7):
    """`places` are (which painted foot, the trunk's left side, the row it comes out at, how long it is)"""
    rng = np.random.default_rng(1)
    feet = walls.pieces_of('sp-tile-fig-roots')
    canvas = np.zeros((image.height, walls.WIDTH, 4))
    for index, x, top, long in places:
        foot, shoot = np.asarray(feet[index]).astype(float), walls.stem(long, rng)
        aside = walls.wander(long, rng, 5)
        wide = shoot.shape[1]
        starts = [(x + aside[i] + (0 if i % 2 else wide - 2), top + i, -1 if i % 2 else 1) for i in range(18, long, 37)]
        walls.rootlets(canvas, starts, rng)
        for i, row in enumerate(shoot):
            laid(canvas, row[None], x + aside[i], top + i)

        held = np.nonzero(foot[0, :, 3])[0]
        left = x + aside[-1] + wide // 2 - round((held[0] + held[-1]) / 2)
        laid(canvas, neck(foot, wide / 2), left, top + long - EASE)
        laid(canvas, foot[:-CUT], left, top + long)
        toed(canvas, index, left, top + long)

    solid = canvas[..., 3] > 0
    canvas[solid, :3] = walls.in_shade(canvas[..., :3], light, 0.7)[solid]
    image.alpha_composite(Image.fromarray(np.clip(canvas, 0, 255).astype(np.uint8), 'RGBA'))

    return image
