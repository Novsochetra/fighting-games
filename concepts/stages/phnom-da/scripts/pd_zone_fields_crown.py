"""The sugar palm's crown, drawn at the game's own pixel: stiff round fans on stout stalks, each a cluster
of pleats with a dark edge round it, the far ones dark and the near ones light, over four dead fans
that hang folded, a bunch of black fruit and the tapper's bamboo."""
import numpy as np

from pd_kit_matter import ramp
from pd_zone_fields_crown_skirt import DEAD, DEAD_FANS, coloured, dead_fan, edged, fruit, tapper, unit
from pd_zone_fields_tools import bezier, blank, bodied, picture

LEAF = ramp('#17251f', '#2b4430', '#456233', '#64803a', '#8ba04a', '#b9bd6c')
STALK = [(150, 152, 88), (112, 118, 62), (70, 80, 46)]
SIZE, HEART = (76, 74), (38, 34)

# each fan, the farthest first: which way its stalk goes (degrees, 0 right, 90 up), how long that is, how
# long its pleats, how wide it is seen (1: full on), how light, how many pleats
FANS = (
    (84, 15, 12, 0.6, -1.6, 9), (-2, 14, 13, 0.56, -1.8, 9), (208, 13, 12, 0.56, -1.5, 9),
    (156, 21, 13, 0.76, -0.3, 10), (121, 19, 15, 0.86, 0.2, 12), (66, 21, 13, 0.8, -0.5, 11), (30, 19, 15, 0.8, -0.6, 11),
    (186, 21, 11, 0.7, -0.2, 9), (-16, 21, 12, 0.7, -0.9, 10), (221, 17, 13, 0.7, 0.1, 10), (-49, 15, 12, 0.66, -0.7, 9),
    (47, 6, 12, 0.86, -0.1, 11), (108, 5, 14, 0.92, 0.55, 12), (201, 6, 12, 0.84, 0.45, 11), (-28, 5, 11, 0.8, -0.2, 10),
)
OPEN = np.radians(112)


def pleats(size, base, way, spec, seed):
    """Tones of one fan: pleats from its stalk's end, each light on the side turned to the sky and dark
    in its fold, cut in between at the rim to a point."""
    long, seen, light, count = spec
    width, height = size
    y, x = np.mgrid[0:height, 0:width] + 0.5
    along = (x - base[0]) * way[0] + (y - base[1]) * way[1]
    across = (-(x - base[0]) * way[1] + (y - base[1]) * way[0]) / seen
    far, angle = np.hypot(along, across), np.arctan2(across, along)
    place = (angle + OPEN) / (2 * OPEN) * count
    pleat = np.clip(np.floor(place), 0, count - 1).astype(int)
    inside = place - pleat

    random = np.random.default_rng(seed)
    reach = long * (random.uniform(0.86, 1.06, count) - 0.12 * np.abs(np.linspace(-1, 1, count)) ** 2)
    rim = reach[pleat] * (1 - 0.42 * np.abs(2 * inside - 1.05))
    leaf = (np.abs(angle) < OPEN) & (far < rim)
    middle = (pleat + 0.5) / count * 2 * OPEN - OPEN
    turned = np.cos(middle) * way[1] + np.sin(middle) * seen * way[0]
    fold = np.where(inside < 0.55, 0.55, -0.75) * np.clip(far / 5, 0.2, 1)
    tones = 2.55 + light - turned * 0.55 + fold + (far > rim - 2.2) * 0.7 - (far < 3.2) * 0.5

    return np.where(leaf, tones, np.nan)


def heart(out):
    """Where the stalks come together: their old feet, dark, no sky through them."""
    y, x = np.mgrid[0:out.shape[0], 0:out.shape[1]]
    mine = np.hypot((x - HEART[0]) / 6.5, (y - HEART[1] - 3) / 8.5) < 1
    tones = np.where(mine, 0.9 + ((x + y // 2) % 4 < 1) * 1.0 - (x - HEART[0]) * 0.06, np.nan)

    return coloured(out, tones, DEAD)


def crown(sway=0):
    """The whole crown, 76 across; its heart is column 38, row 34, and the trunk takes it from there. With
    `sway` the wind lays each fan over to the right, the high ones more."""
    out = blank(*SIZE)
    for i, spec in enumerate(DEAD_FANS):
        dead_fan(out, spec, 60 + i)
    heart(out)
    fruit(out, ((46, 50), (50, 53), (45, 55)))
    tapper(out, 25, 53)
    for i, (degrees, stalk, long, seen, light, count) in enumerate(FANS):
        bent = degrees - sway * (2.5 + (i % 3)) * (1 if np.sin(np.radians(degrees)) > -0.2 else 0.4)
        way = unit(bent)
        base = np.array(HEART) + way * stalk
        if stalk > 8:
            stem = bodied(SIZE, bezier(HEART, np.array(HEART) + way * stalk * 0.5 + (0, 0.6), base, 60), (2.4, 1.6), STALK)
            np.copyto(out, stem, where=stem[..., 3:] > 0)
        out = coloured(out, edged(pleats(SIZE, base, way, (long, seen, light, count), 80 + i)), LEAF)

    return picture(out)
