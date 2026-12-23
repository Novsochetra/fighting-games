"""The great lotus of the buried hall in the coffer it was carved for: a square frame of moulded stones let into the
wall, one corner of it gone, and the round slab standing in its socket. The evening finds a part of it: what lies
in a ray is gilt, the rest is the hall's own stone."""
import numpy as np

from bm_kit_matter import noise, ramp
from bm_scene_fall_hall import DULL, GILT
from bm_scene_fall_light import LEAN, box
from bm_scene_roofs_courses import COLD

LOTUS = (70, 322)
# half the frame across, and half of the socket in it: the frame's own mouldings lie between the two
FRAME, SOCKET = 40, 32
# where one stone of the frame ends and the next begins, along its head and foot and down its sides
JOINTS = (-14, 17), (-9, 19)
# how far the frame's shadow falls on the wall, to the right and down
FALLS = (3, 7)
# the leaf in each corner of the socket, from its tip in the corner to where the slab covers it
LEAF = ('53..2.', '354.43', '.4533.', '.3543.', '243353', '.4..3.')
# out of the ray it is stone in the hall's own shade, a breath of its gilding left on what stands out
UNLIT = ramp('#17324c', '#264e6c', '#3a6b8a', '#5488a2', '#74a4b3', '#9bbdb4', '#c6d0a6', '#e6d99c')


def ring(polar, inner, outer, count, start):
    """One ring of petals: how light each is, and where. A petal is widest at a third of its length and
    ends in a point; the light from the upper left lies on its near side."""
    far, turn, x, y = polar
    around = (turn / (2 * np.pi) * count + start) % 1 - 0.5
    along = np.clip((far - inner) / (outer - inner), 0, 1)
    across = np.abs(around) * 2 * np.pi * np.maximum(far, 1) / count
    half = 1.12 * np.pi * (inner + (outer - inner) * 0.4) / count * np.where(along < 0.4, 0.75 + along * 0.62, 1 - np.clip((along - 0.4) / 0.6, 0, 1) ** 2.2)
    there = (far >= inner) & (far < outer) & (across < half)
    facing = -(x * 0.6 + y * 0.8) / np.maximum(far, 1)
    side = np.sign(around) * np.where(x * 0.8 - y * 0.6 > 0, 1, -1)
    tone = 3.9 + facing * 0.9 + along * 1.3 - side * 0.5
    tone = np.where(across > half - 1.05, 1.0, tone)
    tone = np.where((across < 0.6) & (along < 0.7), tone - 0.9, tone)

    return tone, there


def lotus(size=61):
    """A lotus carved in a round slab, open to us: tones, and where it is."""
    y, x = np.mgrid[0:size, 0:size] - size // 2
    far = np.hypot(x, y)
    polar = far, np.arctan2(y, x), x, y
    tone = np.full((size, size), 1.6)
    for inner, outer, count, start in ((14, 25.4, 12, 0), (12, 23, 12, 0.5), (4, 14.4, 8, 0.25)):
        petal, there = ring(polar, inner, outer, count, start)
        tone = np.where(there, petal, tone)

    tone = np.where(far < 5.4, 5.2 - (far > 4.3) * 4.2, tone)
    tone = np.where((far < 3.6) & (x % 2 == 0) & (y % 2 == 0), 2.6, tone)
    lip = (far >= 25.4) & (far < 30)
    tone = np.where(lip, 4.3 - (x * 0.6 + y * 0.8) / 30 * 1.7 - (far > 28.9) * 3.4 - (far < 26.4) * 2.6, tone)

    return tone, far < 30


