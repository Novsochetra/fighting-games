"""Every frame of the Thorn Bearer, a strip a function."""
from bm_raider_hurdle import lean
from bm_raider_layers import moved
from bm_raider_thornman import braced, drawn, rocked, shoved
from bm_raider_thornman_falls import bereft, buried, flung, held, landed, let_go
from bm_raider_thornman_heads import BARED, CLENCHED, SET
from bm_raider_thornman_heads_back import BACK, OUT, TILTED, UP, WINCED
from bm_raider_thornman_light import hanging, left_behind
from bm_raider_thornman_rising import kneeling, pushing
from bm_raider_thornman_walk import walk

EASED = lean(1, 14)
TIPPED = lean(1, 7)
HALF = lean(1, 6)
ROCKED = lean(1, 3)
SLUNG = lean(4, 5)
THROWN = lean(5, 3)
FLATTER = lean(7, 2)
LYING = lean(4, 1)
LEVEL = lean(8, 1)
FLAT = lean(1, 0)


def idle():
    """He leans on the hurdle and eases off it: its top, his kilt's hem, his club and his krama's ends a frame later."""
    return [
        braced(0, 0, 'rest'), braced(1, 1, 'rest', late=(1, 1, 0)), braced(1, 2, 'under', rock=1, late=(1, 0, 1)),
        braced(0, 1, 'under', rock=1, late=(0, -1, 1)),
    ]


def behind():
    """Low behind it, where he starts from and comes back to: one frame, kept once on the packed sheet."""
    return braced(1, 1, 'rest', -1)


def hauled():
    """The hurdle against his chest, his front foot on its way back."""
    return drawn(4, 5, 'rest', -8, TIPPED, back=8, bow=2, shy=1, front=((1, 13), (-2, 8), 12))


def attack():
    """The hurdle hauled in on to his chest and tipped back as he sits over his hind foot: his front one stays, is
    lifted and set down nearer. Held there low, his cheek to the canes, then thrown out top first with all his
    weight, his teeth bared: streaks of light dart on from between the thorns for the one frame that strikes, and the
    dust his hind foot kicks up hangs a frame longer."""
    return [
        behind(), drawn(1, 1, 'out', -3, back=2),
        drawn(3, 3, 'out', -5, EASED, back=5, bow=1, shy=1, front=((4, 12), (4, 5), 'flat')),
        hauled(),
        drawn(7, 9, 'under', -9, TIPPED, SET, back=10, bow=3, front=((-1, 11), (-3, 5), 'flat')),
        (shoved(4, 1, -EASED, 'out', BARED, 6, drive=2, pushes=True), left_behind()),
        (shoved(6, 0, 0, 'rest', SET, 4, 1), hanging()),
        drawn(0, 0, 'under', 1, back=-3, front=((9, 13), (7, 5), 'flat')), behind(),
    ]


def hurt():
    """The blow drives the hurdle on to him and him over his heel at once; then he comes back behind it."""
    return [
        rocked(-7, ROCKED, -4), rocked(-5, HALF, -5, 8, WINCED, (-19, 57), 2),
        drawn(1, 1, 'rest', -3, TIPPED, CLENCHED, shy=3, back=2), behind(),
    ]


def ko():
    """Off his feet and on to his back, the hurdle left standing where he stood: his head goes back a step a frame.
    His back strikes first, his knees and an arm still up; his hips spring once, the arm and a knee fall, and his eyes
    shut as he lies."""
    return [
        bereft(), moved(flung(-26, BACK, (-15, 49)), 0, 5),
        moved(flung(0, BACK, (-25, 44)), 0, 5),
        moved(flung(24, TILTED, (-29, 40), ((-18, 31), (-14, 27))), 0, -2),
        moved(flung(46, UP, (-31, 34), ((-17, 26), (-13, 24))), 0, 0),
        landed(6, 3, UP, (-41, 20), ((4, 12), (12, 18), (19, 11), 45), ((6, 16), (13, 25), (22, 22), 80), ((-16, 32), (-9, 40), -45)),
        landed(0, 5, UP, (-41, 17), ((4, 13), (12, 17), (21, 10), 60), ((6, 17), (14, 23), (23, 18), 80), ((-9, 31), (1, 36), -45), (12, 31)),
        landed(0, 2, OUT, (-41, 15), ((4, 9), (13, 12), (21, 5), 60), ((6, 14), (15, 19), (24, 13), 85), -41),
        landed(0, 2, OUT, (-42, 14), ((4, 9), (13, 9), (21, 4), 60), ((6, 14), (15, 17), (24, 10), 80), -50),
    ]


def fall():
    """The same fall with the hurdle in his arms: it comes down on his chest, springs once as he lies flat, and settles a
    frame after him, across his chest and his knees. His hand slides off the rope, and lies beside him at the end."""
    return [
        rocked(-3, ROCKED), moved(held(26, BACK, (-36, 49), None, SLUNG, (-5, 39), (-10, 25)), 0, 5),
        moved(held(40, TILTED, (-37, 46), ((-25, 38), (-20, 36)), THROWN, (-7, 34), (-12, 21)), 0, 4),
        moved(held(62, UP, (-40, 34), ((-27, 29), (-24, 27)), FLATTER, (-10, 29), (-12, 15)), 0, 2),
        moved(held(70, UP, (-40, 30), ((-27, 25), (-24, 24)), LYING, (-10, 25), (-12, 11)), 0, 2),
        buried(8, 3, (29, 10), LYING, (UP, 1, ((4, 12), (13, 14), (21, 6), 60), ((6, 16), (15, 18), (25, 12), 80))),
        buried(0, 3, (30, 16), LEVEL, (UP, -3, ((4, 11), (13, 14), (22, 7), 60), ((6, 15), (15, 18), (25, 12), 85))),
        buried(0, 2, (32, 12), LEVEL, (OUT, -4, ((4, 9), (13, 11), (21, 5), 60), ((6, 14), (15, 16), (24, 10), 85)), (3, -4)),
        let_go(2, (33, 15), FLAT, (OUT, -5, ((4, 9), (13, 9), (21, 4), 60), ((6, 14), (15, 15), (24, 9), 80))),
    ]


def rise():
    """The hurdle heaved up off him in three: on one knee under it, pushing, then low behind it as before a shove."""
    return [kneeling(), pushing(), hauled()]


STRIPS = dict(idle=idle, walk=walk, attack=attack, hurt=hurt, ko=ko, fall=fall, rise=rise)
