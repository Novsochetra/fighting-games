"""The Sawyer struck and thrown: back on his heels, then off his feet."""
from bm_raider_layers import moved, stacked, swapped
from bm_raider_limbs import limb
from bm_raider_saw import saw
from bm_raider_sawyer_bodies import fleshed, upright
from bm_raider_sawyer_heads import BACK, CLENCHED, KEY, TAILS, UP
from bm_raider_sawyer_hats import slung
from bm_raider_sawyer_joints import SHADED, far_fist, fist, gripping, on_saw, reaching
from bm_raider_sawyer_parts import STAGE, hat, head, scarf
from bm_raider_sawyer_turned import grip_of, hung, shining, turned


def bent_legs():
    return STAGE.cut(turned('hit', 0), STAGE.box(-20, -2, 20, 21))


def jolted(along):
    """The blow itself: his head snapped back, his chest thrown over his heels, one hand off the saw."""
    chest = moved(STAGE.leaning(upright(), 26, 40, -4), -1, -4)
    hold = (5, 25)
    far = swapped(fleshed(hung('thrown_far', 12, (0, 33))), STAGE.inks, SHADED)
    neck = limb(STAGE, ((-6, 41), (-5, 34)), (3.2, 3.4), ('skin_mid', 'skin_shade', 'skin_shade'))

    return moved(
        stacked(
            hat(-4, -9), bent_legs(), far, (chest, False), saw(STAGE, hold, 14, 9, 6), (neck, False), scarf(-4, -9),
            STAGE.painted(TAILS['up'], -16, 42, KEY), (STAGE.painted(BACK, -13, 48, KEY), False), gripping((-9, 31), hold),
        ),
        along, 0,
    )


def straightening(along, lean, degrees, lag):
    """Coming forward again behind the saw, both hands on it, the hat on his back `lag` pixels behind him."""
    chest = moved(STAGE.leaning(upright(), 26, 40, lean), 0, -4)
    hold = (6, 23)
    far = on_saw(hold, degrees, 6)

    return moved(
        stacked(
            hat(lean - lag, -8), bent_legs(), reaching((3 + lean, 32), far, far=True), (chest, False),
            saw(STAGE, hold, degrees, 11, 6), far_fist(far), scarf(1 + lean, -10, 'back'), gripping((-5 + lean, 31), hold),
            head(2 + lean, -10, CLENCHED, 'down'),
        ),
        along, 0,
    )


def flung(name, degrees, face, at, kind='up'):
    """A body off its feet, its empty hands reaching: `at` says where its head's left top pixel is."""
    ends = STAGE.painted(TAILS[kind], *at['tails'], KEY)

    return stacked(shining(name, degrees), ends, STAGE.painted(BACK if face == 'back' else UP, *at['head'], KEY))


def thrown(degrees, rise, face, at, straw, tilt, kind='up'):
    """Off his feet, the hat `straw` on his back and the saw trailing from the one hand still closed on it."""
    hand = grip_of(degrees)

    return moved(
        stacked(slung(*straw), saw(STAGE, hand, tilt, 7, 4), flung('thrown', degrees, face, at, kind), (fist(hand), False)), 0, rise,
    )
