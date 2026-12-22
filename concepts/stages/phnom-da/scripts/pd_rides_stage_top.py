"""The summit's edge as the roped stage climbs to it: the low stone weir its flood stands behind, the hill's own side that
goes on under it to the left of the wall, the water that runs down there, and the cloud all of it stands in."""
import numpy as np
from PIL import Image

import pd_fx_falls as falls
from pd_art import graded, painting
from pd_hill_kit import canvas, fewer_colours, flipped, hazed
from pd_kit_court import MOSS, SAND
from pd_kit_matter import calmed, noise
from pd_rides_fields import KITS
from pd_rides_matter import lay_matter, spread
from pd_rides_scaffold import COURT_COLUMN, WALL, course, wall
from pd_rides_stage_cloud import over, under, veil
from pd_rides_stage_mist import wood_in_mist

# the weir's top lies five rows under the flood's line, this many over the row the court's picture ends on
WEIR = 19
WING, WING_TALL, BEHIND = 340, 104, 12
# how far the cloud comes in front of the wall, past its corner
BEFORE = 70
HAZE = np.array((226, 200, 150), float)
# the water over the weir: its column, how wide, how far it holds; the great one comes down the red gully in the hill
SHEETS = ((44, 11, 84), (118, 7, 86), (214, 34, 92), (266, 6, 88), (318, 14, 84))


def wing(wide=WING):
    """The hill's own side going on left past the wall's corner, under the weir: boulders, red earth and trees, out of the
    paintings of the tower's hill, in the light of the low sun."""
    near, far = (painting(name, 504, 48) for name in ('tower-mid-b', 'tower-mid'))
    side = canvas(wide, WING_TALL)
    turned = flipped(far.crop((40, 158, 465, 283)))
    wood = near.crop((80, 208, 180, 283))
    for x in range(-20, wide, 66):
        side.alpha_composite(wood, (max(x, 0), 0), (max(-x, 0), 4))
    side.alpha_composite(turned, (0, 0), (196, 4))
    side.alpha_composite(near.crop((40, 163, 465, 283)), (22, 0), (3, 3))
    side = hazed(graded(side, (1.1, 1.0, 0.84), 0.86, 6), HAZE, 0.14, 0.4, (0, WING_TALL))

    return np.asarray(fewer_colours(side, 40)).copy()


def slabs(picture, seed=91):
    """The wing's weir: slabs of their own lengths, worn hollow where the water goes over, wet and dark under it."""
    rng = np.random.default_rng(seed)
    x = 0
    while x < WING:
        long = int(rng.integers(17, 34))
        worn = int(rng.integers(0, 3))
        for column in range(x, min(x + long, WING)):
            tones = np.array((5.4, 4.2, 3.8, 3.4, 3.0, 2.4, 0.6)) - (column == x) * 1.6 + rng.normal(0, 0.2, 7)
            picture[: 2 + worn, column] = 0
            body = SAND[np.clip(tones.round().astype(int), 0, 6)]
            picture[2 + worn : 9 + worn, column, :3] = body + (HAZE - body) * 0.16
        x += long

    return picture


def footing():
    """What the weir's slabs lie on: a course of the wall's own blocks, sunk in the hill, grass over its foot."""
    field, tones, colours, _ = KITS['court']()
    size = (WING + BEHIND, WEIR)
    laid = spread(field, tones, size, (COURT_COLUMN - WING, 216 - WEIR))
    out = np.zeros((WEIR, WING + BEHIND, 4), np.uint8)
    lay_matter(out, calmed(laid['tones'] - 0.5), colours, np.ones(size[::-1], bool))
    lie = noise((WING + BEHIND, 8), (26, 8), 77)[0] * 3.4 + noise((WING + BEHIND, 8), (5, 8), 78)[0] * 1.8
    for column, top in enumerate(np.clip(WEIR - 3.5 - lie, 9, WEIR - 1).round().astype(int)):
        out[top:, column, :3] = MOSS[np.clip(4 - (np.arange(WEIR - top) + column % 2) // 2, 1, 3)]

    return out


def weir():
    corner, solid, _ = wall(WEIR, 216 - WEIR)
    corner = course(corner, solid, WALL.foot, 8)
    out = np.zeros((WEIR, WING + WALL.width, 4), np.uint8)
    out[:, : WING + BEHIND] = slabs(footing())
    there = corner[..., 3] > 0
    out[:, WING:][there] = corner[there]

    return out


def sheets(frame):
    """The flood over the weir and down the hill's side, torn as it goes into the cloud."""
    out = np.zeros((WEIR + 96, WING, 4), np.uint8)
    for left, wide, tall in SHEETS:
        fall = np.asarray(graded(falls.whole(wide, tall, frame, 400 + left), (1.04, 0.99, 0.86)).convert('RGBA'))
        start = left + wide // 2 - fall.shape[1] // 2
        spot = out[1 : 1 + fall.shape[0], max(start, 0) : start + fall.shape[1]]
        fall = fall[: spot.shape[0], : spot.shape[1]]
        spot[fall[..., 3] > 0] = fall[fall[..., 3] > 0]

    return out


def pictures():
    out = {
        'ride/stage-kerb': weir(),
        'ride/stage-wing': wing(WING + BEHIND),
        'ride/stage-cloud': over(WING + BEFORE),
        'ride/stage-cloud-under': under(WING + BEFORE + 20),
        'ride/stage-veil': veil(420, 190),
        'ride/stage-mist': wood_in_mist(),
    }
    for frame in range(4):
        out[f'ride/stage-weir-{frame}'] = sheets(frame)

    return {name: Image.fromarray(pixels) for name, pixels in out.items()}
