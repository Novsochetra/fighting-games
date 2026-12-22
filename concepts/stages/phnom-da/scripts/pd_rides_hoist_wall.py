"""The hoist's shaft, from the cave's great chamber to the lowest terrace: 600 x 930, and the broken wall
the terrace's water lies behind, cut from the same wall so its bricks run on.

From the foot up: the cave's boulders and dripstone, the old well's laterite lining with the raiders'
lit gallery in it, red earth held by roots, the terraces' sandstone footing and brick, with the drains
the rain comes out of."""
from PIL import Image

from pd_rides_breach import broken_through, strewn
from pd_rides_creepers import creepers
from pd_rides_drain_hall import pictures as hall_pictures
from pd_rides_galleries import cut_galleries
from pd_rides_hoist_bed import broken_wall
from pd_rides_hoist_water import pictures as water_pictures
from pd_rides_marks import lay_channel, lay_columns, lay_drain, lay_footing
from pd_rides_roots import lay_fern, lay_roots
from pd_rides_shaft import HOIST, STONES, in_opening, matters
from pd_rides_well import hill

# the world's column on the shaft's first one, as the ride leaves the cave and as it reaches the
# terraces (their cameras, and the deck's middle on the screen at each end)
CAVE_COLUMN, TERRACE_COLUMN = 6876 + 268 - HOIST.deck, 7560 + 80 - HOIST.deck
MOSS_WANTS = ((440, 560, 700, 780, 930), (1.6, 1.0, 0.75, 0.9, 1.0))
DRIPSTONE = ((-134, 150, 10, 3), (-112, 150, 6, 5), (-146, 160, 5, 9), (-96, 200, 4, 11), (108, 150, 6, 12))
# where the terraces' drains open: across from the deck's middle, and how high
DRAINS = ((-84, 830), (92, 846))
# the brick has come down here, and the great drain the terraces stand on shows: across from the deck, how high its
# middle, half its width and height; what grows in it
BREACH = (186, 832, 62, 30)
DAY = (232, 228, 200)
GROWN = (('tile-terrace-dress-r2', 2, 24, 128, 804), ('tile-foot-dress-r2b', 4, 26, 252, 812), ('tile-terrace-dress-r2b', 2, 20, 104, 838))
FOOTING = 758
# an old drain under the well, where the flood breaks in: from and to across, its floor's height
CHANNEL = (82, 178, 262)


def wall():
    all_matter = matters(HOIST, CAVE_COLUMN, TERRACE_COLUMN, 'terrace')
    picture, solid, owner, place = hill(HOIST, all_matter, MOSS_WANTS)
    picture = lay_columns(HOIST, picture, solid, DRIPSTONE)
    picture = lay_roots(picture, solid, owner == 'head')
    picture = lay_footing(HOIST, picture, solid, FOOTING)
    for across, high in DRAINS:
        picture = lay_drain(HOIST, picture, across, high)

    picture = lay_channel(HOIST, picture, place, CHANNEL)

    return cut_galleries(picture, all_matter), solid, in_opening(HOIST, place, 17), place


def opened(picture, place):
    across, high, wide, tall = BREACH
    spot = (HOIST.deck + across, HOIST.foot - high, wide, tall)
    out, open_air = broken_through(picture, place, spot, DAY, 411)
    strewn(out, open_air, STONES, 415, 0.5)
    creepers(out, open_air, 417)
    for fern in GROWN:
        lay_fern(HOIST, out, fern)

    return out


def pictures():
    picture, solid, framed, place = wall()
    laid = broken_wall(HOIST, picture)
    picture = opened(picture, place)

    walls = {
        'ride/hoist-shaft': picture[HOIST.over : HOIST.foot],
        'ride/hoist-bed': laid,
    }

    return {**{name: Image.fromarray(pixels) for name, pixels in walls.items()}, **water_pictures(), **hall_pictures()}
