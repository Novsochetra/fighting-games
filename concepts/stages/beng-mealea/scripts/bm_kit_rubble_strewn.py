"""What grew and fell on the field's blocks, each where the plan sets it: roots that find their way along the
joints, ferns, and drifts of dead leaves."""
import numpy as np

from bm_kit_matter import calmed
from bm_kit_rubble_life import dropped, fern
from bm_kit_rubble_roots import tapered
from bm_kit_rubble_routes import grown, route, spine_of, toll

# leaves as the wind left them, a digit a step of their ramp: long and low, thicker at one end
HEAPED = (
    ('......45........', '...54344.45.....', '.4433443344354..', '223323222.332234'),
    ('.........55..', '....45.4434..', '.54344433343.', '3332322322.22'),
    ('....54.......', '..443445.45..', '4334334443435', '.22232.3223..'),
    ('..45...54.', '54434.4345', '3323343322'),
)


def roots(ground, field, places, seed):
    """The roots' tones, those of the moss on them, and how much darker the stones to their lower right are."""
    price, random = toll(field, 5), np.random.default_rng(seed)
    wood, green = (np.full(ground.solid.shape, np.nan) for _ in range(2))
    local = lambda spot: (ground.at(spot[0]), spot[1] - ground.skip)
    for start, stop, thick in places:
        spine = spine_of(route(price, local(start), local(stop), True))
        for share, side in ((0.35, 1), (0.62, -1)):
            fork = spine[int(len(spine) * share)]
            end = fork + (side * random.uniform(14, 34), random.uniform(12, 26))
            branch = spine_of(route(price, fork, end, True))
            grown((wood, green), field, branch, tapered(len(branch), thick * 0.55, 6, 0.8), 2.0, random)

        grown((wood, green), field, spine, tapered(len(spine), thick, 0, 0.8), 2.4, random, bark=thick > 4)

    solid = ~np.isnan(wood)
    cast = (np.roll(solid, (2, 1), (0, 1)) | np.roll(solid, (1, 1), (0, 1))) & ~solid

    return calmed(wood), green, np.where(cast, 1.6, 0)


def ferns(ground, places, seed):
    random = np.random.default_rng(seed)
    tones = np.full(ground.solid.shape, np.nan)
    for column, foot, kind, light in places:
        fern(tones, ground.at(column), foot - ground.skip, kind, light + random.uniform(-0.1, 0.1))

    return tones


def drifts(ground, places):
    """`places` are (column, the row of the walk line it lies on, kind)."""
    tones = np.full(ground.solid.shape, np.nan)
    for column, row, kind in places:
        walk = ground.beside(ground.tops, column, row)
        if walk is not None:
            dropped(tones, HEAPED[kind], (walk + 5, ground.at(column)))

    return tones
