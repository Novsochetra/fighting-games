"""Every frame of the Sawyer, a strip a function."""
from bm_raider_layers import moved
from bm_raider_sawyer import hacked, ready, rising, swung
from bm_raider_sawyer_down import beside, flopped, holding, landed
from bm_raider_sawyer_falls import flung, jolted, straightening, thrown
from bm_raider_sawyer_hacks import dragged, followed
from bm_raider_sawyer_light import hacked_air
from bm_raider_sawyer_raised import heaved
from bm_raider_sawyer_rising import sat_up
from bm_raider_sawyer_sawing import knelt, risen, sawing
from bm_raider_sawyer_walk import stride

# his legs as his back strikes the floor, as his hips spring, and as they fall: near and far, from hip to heel
STRUCK = ((5, 8), (27, 12)), ((6, 12), (23, 22))
SPRUNG = ((5, 7), (27, 7)), ((9, 13), (24, 13))
FALLEN = ((4, 13), (25, 13)), ((5, 16), (27, 17))


def idle():
    return [ready(0, 0, 'rest'), ready(1, 1, 'rest', 21, 1), ready(1, 2, 'down', 20), ready(0, 1, 'down', 21, -1)]


def lowered():
    """The saw low before him, on his way back to his guard from a hack or a blow."""
    return ready(1, 2, 'rest', 14)


def attack():
    """The saw swung up before him and back over his head, held there while he leans away, then let fall: its end draws
    a crescent of light down with it, gone a frame later as the blow runs out of him."""
    return [
        ready(1, 1, 'rest', 25), swung((11, 36), 66, 'down'), heaved('lifted', 0, 0, 101, 'down', 'back'),
        heaved('folded', 3, 1, 130, 'rest', 'ahead'), (hacked(6, 1, -16, 'up'), hacked_air()), followed(),
        dragged(), rising(18, 3, 2, 'down'), lowered(),
    ]


def hurt():
    """Snapped back on his heels, half way forward, over the blow, then up behind the saw."""
    return [jolted(-2), straightening(-1, 0, 6, 2), straightening(0, 6, -8, 0), lowered()]


def ko():
    """Thrown off his feet, the saw trailing from his near hand: as he springs up again these frames come back, so it must
    hang much the same in each. That hand never leaves it. His back strikes first, knees and far arm still up, the saw
    three pixels off the floor before his legs; he springs once as it slaps down flat, the far arm falls away behind him,
    a knee falls, and his head rolls."""
    first = dict(head=(-18, 50), tails=(-21, 44))
    second = dict(head=(-26, 46), tails=(-29, 39))
    third = dict(head=(-31, 39), tails=(-34, 36))
    fourth = dict(head=(-33, 30), tails=(-36, 29))
    landing = dict(head=(-34, 17), tails=(-36, 11))
    sprung = dict(head=(-34, 16), tails=(-36, 10))
    flat = dict(head=(-34, 24), tails=(-36, 14))
    rolled = dict(head=(-35, 23), tails=(-37, 13))

    return [
        jolted(-4),
        thrown(-24, 5, 'back', first, ('leaning', -25, 40), 30), thrown(0, 2, 'back', second, ('falling', -28, 36), 28),
        thrown(22, -2, 'up', third, ('over', -29, 29), 22), thrown(44, -4, 'up', fourth, ('under', -28, 20), 16, 'rest'),
        holding(landed(landing, 'up', ((-10, 13), (-14, 21), 22), 8, STRUCK), 'struck', 8, (5, 5.6), 5, 5, 1.1),
        holding(moved(landed(sprung, 'rest', ((-8, 13), (-7, 15), 24), 0, SPRUNG), 0, 2), 'sprung', 10, (4, 2.6), 2, 4.5, 1.3),
        beside(moved(flopped(flat, 'up', FALLEN), 0, -8), (17, 2), 0),
        beside(moved(flung('lying', 0, 'up', rolled, 'down'), 0, -8), (17, 2), 0),
    ]


def cutting():
    """Down on one knee and the blade set, then the stroke, a loop of four: lean in, reach, lean out, draw."""
    return [
        risen(-6, 'up'), knelt(0, (3, 25), -23, 'rest'),
        sawing(1, 1, (7, 20.5), 'up', 0, 0), sawing(4, 3, (14, 16), 'rest', 1, 1, 'ahead'),
        sawing(-1, 1, (1, 21.5), 'down', 1, 0, 'ahead'), sawing(-3, 0, (-4, 23.5), 'rest', -1, 0),
        knelt(1, (1, 26), -10, 'down'), risen(6, 'down'),
    ]


def rise():
    """Up off his back by way of one hand and one knee, then the crouch he saws from."""
    return [sat_up(), risen(-6, 'up')]


STRIPS = dict(idle=idle, walk=stride, attack=attack, hurt=hurt, ko=ko, saw=cutting, rise=rise)
