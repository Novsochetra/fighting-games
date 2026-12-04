"""What the two rides scroll past and stand on, at world pixels (build spec 2, 5 and 7 "Rides").

The basket ride: the cliff in three stretches with what lives on it, the hawk, swifts and mist it
passes (`ride_life.py`), the plain far below, the basket itself, and the cliff's rim the ride
arrives at (its winch is a piece of its own).

The scaffold ride: the temple wall in three stretches at the same scale (`ride_life.py`), the raiders' scaffold posts behind the
deck and a single frame column before it (darker, drawn over the fighters), and the lift's deck.
"""
import numpy as np
from PIL import Image
from scipy import ndimage

from pv_cut import (
    array, faded_ends, despeckled, fold, keyed, painting, picture, pure, resized, rim_lit, sheet_pieces, trimmed,
    unmixed,
)
from ramps import toward_ramps
import ride_life

# the near frame columns: darkened 60 % toward the darkest slate, a pixel of the light on the right
NEAR_POSTS = (20, 26, 42)
RIM = (255, 176, 80)


def near_posts():
    column = trimmed(resized(sheet_pieces('pv-tile-lift-frame')[0][1], 40 / 310))
    values = array(column)
    values[..., :3] += (np.array(NEAR_POSTS) - values[..., :3]) * 0.6

    return fold(rim_lit(picture(values), RIM, ring=0), 32)


def whole(name, scale, join=9):
    biggest = max(sheet_pieces(name, join=join), key=lambda found: found[1].width * found[1].height)[1]

    return toward_ramps(fold(despeckled(trimmed(resized(biggest, scale)), 6), 40), 0.2)


def cliff_rim():
    # the rim the basket arrives at, its winch and its crates cut out (the winch is a piece)
    values = np.asarray(keyed('pv-cliff-rim-b')).copy()
    values[:380, 400:840] = 0

    rim = np.asarray(despeckled(trimmed(resized(Image.fromarray(values, 'RGBA'), 300 / 1408)), 20)).astype(float)
    # its underside hangs below the arriving screen on the ride: a broken foot, never a ruled one
    rim = ride_life.ragged_bottom(rim, 11, depth=30)

    return toward_ramps(fold(picture(rim), 48), 0.2)


# the raiders' scaffold is two lattice towers in its picture, apart at this painted column
SCAFFOLD_TOWERS = ((150, 420), (444, 724))
POST_WIDTH = 50


def scaffold_towers():
    # each tower of the scaffold on its own, 50 wide, to stand either side of the deck and repeat
    # on up the shaft
    sheet = unmixed(pure(painting('pv-shaft-scaffold-fix')))
    out = []
    for left, right in SCAFFOLD_TOWERS:
        tower = trimmed(sheet.crop((left, 0, right, sheet.height)))
        out.append(toward_ramps(fold(despeckled(resized(tower, POST_WIDTH / tower.width), 6), 40), 0.2))

    return out


def flat_keyed(name, tolerance=48):
    # a picture painted on a flat sky of its own colour instead of the magenta: the sky is the
    # colour of its corner, cleared wherever it reaches in from the picture's edges
    values = np.asarray(painting(name)).astype(int)
    sky = values[4, 4]
    near = np.abs(values - sky).sum(axis=2) < tolerance
    labels, _ = ndimage.label(near)
    edge_labels = set(np.unique(np.concatenate([labels[0], labels[-1], labels[:, 0], labels[:, -1]]))) - {0}
    clear = np.isin(labels, list(edge_labels))
    alpha = np.where(clear, 0, 255)

    return Image.fromarray(np.dstack([values, alpha]).astype(np.uint8), 'RGBA')


HEAD_PAVING = 75


def scaffold_head():
    head = flat_keyed('pv-scaffold-head-fix')
    head = trimmed(resized(head, 330 / 1368))
    # only a course of the terrace under its paving (row 75): the tiles below are the ground's own
    head = head.crop((0, 0, head.width, HEAD_PAVING + 8))

    return toward_ramps(fold(despeckled(head, 6), 40), 0.2)


def vista():
    land = trimmed(despeckled(keyed('pv-ride-vista'), 200))

    plain = resized(land, 384 / land.width)
    # one painted plain, used once, no more than its painted rows; its horizon thins over 20 rows
    # and its right end over 24, in their cover (review R13)
    values = np.asarray(plain).astype(float)
    values[:20, :, 3] *= np.linspace(0, 1, 20)[:, None]
    thinned = faded_ends(picture(values), 24, sides=('right',))

    return toward_ramps(fold(thinned, 48), 0.2)


def strips():
    tower_left, tower_right = scaffold_towers()

    return {
        **ride_life.cliff(),
        **ride_life.ride_life(),
        **ride_life.skies_alive(),
        'ride-vista': vista(),
        'cliff-rim': cliff_rim(),
        'basket': whole('pv-basket', 100 / 818),
        **ride_life.temple_wall(),
        'shaft-tower-left': tower_left,
        'shaft-tower-right': tower_right,
        'shaft-posts-near': near_posts(),
        'scaffold-lift': whole('pv-scaffold-lift', 96 / 979),
        'scaffold-head': scaffold_head(),
    }
