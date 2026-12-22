"""The roots that hold the shaft's red earth, and the ferns that grow in the wet light there."""
import numpy as np

from pd_dress_hill_lift import finished, lift
from pd_kit_matter import ramp
from pd_rides_limb import limb
from pd_rides_shaft import HOIST

ROOT = ramp('#1f1712', '#3d2e22', '#5e4a36', '#80694c', '#a28a66', '#c2ab82', '#dfcba0')
FAR = ramp('#1d1410', '#33241b', '#4c382a', '#66503b', '#80684d', '#987f60', '#ae9572')
# where each great root leaves the footing: across from the deck, half width, which way it leans (in
# turns from straight down), how long it runs
BACK = [(-50, 6.0, -0.02, 165, 3), (-14, 3.4, 0.03, 120, 14), (26, 6.6, 0.01, 180, 8), (62, 4.0, 0.03, 150, 21)]
NEAR = [(-176, 7.5, 0.045, 190, 31), (-128, 5.0, 0.03, 150, 44), (-228, 5.4, -0.02, 150, 47),
        (132, 7.4, -0.03, 190, 52), (186, 5.6, -0.045, 175, 66), (238, 6.0, 0.02, 160, 71), (290, 5.0, -0.02, 130, 85)]
TOP = 778


def grown(random, spot, half, turn, long, depth=0):
    """One root and all that leave it: it wanders, thins, and parts more often the thinner it is."""
    x, y = spot
    points, out = [(x, y, half)], []
    gone, lean = 0, turn
    while gone < long:
        step = random.uniform(9, 16)
        lean = np.clip(lean + random.normal(0, 0.028) - lean * 0.12, -0.2, 0.2)
        x += np.sin(lean * 2 * np.pi) * step
        y += np.cos(lean * 2 * np.pi) * step
        gone += step
        here = half * max(0, 1 - gone / long) ** 0.8 + 0.5
        points.append((x, y, here))
        if depth < 3 and here > 1.3 and random.random() < 0.4 - depth * 0.08:
            side = random.choice((-1, 1))
            away = lean + side * random.uniform(0.06, 0.13)
            out += grown(random, (x, y), here * random.uniform(0.45, 0.75), away, (long - gone) * random.uniform(0.6, 1.0) + 14, depth + 1)

    return out + ([points] if len(points) > 2 else [])


def painted(shaft, picture, roots, plane, clear, top):
    """Roots hung from the height `top`, those behind the hero (`far`) duller than the `near` ones;
    none over what is `clear` of them."""
    tones = np.full(picture.shape[:2], np.nan)
    for across, half, turn, long, seed in roots:
        ways = grown(np.random.default_rng(seed), (shaft.deck + across, shaft.foot - top), half, turn, long)
        for i, points in enumerate(sorted(ways, key=lambda one: one[0][2])):
            limb(tones, points, 3.3 - 0.5 * (points[0][2] < 2), seed + i)

    tones[clear] = np.nan
    solid = ~np.isnan(tones)
    cast = np.zeros_like(solid)
    cast[2:, 2:] = solid[:-2, :-2]
    shade = cast & ~solid & ~clear
    picture[shade, :3] = (picture[shade, :3] * 0.6).astype(np.uint8)
    colours = FAR if plane == 'far' else ROOT
    steps = np.clip(np.nan_to_num(tones).round().astype(int), 0, len(colours) - 1)
    picture[solid, :3] = colours[steps[solid]]

    return picture


FERNS = [('tile-foot-dress-r2', 5, 30, -118, 690), ('tile-foot-dress-r2b', 4, 24, 98, 676), ('tile-foot-dress-r2', 5, 26, 146, 742),
         ('tile-foot-dress-r2b', 4, 22, -92, 748), ('tile-terrace-dress-r2', 2, 24, -46, 640), ('tile-terrace-dress-r2b', 2, 20, 52, 712),
         ('tile-terrace-dress', 2, 28, -170, 620), ('tile-terrace-dress-r2', 2, 26, 196, 622), ('tile-foot-dress-r2b', 4, 24, 248, 700),
         ('tile-terrace-dress-r2b', 2, 18, 84, 780), ('tile-terrace-dress-r2', 2, 20, -84, 792)]


def lay_fern(shaft, picture, fern):
    name, index, width, across, up = fern
    piece = np.asarray(finished(lift(name, index, width), 'cut', plant=True))
    left, foot = shaft.deck + across - piece.shape[1] // 2, shaft.foot - up + 6
    spot = picture[foot - piece.shape[0] : foot, left : left + piece.shape[1]]
    solid = piece[: spot.shape[0], : spot.shape[1], 3] == 255
    shade = 0.72 if abs(across) < 80 else 0.95
    spot[solid, :3] = (piece[solid, :3] * shade).astype(np.uint8)

    return picture


def lay_roots(picture, solid, brick):
    """The hoist's: down from the terraces' footing, on the wall behind it and out of the masses."""
    painted(HOIST, picture, BACK, 'far', solid | brick, TOP)
    painted(HOIST, picture, NEAR, 'near', brick, TOP)
    for fern in FERNS:
        lay_fern(HOIST, picture, fern)

    return picture
