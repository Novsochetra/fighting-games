"""The cut's back walls, each a picture set behind the road at its own offset: the dug gallery under
the first bench, the head of the gully, the spur the cart ramp goes under and the yard's wall.
Every number here is an offset in the zone (columns) or a row of the screen."""
import random

from PIL import Image, ImageDraw

from pd_hill_kit import HEIGHT
from pd_zone_cut_quarry import WALL, quarried
from pd_zone_cut_quarry_marks import clumped, rinsed
from pd_zone_cut_lips import mossy_lips, overgrown
from pd_zone_cut_springs import drained, spouted
from pd_zone_cut_stone import darker, grassy, shaded_under
from pd_zone_cut_weather import overhung, seeped, seeps_under_moss
from pd_zone_cut_wood import framed
from pd_zone_cut_mouth import holed, without
from pd_zone_cut_yard import cold_niche, cooled, darkened, niche, root, sheened, undercut

VINE = ((58, 70, 34), (86, 98, 44), (128, 138, 64))
# the vines that hang down the walls, `(column, row, long)`: pictures of their own, as the wind has them
# (`pd_zone_cut_wind`); none beside the torrent on its right, where it stands alone against plain stone
HUNG = {'gully': (170, 444, [(214, 88, 22), (228, 74, 24), (246, 56, 30), (278, 34, 34), (284, 34, 20), (412, 84, 24)]),
        'yard': (596, 1156, [(656, 50, 22), (712, 49, 28), (718, 49, 16), (788, 72, 38), (792, 72, 20), (1112, 96, 30),
                             (1126, 66, 44), (1132, 66, 26)])}


def local(steps, left):
    return [(start - left, end - left, *rest) for start, end, *rest in steps]


def daylight(width, bright, dim=70):
    """Where the day reaches: `bright` boxes `(left, right, top, bottom)` in an unlit wall."""
    shape = Image.new('L', (width, HEIGHT), dim)
    for left, right, top, bottom in bright:
        ImageDraw.Draw(shape).rectangle((left, top, right, bottom), fill=255)

    return shape


GALLERY = (68, 192)


def gallery_wall():
    """`cut-wall-gallery`: the drift under the first bench, dark but for what its lamp lights."""
    left, right = GALLERY
    width = right - left
    wall = quarried(width, [([(0, width, 120)], 0.2)], 21)
    wall = seeped(wall, [(20, 134, 9, 60), (70, 134, 12, 70)], WALL, 6)
    lamp = [(40, 92, 146, 216)]
    wall = darker(wall, daylight(width, lamp, 120))
    wall = framed(wall, [(26, 140, 216), (96, 140, 216)], (4, 118, 139), 4, 0.3)
    wall = shaded_under(wall, [(0, width, 134)], 22, 0.5)

    return trimmed_top(wall, 120)


def trimmed_top(picture, row):
    return picture.crop((0, row, picture.width, picture.height))


GULLY = (170, 444)
GULLY_BACK = [(200, 236, 70), (236, 262, 52), (262, 300, 30), (300, 372, 44), (372, 400, 58)]
GULLY_FRONT = [(178, 204, 98), (204, 252, 84), (252, 284, 104), (354, 376, 106), (376, 420, 80), (420, 440, 94)]
GULLY_STEPS = GULLY_BACK + GULLY_FRONT
# where the run-off breaks out of the hill: columns and rows of the hole its fall starts in
MOUTH = (297, 343, 60, 78)
# the wet beside the big fall and under what hangs over the lips: `(left, row, wide, long)`
GULLY_WET = ((286, 72, 7, 104), (347, 70, 5, 64), (356, 52, 5, 66), (232, 60, 8, 60), (270, 34, 6, 70), (404, 82, 7, 56),
             (214, 110, 5, 40))
# the second hollow of the bench stands open: nothing shows under it but the far country
OPEN_BENCH = (170, 260, 128)
# the wall behind whoever fights under the jar's shelf, and under the fallen trunk: `(left, right, top, foot)`; the
# second in the wet slate of the spray, so dark and rust-red fighters both stand clear of it
UNDER_SHELF, UNDER_TRUNK = (180, 226, 84, 120), (284, 388, 122, 200)
SPRAYED = (0.82, 1.03, 1.2)


