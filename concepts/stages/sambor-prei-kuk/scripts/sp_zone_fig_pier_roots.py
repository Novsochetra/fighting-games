"""The fig that holds the Fig Ruin's pier by its foot: whole cords, tapering, laid over the courses and lit as
round things from the upper left at every angle of its fall. Their toes are in the ground: while it leans
they hold it, and as it goes each tears at the foot, a stump left on the bank.
"""
import numpy as np

from sp_dress_kit import dice
from sp_topples_shells import pose
from sp_zone_fig_draw import blank, root

BACK, WIDE = 9, 34
# from this angle on the roots have torn
TORN = 17
ROUGH = 0.7
TONES = [(206, 204, 164), (160, 166, 130), (112, 126, 102), (74, 94, 86), (42, 58, 60)]
SHADY = [(160, 166, 130), (124, 138, 110), (90, 108, 94), (62, 82, 78), (36, 50, 56)]
SHADE = np.array((31, 49, 56), float)
# (up the wall: across from its sunlit side, height, radius), then its toes in the ground, `across` going on past
# the wall's two sides; what lies behind comes first
ROOTS = {
    'right': (SHADY, [(25, 62, 0.7), (28, 50, 1.2), (26, 37, 1.7), (29, 25, 2.1), (27, 13, 2.5), (29, 5, 2.8)],
              [(31, 2, 2.8), (35, -1, 2), (37, -5, 1.3), (36, -10, 0.7)]),
    'branch': (SHADY, [(16, 33, 1.2), (20, 24, 1.5), (19, 13, 1.7), (21, 5, 1.9)], [(22, 2, 1.8), (25, -1, 1.3), (27, -4, 0.7)]),
    'middle': (TONES, [(16, 72, 0.7), (18, 60, 1.3), (14, 47, 1.8), (16, 33, 2.4), (12, 18, 2.8), (13, 6, 3.1)],
               [(13, 2, 3), (11, 0, 2), (8, -2, 1.1), (5, -4, 0.6)]),
    'left': (TONES, [(9, 46, 0.7), (5, 36, 1.2), (6, 25, 1.7), (3, 14, 2.2), (3, 6, 2.6)],
             [(2, 2, 2.6), (-3, 1, 1.9), (-9, 0, 1.3), (-15, -1, 0.7)]),
}
# how high up the wall each tears off
TEARS = {'right': 9, 'branch': 14, 'middle': 4, 'left': 7}


def on_wall(points, angle, foot):
    """where the wall's own points are, once it has turned about its foot"""
    ax, ay = pose(angle, foot, BACK, WIDE)
    sin, cos = np.sin(np.radians(angle)), np.cos(np.radians(angle))

    return [(ax + (x - WIDE) * cos + (h + 1) * sin, ay + (x - WIDE) * sin - (h + 1) * cos, r) for x, h, r in points]


def in_ground(points, foot):
    return [(foot[0] - WIDE + x, foot[1] - h, r) for x, h, r in points]


def cord(size, name, angle, foot):
    tones, up, toes = ROOTS[name]
    layer = blank(size[1], size[0])
    if angle < TORN:
        root(layer, on_wall(up, angle, foot) + in_ground(toes, foot), dice(f'pier-{name}'), tones, ROUGH)
        return layer

    whole = [point for point in up if point[1] > TEARS[name] + 3]
    end = (whole[-1][0] + 1, TEARS[name], whole[-1][2] * 0.6)
    root(layer, on_wall([*whole, end], angle, foot), dice(f'pier-{name}'), tones, ROUGH)
    stump = [(toes[0][0] + 1, 2 + TEARS[name] // 3, toes[0][2] * 0.5), *toes]
    root(layer, in_ground(stump, foot), dice(f'pier-stump-{name}'), tones, ROUGH)

    return layer


def shade_beside(canvas, solid):
    """what a cord throws on the brick to its lower right"""
    thrown = np.roll(np.roll(solid, 2, axis=1), 1, axis=0) & ~solid & (canvas[..., 3] > 0)
    canvas[thrown, :3] = canvas[thrown, :3] * 0.5 + SHADE * 0.5


def held(canvas, foot, angle):
    for name in ROOTS:
        layer = cord(canvas.shape[:2], name, angle, foot)
        solid = layer[..., 3] > 0
        if angle == 90:
            # feet stand on it now: nothing of it over its walk line
            solid[:foot[1], foot[0] - BACK:] = False

        shade_beside(canvas, solid)
        canvas[solid] = layer[solid]
