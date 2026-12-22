"""What the ferry passes in the middle water, at 0.5: drowned palms, the fishers' lift net on
its jetty, a weir of stakes, and the first house of the village with its feet in the flood. Every column is
written as the screen's own as the ferry lies at the near stage."""
import numpy as np
from PIL import Image

from pd_art import graded
from pd_back_water_fields import tones
from pd_back_water_kit import aired
from pd_back_water_land import blank, glints, stood
from pd_back_water_lit import dugout, jetty, lit, openings
from pd_back_water_pieces import thing
from pd_zone_canal_near_things import BANANA, banana, rained
from pd_zone_canal_feet import ringed, wet_feet
from pd_zone_canal_hyacinth import hyacinth
from pd_zone_canal_outlier import eave_lamp, fishers_stage, house
from pd_zone_canal_things import NET_FEET, lift_net_strip
from pd_zone_canal_weir import weir

AIR = (128, 150, 156)
# the flood's silt, and the sky's pewter where the light lies on it
WATER = (148, 137, 100)
SKYLIGHT = (196, 206, 202)
WIDTH = 1060
SHIFT = 150
LINE = 179

BOARDS = tones('333738', '51524d', '716f62', '9a9682')
CANE = tones('3f4641', '6a6b59', '908c6e', 'b9b48c')
# the lift net's frame, old bamboo gone olive, a step of haze over it so that it never reads as the ferry's rigging
NET_CANE = tones('566159', '788073', '959883', 'b0b19a')
CORD = (184, 194, 186)
GREEN = tones('2c4439', '40604a', '587c55', '7c9a66')
BLOOM = (170, 152, 188)

HOUSE = (105, 690)
HOUSE_LAMPS = {'home-a': 0, 'home-b': 1}
# two oil lamps hung from the hem of its awning, on the house's own picture
AWNING_LAMPS = {'awning-a': (14, 64), 'awning-b': (31, 65)}
OUTLIER_LAMPS = ['outlier', 'outlier-eave', 'outlier-room']
NEAR_LAMPS = [*HOUSE_LAMPS, *AWNING_LAMPS, *OUTLIER_LAMPS]


# the column of the layer its strip is played at (`flow` of `canal-near`)
NET_LEFT = 217 + SHIFT
RING = (222, 214, 184)


def net_strip():
    """Played over the layer from NET_LEFT, its feet on LINE."""
    return lift_net_strip(NET_CANE, CORD)


def home(lamps):
    plain = thing('gable', HOUSE[0])
    rows = (round(plain.height * 0.42), round(plain.height * 0.84))
    found = openings(plain, rows, (5, 8))
    picture = embers(aired(graded(plain, (0.78, 0.87, 0.92), 0.84), AIR, 0.1))
    boxes = [found[which] for lamp, which in HOUSE_LAMPS.items() if lamp in lamps]

    pixels = np.array(lit(picture, boxes, 9) if boxes else picture)
    for lamp, hook in AWNING_LAMPS.items():
        eave_lamp(pixels, lamp in lamps, hook)

    return Image.fromarray(pixels)


# the clay stove under the eaves, its mouth (columns and rows of the house's own picture) glowing
STOVE = (slice(85, 90), slice(16, 22))
EMBER = [(92, 30, 22), (168, 64, 30), (226, 132, 52)]


def embers(picture):
    """The stove's dark mouth shows its fire: deep red at its edges, orange in the middle."""
    pixels = np.array(picture)
    mouth = pixels[STOVE]
    dark = (mouth[..., :3].astype(int).sum(-1) < 150) & (mouth[..., 3] > 0)
    rows, columns = np.nonzero(dark)
    heat = np.clip(2 - np.abs(columns - columns.mean()) / 2 - np.abs(rows - rows.max()) / 2.5, 0, 2)
    mouth[rows, columns, :3] = np.array(EMBER)[np.round(heat).astype(int)]

    return Image.fromarray(pixels)


# column and foot row of the outlying house, clear of the drowned tree while the ferry lies at the far
# landing; its smoke leaves it at column 16, row 101 (`canal-smoke`)
OUTLIER = (562, 177)


def palms():
    return [(rained(name, across, share), column + SHIFT, foot) for name, across, share, column, foot in
            (('palms-b', 56, 0.18, -4, 177), ('banana-c', 40, 0.16, -46, 178), ('coconuts', 60, 0.16, 790, 175))]


def near_sway():
    """The palms alone, which the scene bends in the storm's wind (`plume`)."""
    layer = blank(WIDTH)
    for picture, column, foot in palms():
        layer.alpha_composite(picture, (column, foot - picture.height))

    return layer


def near_with(lamps):
    layer = blank(WIDTH)

    def on_water(things, line=LINE, depth=26):
        placed = [(picture, column + SHIFT, foot) for picture, column, foot in things]
        stood(layer, placed, line, WATER, depth, 0.6)

    def on_posts(things):
        on_water([(wet_feet(picture), column, foot + 2) for picture, column, foot in things])

    on_water([(rained('reed', 30, 0.1), 30, 181), (rained('grass', 30, 0.1), 48, 181),
              (rained('grass', 24, 0.1), -14, 181)])

    on_posts([(jetty(76, 12, BOARDS, 21, 3), 204, LINE)])
    on_water([(dugout(38, BOARDS), 284, LINE + 1)])

    # the outlying house, and the fishers' walk from it on to the next one
    on_posts([(weir(22, 30, CANE, 3), 438, LINE), (house(lamps), OUTLIER[0], OUTLIER[1]),
              (fishers_stage(), OUTLIER[0] + 70, LINE)])
    on_water([(dugout(36, BOARDS), 648, LINE + 1), (hyacinth(26, GREEN, 5, BLOOM), 624, LINE + 2)])

    # the banana by the landing and the palms bend in the wind on a layer of their own just behind this
    # one (`banana_sway`, `near_sway`): here only their pictures in the water
    reflection = blank(WIDTH)
    stood(reflection, [(banana(), BANANA[0] + SHIFT, BANANA[1]), *palms()], LINE, WATER, 26, 0.6)
    reflection.paste((0, 0, 0, 0), (0, 0, WIDTH, LINE))
    layer.alpha_composite(reflection)
    on_posts([(home(lamps), HOUSE[1], 176)])
    on_water([(dugout(44, BOARDS), 738, LINE + 1), (rained('reed', 32, 0.08), 800, LINE + 2),
              (rained('grass', 34, 0.08), 822, LINE + 2)])

    pixels = np.array(glints(layer, [(0, LINE + 5, WIDTH - 12, 40)], SKYLIGHT, 31, 130))
    # round the lift net's two legs, whose own strip ends at its line
    for left in NET_FEET:
        ringed(pixels, (NET_LEFT + left, NET_LEFT + left + 3), LINE, RING)

    return Image.fromarray(pixels)