def gully_wall():
    """`cut-wall-gully`: the cleft the torrent falls into, roots over it and stone to both sides."""
    left, right = GULLY
    width = right - left
    rng = random.Random(8)
    steps = local(GULLY_STEPS, left)
    wall = quarried(width, [(local(GULLY_BACK, left), -0.35), (local(GULLY_FRONT, left), 0.3)], 8)
    wall = clumped(wall, steps, 5)
    wall = seeped(wall, [(x - left, top, wide, tall) for x, top, wide, tall in GULLY_WET], WALL, 17)
    wall = overhung(wall, (184 - left, 240 - left, 84, 18), WALL, 19, 1)
    for (first, last, *rows), seed, courses in ((UNDER_SHELF, 13, 0), (UNDER_TRUNK, 14, 12)):
        wall = rinsed(wall, (first - left, last - left, *rows), seed, courses=courses)
    wall = holed(wall, MOUTH[0] - left, MOUTH[1] - left, *MOUTH[2:])
    wall = seeps_under_moss(grassy(wall, steps, rng, rest=0.45), WALL, 15)
    for x, top, long, seed in ((290, 32, 62, 4), (386, 60, 40, 9), (208, 86, 40, 12)):
        wall = root(wall, x - left, top, long, seed)

    wall = cooled(wall, (UNDER_TRUNK[0] - left, UNDER_TRUNK[1] - left, *UNDER_TRUNK[2:]), SPRAYED)

    return without(wall, *(edge - left for edge in OPEN_BENCH[:2]), OPEN_BENCH[2])


YARD = (596, 1156)
YARD_BACK = [(600, 610, 104), (610, 622, 86), (622, 650, 62), (650, 676, 45), (676, 706, 30), (706, 736, 45),
             (736, 798, 56), (798, 818, 80), (1104, 1116, 92), (1116, 1138, 62), (1138, 1156, 30)]
# the uncut rock that shuts the yard in, sheer to its floor, and the low benches that let the tower look over them
YARD_SIDES = [(744, 794, 72), (1100, 1124, 108), (1124, 1156, 84)]
YARD_LOW = [(794, 806, 82), (806, 830, 66), (830, 878, 59), (878, 890, 74), (890, 930, 95), (930, 990, 118),
            (990, 1048, 126), (1048, 1088, 92), (1088, 1100, 126)]
YARD_STEPS = YARD_BACK + YARD_SIDES + YARD_LOW
YARD_WET = ((684, 30, 6, 26), (1110, 108, 6, 44), (1118, 62, 9, 96), (1136, 84, 5, 40), (778, 57, 9, 78), (744, 74, 5, 70),
            (957, 130, 10, 46), (726, 88, 9, 66), (806, 90, 5, 30), (884, 84, 5, 34), (1012, 128, 5, 30),
            (1056, 118, 5, 30), (1093, 130, 5, 24))
# the smith's hollow under the highest of them, `(left, right, top, foot)`, and his fire: column, row, reach
SMITHY, FORGE = (816, 880, 80, 121), (848, 100, 34)
# the yard's one candle niche, in the stub under the tower: its column, and its sill, over the fighters' heads
NICHE = (1071, 114)
# and two the rain has put out: column, sill, how tall, where the stub of wax stands
COLD_NICHES = [(1056, 143, 13, -1), (1107, 133, 14, 1)]
# where the wall lets its water out: a drain under its first lip, a notch in the low bench
DRAIN, NOTCH = (616, 105), (1034, 126)
# the pit's own wall goes cool behind the fighters
PIT, SLATE = (930, 1100, 88, 216), (0.78, 0.84, 0.97)


def yard_wall():
    """`cut-wall-yard`: the uncut spur over the ramp, then the yard's own wall, low where the tower looks over it."""
    left, right = YARD
    width = right - left
    planes = [(YARD_BACK, -0.35), (YARD_SIDES, 0.3), (YARD_LOW, 0.6)]
    wall = quarried(width, [(local(each, left), light) for each, light in planes], 14)
    wall = mossy_lips(wall, YARD_STEPS, left)
    wall = seeped(wall, [(x - left, top, wide, tall) for x, top, wide, tall in YARD_WET], WALL, 23)
    wall = overhung(wall, (626 - left, 738 - left, 88, 48), WALL, 25)
    wall = undercut(wall, (SMITHY[0] - left, SMITHY[1] - left, *SMITHY[2:]), (FORGE[0] - left, *FORGE[1:]), WALL)
    wall = cooled(wall, (PIT[0] - left, PIT[1] - left, *PIT[2:]), SLATE)
    wall = framed(wall, [(644 - left, 92, 144), (690 - left, 92, 152), (732 - left, 92, 152)],
                  (634 - left, 742 - left, 94), 9, 0.2)
    wall = shaded_under(wall, local([(624, 656, 88), (656, 704, 96), (704, 736, 88)], left), 26, 0.4)
    wall = shaded_under(wall, [(736 - left, 756 - left, 122)], 26, 0.5)
    wall = darkened(wall, (790 - left, 936 - left, 130, 176), 0.5)
    wall = sheened(wall, 942 - left, (100, 166), 3)
    wall = niche(wall, NICHE[0] - left, NICHE[1])
    for x, sill, tall, wax in COLD_NICHES:
        wall = cold_niche(wall, (x - left, sill), tall, wax)
    wall = drained(wall, DRAIN[0] - left, DRAIN[1])
    wall = spouted(spouted(wall, 962 - left, 118), NOTCH[0] - left, NOTCH[1])

    return seeps_under_moss(overgrown(wall, left), WALL, 21)


def walls():
    return {'cut-wall-gallery': gallery_wall(), 'cut-wall-gully': gully_wall(), 'cut-wall-yard': yard_wall()}
