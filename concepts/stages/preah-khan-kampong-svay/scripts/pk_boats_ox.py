"""The ox that hauls the cart, sixteen frames of one trot and eight of standing: the painted body, its legs bent
anew, near fore with far hind. A foot on the ground goes back 6 picture px a frame.
"""
from collections import namedtuple

import numpy as np

from pk_boats_lib import LINE, cut, landed, lightness, lined, mask_of, over, rim, ringed, swept
from pk_boats_light import far_side, rimmed
from pk_boats_limb import Limb, limb_bent

FRAMES = 16
STEP = 6
STANCE = 8
REACH = 24
SOLES = 143
# the ox, its yoke and the pole from the cart; the cart's timber stays on the cart
BODY = [(149, 87), (158, 80), (168, 78), (184, 79), (187, 70), (202, 71), (208, 77), (214, 78), (213, 62), (222, 62), (224, 74), (226, 74), (224, 62),
        (232, 62), (234, 76), (244, 92), (242, 101), (222, 102), (220, 108), (214, 112), (209, 116), (204, 117), (172, 117), (170, 112), (131, 112),
        (131, 103), (143, 104), (147, 94)]
# the skin of one leg each, inside its painted line, so that nothing of the leg behind comes with it
HIND = [(157, 111), (171, 111), (170, 114), (167, 118), (164, 121), (163, 125), (165, 129), (168, 133), (169, 136), (173, 139), (174, 142), (164, 142),
        (163, 137), (161, 132), (157, 127), (154, 123), (153, 120), (156, 117)]
FORE = [(198, 101), (203, 98), (207, 98), (208, 103), (206, 107), (204, 111), (203, 114), (201, 118), (200, 122), (197, 126), (195, 130), (194, 135),
        (197, 138), (199, 141), (190, 141), (190, 136), (190, 130), (193, 126), (194, 120), (194, 105)]
TAIL = [(137, 111), (143, 111), (143, 116), (138, 124), (128, 131), (125, 128), (131, 116)]
SPINES = {
    'hind': ((104, 121, 135, SOLES), (164, 159, 167), 165, 5),
    'fore': ((101, 120, 134, SOLES), (202, 197, 193.5), 202, 5),
}
SWING = {
    'hind': [(-26, 2, 30, -2), (-22, 6, 50, 3), (-12, 9, 55, 9), (0, 10, 42, 11), (12, 9, 24, 9), (21, 6, 8, 5), (26, 3, -5, 1), (28, 0, -6, 0)],
    'fore': [(-26, 2, 26, 1), (-23, 5, 44, 3), (-14, 7, 52, 7), (0, 8, 46, 9), (13, 8, 28, 8), (23, 6, 10, 4), (28, 3, -4, 1), (28, 0, -4, 0)],
}
FALLS = {('fore', 'near'): 0, ('hind', 'far'): 0, ('hind', 'near'): 8, ('fore', 'far'): 8}
FAR = {'hind': 5, 'fore': -4}
# he sinks as a pair of feet takes him, and rises as it pushes off
SINK = (1, 2, 2, 2, 1, 0, 0, 0) * 2
# the pole hinges at the cart, so what sinks grows from there to the shoulder; the head follows a frame late
HINGE, SHOULDER, COLLAR = 136, 186, 212
STANDS = 8
# where he stands: each foot beside its place at rest, all four down
STANDING = {('hind', 'near'): -4, ('hind', 'far'): 6, ('fore', 'near'): 1, ('fore', 'far'): -7}
NODS = (0, 0, 1, 1, 1, 1, 0, 0)
# the first row under the pole, where the thigh comes out from behind it
UNDER_POLE = 111

# each foot (how far on, how high, toe, knee), how far down each column of him is, and the tail's swing
Pose = namedtuple('Pose', 'feet down swing')


def masked(image, polygon, origin):
    return cut(image, mask_of(image.shape, [(x + origin[0], y + origin[1]) for x, y in polygon]))


def ox_parts(cells, origin, shade=far_side):
    """`cells` are the four painted trotters on the canvas, `origin` where each one's corner lies on it, `shade` what makes
    a near leg a far one.
    """
    first, second, third = cells[0], cells[1], cells[2]
    top = origin[1]
    hind = skin_only(masked(third, HIND, origin), top)
    # the pole crosses the thigh in the painting: skin from under it is laid over that
    hind[top + 100:top + 113] = hind[top + 113]
    fore = skin_only(masked(second, FORE, origin), top)
    parts = {
        'body': without_legs(masked(second, BODY, origin), origin),
        'hind': rimmed(hind, (top + 111, top + 134)),
        'fore': rimmed(fore, (top + 112, top + 134)),
        'tail': masked(first, TAIL, origin),
    }
    for kind in ('hind', 'fore'):
        parts['far-' + kind] = shade(parts[kind])

    return parts