def frame(x, y):
    """How light its mouldings are and the socket behind the slab: the frame's shadow lies along the socket's
    head and left, and the slab's own in a crescent at its lower right."""
    away, along = np.maximum(np.abs(x), np.abs(y)), np.where(np.abs(x) > np.abs(y), y, x)
    faces_sun = np.where(np.abs(x) > np.abs(y), x < 0, y < 0)
    tone = np.select(
        [away >= FRAME, away >= FRAME - 2, away == FRAME - 3, away >= FRAME - 6, away == FRAME - 7],
        [0.2, np.where(faces_sun, 5.6, 3.4) - (away == FRAME - 2) * 0.8, 1.3, np.where((along + 60) % 6 < 2, 1.8, np.where(faces_sun, 4.4, 3.4)), 1.0],
        np.where(faces_sun, 0.5, 5.0),
    )
    upright = np.abs(x) > np.abs(y)
    for joints, there in zip(JOINTS, (~upright, upright)):
        for joint in joints:
            tone = np.where(there & (along == joint) & (away > SOCKET), 0.4, tone)

    field = 1.7 + noise(x.shape[::-1], (6, 4), 23) * 0.6
    field = np.where((x < 4 - SOCKET) | (y < 5 - SOCKET), 0.4, field)
    for row, line in enumerate(LEAF):
        for column, light in enumerate(line):
            if light != '.':
                field[(np.abs(y) == SOCKET - 3 - row) & (np.abs(x) == SOCKET - 3 - column)] = int(light)

    field = np.where(np.hypot(x - 3, y - 4) < 30, 0.0, field)

    return np.where(away < SOCKET, field, tone)


def broken(x, y):
    """The corner that has come away, stone by stone, and what frost has taken off the edge."""
    teeth = np.array([0, 3, 1, 5, 2, 4])[(y // 4) % 6]

    return (x - y > FRAME * 2 - 15 + teeth) | ((x + y > FRAME * 2 - 4) & (x % 3 > 0))


def shadowed(rgb, there):
    """What the frame keeps the light from: the wall under it and to its right, the ray's own gap in the ray."""
    half = (there.shape[0] - 1) // 2
    shade = np.zeros_like(there)
    for down in range(1, FALLS[1] + 1):
        shade |= np.roll(there, (down, min(FALLS[0], 1 + round(down * LEAN))), (0, 1))

    shade &= ~there
    spot = rgb[box(LOTUS[0] - half, LOTUS[1] - half, LOTUS[0] + half + 1, LOTUS[1] + half + 1)]
    light = spot[shade] @ np.array([0.3, 0.59, 0.11])
    spot[shade] = COLD[np.clip((light - 40) / 75, 0, 2).round().astype(int)]


def set_lotus(rgb, light):
    """The slab in its frame. It is gilt where a ray lies on it and whole stone where none does; the light turns
    along the petals: one that stands out has it a little further than the hollow beside it."""
    half, reach = FRAME + FALLS[1] + 1, 3
    y, x = np.mgrid[-half:half + 1, -half:half + 1]
    slab, round_ = lotus()
    edge = half - slab.shape[0] // 2
    in_socket = np.pad(round_, edge)
    tone = np.where(in_socket, np.pad(slab, edge), frame(x, y))
    there = (np.maximum(np.abs(x), np.abs(y)) <= FRAME) & ~broken(x, y) | in_socket
    shadowed(rgb, there)

    wide = half + reach
    ray = light[box(LOTUS[0] - wide, LOTUS[1] - wide, LOTUS[0] + wide + 1, LOTUS[1] + wide + 1)]
    ways = range(-reach, reach + 1)
    soft = np.mean([np.roll(ray > 0, (down, across), (0, 1)) for down in ways for across in ways], axis=0)
    share = soft[reach:-reach, reach:-reach] + (tone - 4) * 0.05
    steps = np.clip(tone.round(), 0, 7).astype(int)
    full = np.clip(steps + (ray[reach:-reach, reach:-reach] == 3), 0, 7)
    lit = [share[..., None] > start for start in (0.7, 0.5, 0.34)]
    colours = np.select(lit, [GILT[full], GILT[np.clip(steps - 1, 0, 7)], DULL[steps]], UNLIT[np.clip(steps - 1, 0, 7)])
    # the joint it is set in goes all the way round, and no gold lies in the depth of the socket
    colours[in_socket & (np.hypot(x, y) > 29)] = COLD[0]
    deep = ~in_socket & (steps < 1)
    colours[deep] = COLD[0]
    spot = rgb[box(LOTUS[0] - half, LOTUS[1] - half, LOTUS[0] + half + 1, LOTUS[1] + half + 1)]
    spot[there] = colours[there]
