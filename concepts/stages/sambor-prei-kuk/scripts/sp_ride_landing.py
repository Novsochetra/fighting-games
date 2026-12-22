"""The last of the fall into the Dig (sp_ride_fall.py): the earth he drops through turns, over its last rows, to the
very stones the zone shows at its top, and the wells its day comes down go on up into it: over the landing heap and
over the pool, each closing course by course to a timber the raiders set across its head, its day lost up there in the
wall's own shade, roots let down over it.
"""
import numpy as np

import sp_hang_roots as roots

import sp_ride_mouths as mouths
import sp_ride_walls as walls
import sp_ride_wells as wells
from sp_layers_east import GRAIN, toned
from sp_layers_east_walls import beam
from sp_zone_dig_layers import hung
from sp_zone_dig_piers import heap_pier

HEIGHT = 130
# the zone's left end on the road, and how many rows the wall takes to turn to its stones
ACROSS, EASE = 7512, 76
# each well: which of the roof's holes, where its brick starts on the screen, its sides [row, left, right], its beam and
# over how many rows that dies
WELLS = [
    (0, -32, [(24, 8, 52), (40, 2, 62), (62, 0, 74), (90, 0, 88), (HEIGHT, 0, 104)], ('dig-day-wide', -3), 74),
    (1, 284, [(34, 303, 331), (52, 299, 335), (90, 297, 339), (HEIGHT, 296, 344)], ('dig-day', 292), 98),
]
# what is left of its light up under the timber: the shade between the wall's own stones
GLOOM = np.array((27, 34, 38), float)
# the timber across each head (its left end, its row, its length) and the roots over it (their left end, how far up on
# the wall they hold on, their length)
HEADS = [((-6, 15, 74), [(-4, 12, 48), (38, 10, 72)]), ((294, 25, 48), [(290, 20, 32), (318, 22, 48)])]


def columns(which):
    """What the zone's middle layer has in that hole, its camera at the left end: the pier and the great root, or the
    roots that hang by the pool."""
    if which == 0:
        return [(wells.pier(heap_pier, HEIGHT), 52), (wells.root(HEIGHT, (0.6, 0.6), 208), 4)]

    return [(wells.risers([(hung(40, 88, 41) * [0.6, 0.6, 0.6, 1], 290)], 22, np.random.default_rng(3)), 0)]


def throat(values, top, rows):
    """The way bends off into the wall: the day in it dies in steps toward its head."""
    share = np.clip(1 - (np.arange(len(values)) - top) / rows, 0, 1) ** 0.75
    grain = np.tile(GRAIN, (len(values) // 4 + 1, walls.WIDTH // 4 + 1))[:len(values), :walls.WIDTH]
    share = np.clip(np.floor(share[:, None] * 9 + grain) / 9, 0, 1)[..., None] * 0.94

    return values * (1 - share) + GLOOM * share


def headed(out, seen, head):
    """The timber laid over a well's mouth, its ends let into the wall, its shade under it, and the roots over all."""
    (left, row, long), hanging = head
    timber = np.asarray(toned(beam(long), 0.74, 0.8)).astype(float)
    foot = row + len(timber)
    first, last = max(0, left), min(walls.WIDTH, left + long)
    for down, light in enumerate((0.5, 0.66, 0.84)):
        lit = seen[foot + down, first:last]
        out[foot + down, first:last][lit] *= light

    wells.laid(out, timber, left, foot)
    seen[row:foot, first:last] = False
    for i, (x, up, height) in enumerate(hanging):
        bunch = roots.hanging(f'landing-{left}-{i}', height, [np.array(tone) * 0.72 for tone in roots.PALE], 26)
        wells.laid(out, np.asarray(bunch).astype(float), x, up + height)


def tapered(wall, bare, middle, rows):
    """A great root goes back into the earth: over `rows` it closes from both sides to a point, the earth of `bare`
    in front of it, with a dark line where it goes in."""
    first, last = rows
    out, under = np.asarray(wall).copy(), np.asarray(bare)
    rng = np.random.default_rng(first)

    ys = np.arange(first, len(out))
    half = 27 * np.clip((last - ys) / (last - first), 0, 1) ** 0.7
    half += np.repeat(rng.integers(-3, 4, len(ys) // 3 + 1), 3)[:len(ys)] * (half > 4)
    for y, reach in zip(ys, half):
        away = np.abs(np.arange(out.shape[1]) - middle - 3 * np.sin(y / 9))
        near = np.abs(np.arange(out.shape[1]) - middle) < 34
        out[y, near & (away >= reach)] = under[y, near & (away >= reach)]
        rim = near & (away >= reach) & (away < reach + 2) & (reach > 0)
        out[y, rim, :3] = out[y, rim, :3] * 0.45

    return out


def landing(wall, pieces):
    """`wall` with its last rows turned to the zone's, and where the day's wells are in it: `pieces` is where something
    stands on its earth."""
    foot = np.asarray(wall)[-HEIGHT:, :, :3].astype(float)
    own = mouths.lit_by(mouths.deep(mouths.dig_earth(HEIGHT, ACROSS, 1024)), [])
    turn = np.clip((np.arange(HEIGHT) - HEIGHT + EASE + 12) / EASE, 0, 1)[:, None, None]
    out = np.where(pieces[-HEIGHT:, :, None], foot, foot * (1 - turn) + own * turn)

    rng = np.random.default_rng(17)
    whole = np.zeros(out.shape[:2], bool)
    canvas = np.dstack([out, np.full(out.shape[:2], 255.0)])
    for (which, at, sides, day, rows), head in zip(WELLS, HEADS):
        behind = mouths.through(which, at, 111, HEIGHT, columns(which))
        way, seen = mouths.opened(canvas[..., :3], behind, sides, rng)
        lit = throat(mouths.lit_by(way, [day]), sides[0][0], rows)
        canvas[seen, :3] = lit[seen]
        headed(canvas, seen, head)
        whole |= seen

    out = canvas[..., :3]

    values = np.asarray(wall).astype(float).copy()
    values[-HEIGHT:, :, :3] = out
    seen = np.zeros(values.shape[:2], bool)
    seen[-HEIGHT:] = whole

    return walls.opaque(values[..., :3]), seen
