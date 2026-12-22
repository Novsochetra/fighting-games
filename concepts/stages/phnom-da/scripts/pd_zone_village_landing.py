"""What carries the village's first low deck and the near end of the cook's: a round stilt, a stouter post
where the two decks meet, one brace between them, all open to the water behind."""
from pd_zone_village_matter import INK, blank, box, lashing
from pd_zone_village_posts import FOOT, SILT
from pd_zone_village_stair import weeds
from pd_zone_village_water import TIMBER, stilt

WIDTH = 64
# the row of the low deck's boards' underside, and of the road's own 0, in a picture that starts at the
# underside of the cook's deck
UNDER = 7
ROAD = 16
LOW_DECK = 48


def joist(canvas, right):
    """The beam along under the boards, in their shade, the ends of three joists on it."""
    for row, level in enumerate((1, 2, 1)):
        box(canvas, 0, UNDER + row, right, UNDER + row + 1, TIMBER[level])
    box(canvas, 0, UNDER + 3, right, UNDER + 4, INK)
    for x in (5, 34):
        box(canvas, x, UNDER, x + 4, UNDER + 4, INK)
        box(canvas, x + 1, UNDER + 1, x + 3, UNDER + 3, TIMBER[4])


def brace(canvas, start, end):
    (x0, y0), (x1, y1) = start, end
    for x in range(x0, x1):
        y = round(y0 + (y1 - y0) * (x - x0) / (x1 - x0))
        for down, colour in enumerate((INK, TIMBER[5], TIMBER[3], TIMBER[2], INK)):
            canvas[y + down, x] = (*colour, 255)


def landing_piles():
    canvas = blank(WIDTH, ROAD + FOOT)
    joist(canvas, LOW_DECK)
    brace(canvas, (24, UNDER + 4), (48, ROAD + 5))

    foot = ROAD + FOOT
    for left, top, wide in ((19, UNDER + 3, 6), (LOW_DECK - 1, 0, 8)):
        stilt(canvas, left, top, foot, wide)
        box(canvas, left, top, left + wide, top + 3, TIMBER[1])
        weeds(canvas, left, wide, ROAD + 1, left % 5 + 2)
        canvas[ROAD - 4, left + 2:left + wide - 2] = (*SILT, 255)

    lashing(canvas, 18, UNDER + 5, 8, 3)
    lashing(canvas, LOW_DECK - 2, UNDER + 1, 10, 4)

    return canvas


LANDING = {'landing-piles': landing_piles}
