"""The old shaft he falls down, from the quarry's yard into the cave: 680 x 684, the hole it shows
under the plank cover and its mouth in the cave's roof.

From the head down: the cut's wet red stone, red earth and roots, a stretch of the old well's lining
round it, then the cave's boulders, fallen in on one side over the great flooded gallery beyond."""
from PIL import Image

from pd_kit_cave import ROCK
from pd_rides_breach import broken_through, hung, strewn
from pd_rides_cut_marks import capped, lay_buried
from pd_rides_ends import bed, hole, mouth
from pd_rides_fall_water import JUTS
from pd_rides_juts import brink, far_hall, lay_jut
from pd_rides_marks import lay_columns
from pd_rides_roots import lay_fern, painted
from pd_rides_shaft import FALL, in_opening, matters
from pd_rides_well import hill
from pd_zone_cave_mouth import brink_opened, landing_mouth

# the world's column on the shaft's first one, as he lands in the cave and as he leaves the yard
CAVE_COLUMN, CUT_COLUMN = 6108 + 56 - FALL.deck, 5424 + 312 - FALL.deck
MOSS_WANTS = ((300, 440, 560, 684), (1.5, 0.9, 0.7, 0.95))
DRIPSTONE = ((-104, 90, 8, 3), (-92, 90, 5, 6), (112, 140, 9, 4), (98, 150, 5, 7), (-100, 236, 5, 8))
# across from the shaft's middle, half width, lean, length, which way it wanders
BACK = [(-34, 3.6, -0.02, 130, 61), (14, 5.0, 0.02, 160, 65), (44, 3.0, 0.03, 110, 70)]
NEAR = [(-150, 6.4, 0.05, 180, 75), (-98, 4.6, 0.035, 170, 78), (-230, 5.2, 0.0, 130, 83),
        (124, 6.6, -0.045, 190, 87), (196, 5.4, -0.02, 160, 93), (270, 4.8, 0.02, 130, 96)]
FERNS = [('tile-foot-dress-r2', 5, 28, -90, 556), ('tile-foot-dress-r2b', 4, 24, 102, 520), ('tile-foot-dress-r2', 5, 22, 66, 636),
         ('tile-foot-dress-r2b', 4, 20, -62, 648), ('tile-terrace-dress-r2', 2, 22, 20, 500), ('tile-terrace-dress-r2', 2, 24, -170, 500)]

# the fallen place: its middle across from the shaft's and the row it lies on, half its width and height
BREACH = (152, 488, 66, 44)
COLD = (134, 172, 196)


def opened(picture, place):
    across, row, wide, tall = BREACH
    spot = (FALL.deck + across, FALL.over + row, wide, tall)
    out, open_air = broken_through(picture, place, spot, COLD, 311)
    hung(out, open_air, 313)
    strewn(out, open_air, ROCK, 315)

    return out


def pictures():
    all_matter = matters(FALL, CAVE_COLUMN, CUT_COLUMN, 'cut')
    picture, solid, owner, place = hill(FALL, all_matter, MOSS_WANTS)
    picture = lay_columns(FALL, picture, solid, DRIPSTONE)
    cut = owner == 'head'
    picture = lay_buried(FALL, picture, cut & solid)
    painted(FALL, picture, BACK, 'far', solid | cut, 590)
    rock = picture.copy()
    painted(FALL, picture, NEAR, 'near', cut, 590)
    capped(picture, rock, FALL, NEAR, 590, cut)
    for across, row, _ in (*JUTS['l'], *JUTS['r']):
        lay_jut(picture, FALL.deck + across, FALL.over + row, owner)
    for fern in FERNS:
        lay_fern(FALL, picture, fern)
    picture = opened(picture, place)

    return {name: Image.fromarray(pixels) for name, pixels in {
        **{f'ride/fall-gallery-{frame}': far_hall(frame) for frame in range(4)},
        # open over the hole in the cave's roof (`cave-mouth`), which the zone draws from the screen's first row down
        'ride/fall-brink': brink_opened(brink(picture[FALL.foot - 60 : FALL.foot, FALL.deck - 100 : FALL.deck + 100], CAVE_COLUMN + FALL.deck - 100)),
        'ride/fall-shaft': picture[FALL.over : FALL.foot],
        'ride/fall-hole': hole(FALL, picture, solid),
        'ride/fall-bed': bed(FALL, picture, place, 19, gap=50),
        'dress/cave-mouth': landing_mouth(mouth(FALL, picture, in_opening(FALL, place, 17), place, (116, 116))),
    }.items()}
