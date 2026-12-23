"""Every frame of the Pole Vaulter, a strip a function. Upward is a rise: a head that lowers by two after a
chest that lowers by one is a breath let out."""
from bm_raider_vaulter import GUARD, footed, leaving, levelled, lunge, ready, run, slope, staff, thrusting
from bm_raider_vaulter_bodies import squat, stepping_back, stepping_off, tucked
from bm_raider_vaulter_coiled import coiled
from bm_raider_vaulter_falls import landed, still, struck, thrown
from bm_raider_vaulter_rising import rolled_up
from bm_raider_vaulter_springs import sprung
from bm_raider_vaulter_vaults import lifted, over, reaching_down, swinging_down, swung_up, trailing

HIT = dict(head=(-13, 57), tails=(-17, 49), hands=(14, 28, 21, 44), loose=(16, 33, 20, 37))
BENT = dict(head=(-16, 55), tails=(-20, 47), hands=(13, 29, 21, 46), loose=(13, 35, 19, 38))
HALF = dict(head=(-6, 55), tails=(-11, 52), hands=(14, 25, 26, 46), slid=(-3, 0), loose=(15, 31, 27, 33))
FLUNG = dict(head=(-23, 51), tails=(-27, 43))
CURLED = dict(head=(-21, 57), tails=(-25, 48))
TUMBLED = dict(head=(-28, 51), tails=(-32, 42))
DROPPED = dict(head=(-27, 44), tails=(-31, 47))
LANDING = dict(head=(-37, 15), tails=(-41, 14))
LOWERED = dict(head=(-35, 18), tails=(-37, 9))
FLAT = dict(head=(-35, 18), tails=(-37, 9))
SETTLED = dict(head=(-35, 17), tails=(-38, 9))

# as he is flung and lands, a frame each: his near arm and his far one, elbow and hand told from the shoulder
ARMS = (
    (((6, -3), (13, 1)), ((6, 4), (13, 8))), (((7, 2), (13, 9)), ((3, 8), (6, 16))),
    (((8, 2), (15, 6)), ((6, 7), (11, 15))), (((7, 3.5), (13, 8.5)), ((4, 7.5), (7, 16))),
    (((1, 8), (3, 15)), ((-4, 8), (-6, 16))), (((3, 8), (8, 15)), ((0, 8), (-2, 15))),
    (((7, 4), (15, 6)), ((3, 7), (7, 13))), (((7, -4), (15, -4)), ((6, 3), (13, 0))),
)
# his far leg in the air, a frame behind the near one: knee, ankle, and how many degrees up its toes point
KICKS = (
    ((13, 21), (21, 9), 24), ((14, 34), (24, 23), 38), ((15, 38), (27.5, 31.5), 66), ((14, 43), (27, 39.5), 80),
)
# his near heel and his far one from when his back strikes the floor
HEELS = ((18, 15), (21, 20)), ((23, 11), (24, 16)), ((22, 10), (25, 12)), ((24, 9), (25, 12))


def idle():
    """The pole keeps still, its end on the floor between his feet: he breathes, and his fists ride on it."""
    return [ready(0, 0, 'hang'), ready(1, 1, 'hang'), ready(1, 2, 'sway'), ready(0, 1, 'sway')]


def walk():
    """Down on one foot, over it, off it and through the air, then the same on the other. The foot on the floor goes
    back by what the floor does at his speed, his arms and the pole swing against his near leg, and what hangs on
    him is low after he lands and high as he flies."""
    down, level, up = slope(3, 8), slope(2, 5), slope(3, 7)

    return [
        run('reach', 'front', 0, 'stream', down, -2, 0, 'level', -2), run('under', 'front', -2, 'hang', level, -1, -1, 'low', -1, 1),
        run('push', 'hind', 0, 'sway', up, 1, 0, 'level', 1), run('flight', 'hind', 2, 'lift', up, 2, 1, 'high'),
        run('reach', 'hind', 0, 'stream', up, 2, 0, 'level', -2), run('under', 'hind', -2, 'hang', level, 1, -1, 'low', -1, 1),
        run('push', 'front', 0, 'sway', down, -1, 0, 'level', 1), run('flight', 'front', 2, 'lift', down, -2, 1, 'high'),
    ]


def sunk():
    """Out of his guard into the jab and back: he sinks behind the pole, one frame, kept once on the packed sheet."""
    return ready(2, 3, 'sway')


