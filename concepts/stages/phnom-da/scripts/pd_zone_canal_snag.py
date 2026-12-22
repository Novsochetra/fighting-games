"""A drowned tree caught in the old canal right beside the ferry's lane: its root plate torn out of the bank and
standing in the water, its trunk (`pd_zone_canal_trunk.py`) held up level, WALK rows down its picture, for the limbs
it fell on hold it off the water, the rest of it going under. A cormorant keeps its one high branch. Light from the
left; its water is on row LINE."""
import numpy as np

from pd_back_water_fields import tones
from pd_back_water_kit import aired, picture_of
from pd_fx_tools import wavy
from pd_zone_canal_drowned import in_the_flood
from pd_zone_canal_gate_growth import LEAF, creeper, tuft
from pd_zone_canal_glow import west_lit
from pd_zone_canal_limbs import BARK, limb, snapped
from pd_zone_canal_things import drawn
from pd_zone_canal_trunk import OVER, trunk
from pd_zone_canal_wet import broken

WIDTH, LINE, UNDER = 166, 86, 10
HEIGHT = LINE + UNDER
# the trunk's level top, 48 over the ferry's deck, and the columns it is walked between
WALK, LEVEL = LINE - 50, (42, 106)
# a breath of rain between it and the lane
AIR = (120, 138, 142)
# wet earth no darker than the wood: whoever fights before it stands clear of it
CLAY = tones('2e2723', '493c33', '5d4f44', '736353', '8c7a64')
PLATE = {'middle': (24, LINE - 32), 'half': (9, 42)}
# roots that reach out of the plate behind it, away from the trunk: points, how thick at both ends
REACHING = [(((24, 24), (17, 11), (19, 0)), (5, 1)), (((26, 18), (31, 8), (29, 1)), (3, 1)),
            (((20, 32), (9, 24), (6, 11)), (5, 1)), (((18, 40), (9, 37), (1, 40)), (4, 1)),
            (((18, 50), (7, 53), (2, 63)), (5, 1.4)), (((18, 62), (9, 66), (7, 78)), (4, 1.4)),
            (((20, 70), (10, 78), (4, LINE + 2)), (6, 3)), (((30, 72), (37, 78), (39, LINE + 2)), (5, 3)),
            (((28, 22), (37, 15), (43, 17)), (3, 1))]
# and those that still hold its clay
HOLDING = [(((27, 14), (17, 34), (20, 60)), (4, 2)), (((28, 20), (30, 48), (24, 82)), (4, 2)),
           (((20, 36), (15, 54), (20, 78)), (3, 1)), (((31, 50), (26, 64), (31, 84)), (3, 2)),
           (((19, 26), (25, 33), (24, 47)), (1.6, 1)), (((29, 36), (22, 45), (23, 58)), (1.6, 1)),
           (((17, 56), (24, 63), (23, 76)), (2, 1)), (((30, 24), (24, 21), (21, 13)), (2, 1))]
# where the trunk comes out of the plate, and how far it reaches
TRUNK = (31, 87)
# the roots it flares into, from the plate out along the trunk, each its own length: points, how thick at both ends
FLARES = [(((25, 23), (31, 33), (47, 38)), (6, 1.2)), (((26, 41), (35, 44), (55, 43)), (6, 1)),
          (((25, 50), (32, 49), (42, 50)), (4, 1)), (((24, 70), (30, 57), (50, 53)), (6, 1.4))]
# between them it is torn: columns and rows of the dark, and the pale fibres that stand out of it
TORN = ((31, 37, 4), (32, 47, 3), (31, 53, 5), (33, 61, 2))
FIBRES = ((33, 37, 3), (34, 47, 2), (35, 53, 3), (34, 54, 2))
# a strip of its bark hangs off under it
STRIP = [(39, 57), (38, 63), (40, 69)]


def root_plate(pixels, chance):
    """The disc of roots and clay seen on its edge: tall and thin, ragged, its foot in the bed."""
    rows, columns = np.mgrid[0:HEIGHT, 0:WIDTH]
    (x, y), (across, down) = PLATE['middle'], PLATE['half']
    steps = np.arange(0, HEIGHT + 4, 4)
    left, right = (np.interp(np.arange(HEIGHT), steps, chance.uniform(-2.6, 2.6, len(steps))) for _ in range(2))
    half = across * np.sqrt(np.clip(1 - ((rows - y) / down) ** 2, 0, 1))
    clod = (columns > x - half - left[:, None]) & (columns < x + half + right[:, None]) & (half > 1)
    clods = wavy((HEIGHT, WIDTH), 3.4, 2.6, 19) * 1.3 + chance.uniform(-0.45, 0.45, (HEIGHT, WIDTH))
    # the dark is only in what the roots have pulled apart
    cracks = wavy((HEIGHT, WIDTH), 2.2, 11, 27) < -0.62
    lumps = 2.9 - (columns - x + across) / 10 - np.abs(rows - y + 12) / 44 + clods - cracks * 1.9
    tone = np.clip(np.round(lumps), 0, 4).astype(int)
    pixels[clod] = np.dstack([np.array(CLAY)[tone], np.full((HEIGHT, WIDTH), 255)])[clod].astype(np.uint8)
    for points, ends in HOLDING:
        limb(pixels, points, ends, int(chance.integers(1, 90)))


