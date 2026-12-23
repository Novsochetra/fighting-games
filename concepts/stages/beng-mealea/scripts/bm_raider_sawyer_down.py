"""The Sawyer on the floor: his back strikes first, then the rest of him comes down round it."""
from bm_raider_layers import moved, stacked, swapped
from bm_raider_limbs import limb
from bm_raider_saw import saw, spun
from bm_raider_sawyer_bodies import fleshed
from bm_raider_sawyer_heads import KEY, TAILS, UP
from bm_raider_sawyer_joints import SHADED, fist, leg
from bm_raider_sawyer_parts import SKIN, STAGE
from bm_raider_sawyer_turned import hung, legless, shining

# where the painter laid his near arm along him, and the side of the vest it hides
NEAR = (-18, 8), (-18, 14), (-12, 18), (-6, 15), (4, 12), (9, 10), (9, 5), (-6, 5)
SIDE = '''
....uuuuuuuu......
.kduuuuuuuuuk.....
.kdduuuuuuuuuun...
.nduuuuuuuuuunnnk.
.nnuuuuuuuuunnnnk.
..nnnuuuuunnnnnnk.
....nnnnnnnnnnnk..
'''
# his hat crushed flat under his shoulders
CRUSHED = '''
...tllllltt.......
.tlllrrllllllttt..
tllllrrrlllltttttt
.ttlllrrtttttttbb.
...bbbbbbbbbbbb...
'''
# his near arm beside him from the shoulder to the wrist, shaped as it lies at last: its elbow struck on the floor with
# the saw's weight still up on the forearm, then the hand down and his shoulder sprung up
ARMS = dict(
    struck='''
...mooood.............
..doollooo............
..moooooooo.........oo
..mooooooooo......looo
...moomooooolo..llooom
...mmmoooomoooollooom.
....ddmoommoooooooom..
......dmmmmooooooom...
.........dddmmmmmd....
''',
    sprung='''
...mooood.............
..doollooo............
..moooooooo...........
..mooooooooo..........
...moomooooolo........
...mmmoooomooolo......
....ddmoommoooolloo...
......dmmmmooooooooo..
.........ddmmmoooooooo
............ddmmmooooo
...............ddmmmmm
''',
)


def crown(at, kind):
    """His head on its back, out cold, and the ends of his krama."""
    return stacked(STAGE.painted(TAILS[kind], *at['tails'], KEY), STAGE.painted(UP, *at['head'], KEY))


def hips():
    """What his apron and his arm hid of them, for his legs to go out from."""
    return limb(STAGE, ((-4, 13), (3, 13), (8, 14)), (4.6, 4.8, 4.2), ('breech_light', 'breech_light', 'breech'))


def far_flung(shoulder, elbow, degrees):
    """His far arm, bent: the forearm and its open hand so many degrees on from where the picture has them."""
    upper = limb(STAGE, (shoulder, elbow), (2.8, 2.2), ('skin_mid', 'skin_mid', 'skin_shade'))
    fore = fleshed(hung('far_fore', degrees, elbow))

    return stacked(upper, (swapped(fore, STAGE.inks, SHADED), False))


def trunk():
    """The painter's own as he lies, scarf, bib, belt and chisels, without head, hat, legs and near arm."""
    lying = STAGE.without(legless(shining('lying', 0), 0), STAGE.area(*NEAR), STAGE.box(-30, 0, -18, 17))

    return moved(stacked(STAGE.painted(SIDE, -18, 18, KEY | dict(u='rust')), (lying, False)), 0, -8)


def landed(at, kind, far, skirt, legs):
    """His back on the floor and the rest of him still in the air: how the `far` arm bends, his apron folded over his hip,
    `skirt` degrees up, `legs`, near and far, from hip to heel. His near arm and what it holds go over him."""
    seat = limb(STAGE, ((-2, 7), (4, 7.5), (8, 9.5)), (4.6, 5, 4.4), ('breech_light', 'breech_light', 'breech'))

    return stacked(
        STAGE.painted(CRUSHED, -29, 5, KEY), leg(*legs[1], True), (seat, False), far_flung(*far), (trunk(), False),
        leg(*legs[0]), hung('skirt', skirt, (2, 9)), crown(at, kind),
    )


def flopped(at, kind, legs):
    """Down flat, his near arm on the floor beside him, his knees not yet."""
    lying = shining('lying', 0)
    near = fleshed(STAGE.cut(lying, STAGE.area(*NEAR)))

    return stacked(
        leg(*legs[1], True), hips(), (legless(lying, 0), False), leg(*legs[0]), hung('skirt', 0, (2, 17)), crown(at, kind),
        (near, False),
    )


def beside(man, middle, degrees):
    """The saw on the floor in front of him, its stick under his open hand, his hat flat under his neck."""
    hand = STAGE.cut(man, STAGE.box(-10, -4, 10, 5), SKIN)
    hat = STAGE.cut(STAGE.painted(CRUSHED, -29, 5, KEY), STAGE.box(-30, 0, -19, 5))

    return stacked(man, (hat, False), spun(STAGE, middle, degrees, 1.5), (hand, False))


def holding(man, arm, high, hold, degrees, reach, flat):
    """His near arm along the floor in front of him, from a shoulder `high` up, its fist still closed on the saw."""
    return stacked(
        man, STAGE.painted(ARMS[arm], -19, high, KEY), saw(STAGE, hold, degrees, reach, 3, flat), (fist(hold), False),
    )