def attack():
    """The pole tips and swings down level as he sits back over his hind leg, the front one stretched out on its heel.
    From there all of him goes ahead behind the jab, and he comes back half way before he rises. His hind foot stays where
    it stands on guard."""
    return [
        sunk(), levelled(stepping_off(), slope(2, 5), 60, 3, -2, 'lift'),
        coiled('sinking', 'lift'), coiled('drawn', 'stream'),
        thrusting(44, -1, 'stream'), lunge(42, 0, 'lift', 1), leaving(46, 6, 0, 'hang', degrees=slope(1, 28)),
        levelled(stepping_back(), slope(2, 5), 66, 4, -3, 'hang'), sunk(),
    ]


def hurt():
    """The blow bends him back over his heels, half up again, and then behind his pole."""
    return [
        struck(0, -1, HIT, footed((18, 35), slope(9, 4)), 'stream'),
        struck(8, -1, BENT, footed((17, 38), slope(7, 3), 1), 'fall'),
        struck(-14, 0, HALF, footed((18, 32), slope(2, 1)), 'sway', 'level'), ready(1, 2, 'sway'),
    ]


def ko():
    """Flung off his feet, his pole trailing from one hand: as he springs up again the frames of his fall come back, so
    it must hang much the same in each. His back strikes first, arms and knees still up; his hips and the pole spring
    once, an arm flops out and a knee falls, and he lies."""
    lie = staff((0, 3), 0, 58)

    return [
        thrown('hit', 8, 'back', BENT, 'stream', (-2, 3), (slope(5, 2), 74, 'over'), ARMS[0]),
        thrown('hit', 26, 'back', FLUNG, 'stream', (0, 5), (slope(1, 1), 82, 'over'), ARMS[1], KICKS[0]),
        thrown('hang', 52, 'tossed', CURLED, 'lift', (0, -8), (slope(3, 7), 74, 'behind'), ARMS[2], KICKS[1]),
        thrown('hang', 78, 'tilted', TUMBLED, 'lift', (0, -10), (slope(2, 7), 74, 'behind'), ARMS[3], KICKS[2]),
        thrown('hang', 98, 'up', DROPPED, 'lift', (2, -15), (slope(1, 5), 76, 'behind'), ARMS[4], KICKS[3]),
        landed(4, LANDING, 'lift', (0, -3), staff((0, 3), slope(1, 37), 58), ARMS[5], HEELS[0]),
        landed(0, LOWERED, 'fall', (0, -2), staff((0, 4), 0, 58), ARMS[6], HEELS[1], (4, 21)),
        landed(0, FLAT, 'fall', (0, -4), lie, ARMS[7], HEELS[2]), still(SETTLED, 'fall', (0, -4), lie, HEELS[3]),
    ]


def rested():
    """Low behind his pole, its foot on the floor before his feet, on his way back into his guard."""
    return ready(2, 3, 'sway', slope(8, 7), -8, 5)


def vault():
    """Its foot planted, the pole flings him off his toes, bows under his weight and goes over with him: his legs swing
    up ahead of him till he is level on his back, he folds them in under him past the top, and it is drawn after him and
    bows over his head as he lands. As he rises its foot comes down ahead of him. Its foot is where the road has it at
    the middle tick of each frame, for a hop of 92."""
    tilting = dict(head=(-10, 4), hands=(8, 38, 18, 56))

    return [
        run('reach', 'front', 0, 'stream', -slope(1, 4)), ready(3, 4, 'lift', 180 - GUARD, 35, 5),
        sprung('flung', 'stream'), sprung('folded', 'fall'),
        swung_up(24, (17, 37), (2.6, -50), 'stream', tilting, (((-1, 32), (17, 20)), ((2, 33), (20, 27)))),
        over('rising', (12.5, 29.5), (-13.6, -67.5), 'fall'), over('tipping', (2, 19), (-29.8, -79), 'fall'),
        over('level', (-3.5, 18.5), (-46, -85.5), 'stream'), trailing('falling', (-17, 30.7), 45, 8, 'lift'),
        trailing('folding', (-18, 38), slope(2, 5), 54, 'lift'), swinging_down(6, 18),
        lifted(squat(), 0, 'lift', 0, (-6, -6)), lifted(squat(), 1, 'hang', slope(1, 6), (3, 3)),
        rested(),
    ]


def hop():
    return [lifted(tucked(), 9, 'stream', slope(1, 18)), reaching_down()]


def rise():
    """Up off his back by way of one hand and one knee, then behind his pole as he comes out of a vault."""
    return [rolled_up(), rested()]


STRIPS = dict(idle=idle, walk=walk, attack=attack, hurt=hurt, ko=ko, vault=vault, hop=hop, rise=rise)