def flared(pixels):
    """Where trunk and plate meet: its roots run out along it, dark and torn between them, a strip of bark let down."""
    for x, y, long in TORN:
        pixels[y:y + 2, x:x + long, :3] = BARK[1]
        pixels[y + 1, x + long - 1, :3] = BARK[2]
    for which, (points, ends) in enumerate(FLARES):
        limb(pixels, points, ends, 51 + which)
    for x, y, long in FIBRES:
        pixels[y, x:x + long, :3] = BARK[6]
        pixels[y, x + long - 1, :3] = BARK[5]
    limb(pixels, STRIP, (3, 1), 58)


def dimmed(pixels):
    """The trunk's underside and the bough it lies on go paler and greyer by steps, away from its lit top and its plate:
    whoever fights the last fight before them is made out."""
    rows, columns = np.mgrid[0:LINE, 0:WIDTH]
    share = np.clip((rows - WALK - 5) / 12, 0, 1) * np.clip((columns - 36) / 16, 0, 1)
    share = (np.round(share * 4) / 4)[..., None]
    rgb = pixels[:LINE, :, :3].astype(float)
    grey = rgb.mean(-1, keepdims=True)
    laid = rgb + ((grey - rgb) * 0.32 + (9, 10, 10)) * share
    pixels[:LINE, :, :3] = np.where(pixels[:LINE, :, 3:] > 0, laid, 0)


def lying(pixels):
    """The trunk, its upper side without a gap from end to end of what is walked."""
    left, across = TRUNK
    bark = trunk(across)
    part = pixels[WALK - OVER:WALK - OVER + len(bark), left:left + across]
    solid = bark[..., 3] > 0
    part[solid] = bark[solid]

    for x in range(LEVEL[0] - 8, LEVEL[1] + 3):
        gap = int(np.argmax(pixels[WALK:, x, 3] > 0))
        pixels[WALK:WALK + gap + 1, x] = (*BARK[5 if broken(x, 41) else 4], 255)


def crown(pixels):
    """What its crown has left: the bough it lies on, forked over the water, and a limb of the rest come up further on."""
    limb(pixels, [(88, WALK + 12), (102, WALK + 32), (113, LINE + 3)], (9, 6), 35)
    limb(pixels, [(104, WALK + 34), (116, WALK + 25), (127, WALK + 23)], (4, 1.4), 36)
    limb(pixels, [(128, LINE + 3), (139, LINE - 10), (156, LINE - 15)], (5, 1.8), 33)
    limb(pixels, [(141, LINE - 10), (145, LINE - 18), (143, LINE - 25)], (2.4, 1), 38)


def high_branch(pixels):
    """The one the cormorant keeps, up out of the trunk's far end."""
    limb(pixels, [(97, WALK + 9), (106, WALK - 6), (123, WALK - 20)], (8, 3), 31)
    limb(pixels, [(108, WALK - 10), (107, WALK - 19), (100, WALK - 27)], (3, 1.4), 32)
    snapped(pixels, (123, WALK - 20), (5, -5), 4)


def grown(pixels, chance):
    """Moss along what lies level, orchids and ferns in its forks, creepers let down over the water."""
    for x in range(38, 116):
        top = int(np.argmax(pixels[WALK - 2:, x, 3] > 0)) + WALK - 2
        if broken(x, 23):
            pixels[top, x, :3] = LEAF[3]
            for down in range(1, 2 + broken(x + 3, 29) + (x % 5 == 1)):
                pixels[top + down, x, :3] = LEAF[2 if down == 1 else 1]
    for x, top, long in ((50, WALK + 20, 9), (59, WALK + 18, 19), (63, WALK + 17, 7), (78, WALK + 15, 13), (103, WALK + 11, 9)):
        creeper(pixels, x, top, long, chance)
    for x, foot, tall in ((52, WALK, 5), (112, WALK - 13, 5), (25, 12, 6)):
        tuft(pixels, x, foot, chance, tall)


def snag():
    chance = np.random.default_rng(8)
    pixels = drawn(WIDTH, HEIGHT)
    for points, ends in REACHING:
        limb(pixels, points, ends, int(chance.integers(1, 90)))
    crown(pixels)
    lying(pixels)
    high_branch(pixels)
    root_plate(pixels, chance)
    flared(pixels)
    dimmed(pixels)
    grown(pixels, chance)
    west_lit(pixels, 0.2, (0, 0, WIDTH, LINE - 8))
    in_the_flood(pixels, LINE, (17, 61))

    return aired(picture_of(pixels), AIR, 0.08, 0.02)
