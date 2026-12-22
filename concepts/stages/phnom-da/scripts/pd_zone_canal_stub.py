"""The last of the old way over the canal, 32 over the ferry's deck: two of its piles still carry a few boards, the
next ones slid into the water off their end. A raider keeps a lamp on the tall pile, let down on a cord from its arm
(the lamp itself swings, `canal-stub-lamp`), and somebody's cast net hangs under the boards to drip. Flat from the
side, light from the left; its water is on row LINE, its boards on row WALK."""
import numpy as np

from pd_back_water_kit import picture_of
from pd_zone_canal_drowned import MOSS, in_the_flood, weathered
from pd_zone_canal_gate_growth import creeper
from pd_zone_canal_gate_watch import CANE, CORD
from pd_zone_canal_glow import in_lamplight, west_lit
from pd_zone_canal_jetty import SHADED, boards
from pd_zone_canal_jetty_hung import ROPE
from pd_zone_canal_limbs import limb, snapped
from pd_zone_canal_things import cane, drawn, net_between

WIDTH, LINE, UNDER = 120, 76, 9
WALK = LINE - 35
SPAN = (32, 96)
ARM = WALK - 31
# where the lamp's flame hangs
LAMP = (68, ARM + 13)
NET = (196, 200, 184)
# what is left of the way on both sides: column, rows over the water, how far the head leans, how thick
STUMPS = [(8, 9, 1, 5), (22, 19, -2, 6)]


def stub():
    chance = np.random.default_rng(29)
    pixels = drawn(WIDTH, LINE + UNDER)
    for x, tall, lean, thick in STUMPS:
        pile(pixels, (x, LINE - tall), (lean, thick), chance)
    for x in (58, 74):
        far_pile(pixels, x)
    # the next boards' beam, one end still pinned, the other in the bed
    limb(pixels, [(88, WALK + 8), (113, LINE + 3)], (5, 4), 12)
    pile(pixels, (43, WALK + 2), (1, 7), chance)
    pile(pixels, (85, ARM - 6), (0, 6), chance)
    weathered(pixels)
    under_boards(pixels)
    boards(pixels, chance, SPAN, WALK, hangs=False)
    net_between(pixels, (47, WALK + 7), (82, WALK + 7), (3, 17), NET, [], 2)
    floats(pixels)
    lamp_arm(pixels)
    for x, top, long in ((40, WALK + 6, 11), (89, WALK + 6, 7), (47, WALK + 5, 5)):
        creeper(pixels, x, top, long, chance)
    west_lit(pixels, 0.24, (0, 0, WIDTH, LINE - 6))
    in_lamplight(pixels, LAMP, 30, 0.34, LINE - 6)
    in_the_flood(pixels, LINE, (27, 63))

    return picture_of(pixels)


def pile(pixels, head, shape, chance):
    (x, top), (lean, thick) = head, shape
    limb(pixels, [(x, LINE + 2), (x + lean, top)], (thick + 1, thick), int(chance.integers(1, 90)))
    if not WALK - 4 < top < WALK + 6:
        snapped(pixels, (x + lean, top), (int(chance.choice((-1, 1))), -int(chance.integers(2, 5))), int(chance.integers(1, 90)))
        pixels[top + 2, x + lean - 2:x + lean + 1, :3] = MOSS[1]


def far_pile(pixels, x):
    for row in range(WALK + 4, LINE - 3):
        for across, tone in enumerate((1, 1, 0, 0)):
            pixels[row, x + across] = (*SHADED[tone], 255)


def under_boards(pixels):
    for down, share in enumerate((0.5, 0.5, 0.58, 0.66, 0.76, 0.86)):
        row = pixels[WALK + 7 + down]
        row[:, :3] = row[:, :3] * share


def floats(pixels):
    """The net's cork floats along its upper edge, and the cord it hangs by."""
    for x in range(48, 82):
        bow = 1 - (2 * (x - 47) / 35 - 1) ** 2
        row = WALK + 7 + round(3 * bow)
        if x % 7 in (0, 1, 2):
            pixels[row:row + 2, x] = (*ROPE[2 if x % 7 == 0 else 1], 255)


def lamp_arm(pixels):
    cane(pixels, [(LAMP[0] - 3, ARM), (88, ARM + 1)], CANE, 2, 7)
    cane(pixels, [(81, ARM + 9), (75, ARM + 2)], CANE, 1, 9)
    for row in range(4):
        pixels[ARM - 1 + row, 82:89] = (*CORD[row % 2], 255)
        pixels[ARM + 2 + row, LAMP[0]] = (*CORD[1 - row % 2], 255)
