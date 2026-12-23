"""The Pole Vaulter struck, thrown and down: his head laid on a turned body, his arms flung out of it."""
import numpy as np

from bm_raider_inks import CLEAR
from bm_raider_layers import moved, stacked
from bm_raider_vaulter import staff
from bm_raider_vaulter_bits import WAIST
from bm_raider_vaulter_feet import loose_leg
from bm_raider_vaulter_heads import BACK, KEY, SHUT, TAILS, TILTED, TOSSED, UP
from bm_raider_vaulter_joints import bent_leg
from bm_raider_vaulter_bodies import fist_at
from bm_raider_vaulter_limbs import bare_arm
from bm_raider_vaulter_parts import SKIN, STAGE
from bm_raider_vaulter_turned import BODIES, coil_on, far_leg, flailing, near_arm, place_turned, turned, unarmed, uncoiled

WAIST_KEY = dict(k='line', c='cloth', a='cloth_shade')


def crowned(face, at, kind):
    """His head and his krama's ends without his body: `at` says where the left top pixels of each are."""
    drawn = dict(back=BACK, tossed=TOSSED, tilted=TILTED, up=UP).get(face, SHUT)

    return stacked(STAGE.painted(TAILS[kind], *at['tails'], KEY), STAGE.painted(drawn, *at['head'], KEY))


def flung(name, degrees, face, at, kind='fall'):
    return stacked(turned(name, degrees), crowned(face, at, kind))


def kicking(name, degrees, reach):
    """His body off his feet without its arms, and its far leg behind it: `reach` is that one's knee, its ankle and how far its toes point up, a
    frame behind the near one."""
    if name == 'hang':
        return stacked(coil_on(name, degrees), far_leg(degrees, reach), uncoiled(degrees))

    body = stacked(coil_on(name, degrees), unarmed(name, degrees))
    if not reach:
        return body

    painted = place_turned(BODIES['hit']['middle'], degrees, ((0, -4), (0, 7), (5, 12), (8, 14), (22, 14), (22, -4)))

    return stacked(loose_leg(None, *reach, near=False), (STAGE.without(body, painted), False))


def thrown(name, degrees, face, at, kind, place, trail, arms, reach=None):
    """Off his feet, one hand still closed on his pole: it trails from there, `trail` its slope, how much of it is before
    his hand, and whether the rest passes `over` him or behind."""
    shoulder, elbow, hand = near_arm(name, degrees, arms[0])
    far = flailing(name, degrees, *arms)[1]
    man = stacked(far, kicking(name, degrees, reach), crowned(face, at, kind))
    slope, ahead, side = trail
    stick = staff(hand, slope, ahead)
    held = stacked(man, stick) if side == 'over' else stacked(stick, man)

    return moved(stacked(held, bare_arm(shoulder, elbow, hand), (fist_at(hand), False)), *place)


def lying_legs(heels):
    """From his hips on the floor to the near heel and the far one."""
    return bent_leg((1, 10), heels[0]), bent_leg((3, 11), heels[1], False)


def landed(degrees, at, kind, place, stick, arms, heels, hem=None):
    """His back on the floor, his arms and his legs still coming after it, and the hem of his vest thrown up to a
    place."""
    near, far = flailing('lying', degrees, *arms)
    near_leg, far_leg_ = lying_legs(heels)
    body = STAGE.cut(unarmed('lying', degrees), STAGE.box(-40, -10, 3, 40))
    layers = [far, far_leg_, body, near_leg, crowned('up', at, kind), near]
    if hem:
        x, y = hem
        flap = STAGE.area((x - 9, y - 6), hem, (x + 1, y - 4), (x - 2, y - 8))
        layers.insert(3, STAGE.cut(np.full_like(body, STAGE.inks.at['blue']), flap))

    return stacked(stick, moved(stacked(*layers), *place))


def still(at, kind, place, stick, heels):
    """Out: flat on his back, his arm beside him."""
    near_leg, far_leg_ = lying_legs(heels)
    body = STAGE.cut(turned('lying', 0), STAGE.box(-40, -10, 1, 40) | STAGE.box(1, -10, 9, 6))

    return stacked(stick, moved(stacked(far_leg_, near_leg, body, crowned('up', at, kind)), *place))


def struck(degrees, along, at, stick, kind, face='back'):
    """Bent back by a blow over still legs, holding on to his pole: `slid` is how far his far fist gives along it, and
    what is `loose` between his two is threads of the painted grip."""
    legs_ = STAGE.cut(turned('hit', 0), STAGE.box(-20, -3, 20, 26))
    whole = stacked(coil_on('hit', degrees), flung('hit', degrees, face, at, kind))
    loose = STAGE.box(*at['loose'])
    chest = STAGE.without(STAGE.cut(whole, STAGE.box(-40, 24, 40, 70)), loose)
    hands = STAGE.cut(turned('hit', degrees), STAGE.box(*at['hands']) & ~loose, SKIN)
    if 'slid' in at:
        far = STAGE.box(16, 33, 30, 46)
        chest = STAGE.without(chest, far)
        hands = stacked(STAGE.without(hands, far), moved(STAGE.cut(hands, far), *at['slid']))

    body = stacked(legs_, (chest, False))
    waist = STAGE.cut(STAGE.painted(WAIST, -4, 29, WAIST_KEY), body != CLEAR)

    return moved(stacked(body, (waist, False), stick, hands), along, 1)