def skin_only(leg, top):
    """The painted outline and its shade taken off, as it is drawn again round the bent leg; hoofs are dark all through."""
    rows = np.arange(leg.shape[0])[:, None] - top
    for _ in range(3):
        leg[rim(leg[..., 3] > 0) & (lightness(leg) < 84) & (rows < 135)] = 0

    return swept(leg, 12)


def without_legs(body, origin):
    """The body with no leg on it: his grey belly from the flank, which rises to the pole, to his chest."""
    left, top = origin
    rng = np.random.default_rng(9)
    for x in range(150, 206):
        foot = belly_line(x)
        painted = 173 <= x < 192
        start = foot if painted else UNDER_POLE if x < 173 else 104
        grain = left + int(rng.integers(181, 190))
        body[top + start:top + 118, left + x] = 0
        for y in range(start, foot):
            body[top + y, left + x] = body[top + max(y, 107), grain]
        body[top + foot, left + x] = LINE
    body[top + 115:] = 0
    columns = np.arange(body.shape[1])[None, :] - left

    return lined(body, columns < 158)


def belly_line(x):
    return 114 if x >= 185 else 113 if x >= 175 else 112 if x >= 165 else 111


def footfall(kind, since):
    since %= FRAMES
    if since < STANCE:
        on = REACH - STEP * since
        # the hock stands out behind him, most as he pushes off
        return on, 0, 0, on / 12 - 2 if kind == 'hind' else 1

    return SWING[kind][since - STANCE]


def tail_swung(tail, swing, origin):
    def place(x, y):
        down = np.clip((y - origin[1] - 110) / 20, 0, 1.1)
        return x + swing * down, y

    return landed(tail, place)


def sinks(frame, width, left):
    """How far each column of him is down on this frame."""
    x = np.arange(width) - left
    share = np.clip((x - HINGE) / (SHOULDER - HINGE), 0, 1)
    now = np.round(SINK[frame] * share).astype(int)

    return np.where(x >= COLLAR, SINK[frame - 1], now)


def sunk(image, down):
    out = np.zeros_like(image)
    for x, drop in enumerate(down):
        out[drop:, x] = image[:image.shape[0] - drop, x]

    return out


def trotting(canvas, parts, frame, origin):
    """Lays one frame of the trot on the canvas, over the cart that is on it."""
    feet = {(kind, side): footfall(kind, frame - fall) for (kind, side), fall in FALLS.items()}
    down = sinks(frame, canvas.shape[1], origin[0])

    return posed(canvas, parts, Pose(feet, down, 3 * np.sin(2 * np.pi * frame / FRAMES)), origin)


def standing(canvas, parts, frame, origin):
    """Four feet on the ground: he nods and swings his tail."""
    feet = {foot: (on, 0, 0, 0) for foot, on in STANDING.items()}
    down = np.where(np.arange(canvas.shape[1]) - origin[0] >= COLLAR, NODS[frame], 0)

    return posed(canvas, parts, Pose(feet, down, 5 * np.sin(2 * np.pi * frame / STANDS)), origin)


def posed(canvas, parts, pose, origin):
    left, top = origin
    rows = np.arange(canvas.shape[0])[:, None] - top

    def leg(name, kind, side, aside=0):
        limb = Limb(*SPINES[kind], origin)
        return limb_bent(parts[name], limb, pose.feet[kind, side], int(pose.down[left + limb.middles[0]]), aside)

    for kind in ('hind', 'fore'):
        over(canvas, ringed(leg('far-' + kind, kind, 'far', FAR[kind]), 26))
    over(canvas, tail_swung(parts['tail'], pose.swing, origin))
    over(canvas, sunk(parts['body'], pose.down))
    over(canvas, cut(ringed(leg('hind', 'hind', 'near'), 26), rows >= UNDER_POLE + pose.down[None, :]))
    # on the shoulder the leg is one skin with the body: no line there
    fore = leg('fore', 'fore', 'near')
    over(canvas, fore)
    over(canvas, cut(ringed(fore.copy(), 26), np.broadcast_to(rows >= 109, canvas.shape[:2])))

    return canvas
