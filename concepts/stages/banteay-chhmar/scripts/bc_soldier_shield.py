"""The Wall Shieldman: a slab of a shield as tall as he is and a round-headed mace, from
stone-shield-walk and -fight. The crack with the light in it runs over his shield."""

from bc_soldier_board import cut_air
from bc_soldier_cut import masked, shrunk, turned
from bc_soldier_frames import Soldier, board
from bc_soldier_legs import Gait, Leg
from bc_soldier_poses import Pose
from bc_soldier_wall import wall_rows

WALK, FIGHT = 'stone-shield-walk', 'stone-shield-fight'
SMALL, LARGE = 6.28, 6.87


def flakes(shoulder, kilt, slab):
    """`slab` the middle of his shield, which has its lichen low down and its moss near the top."""
    return ((shoulder, 'rust', 'wide'), (kilt, 'moss', 'small'), ((slab[0] - 12, slab[1] + 88), 'rust', 'wide'),
            ((slab[0] + 16, slab[1] - 92), 'moss', 'long'), ((slab[0] - 14, slab[1] + 40), 'moss', 'small'))


def pose(name, box, at, eye, shoulder, slab, floor=None):
    walk = name == WALK
    kilt = (shoulder[0] + 12, shoulder[1] + (125 if walk else 140))

    return Pose(name, box, at, floor or (546 if walk else 580), SMALL if walk else LARGE, eye=eye,
                crack=slab, flakes=flakes(shoulder, kilt, slab), over='slab')


POSES = {
    'stance': pose(WALK, (20, 160, 340, 556), 140, (150, 215), (92, 268), (208, 330)),
    'crouch': pose(WALK, (1466, 240, 1752, 541), 1605, (1642, 310), (1566, 352), (1696, 420), floor=541),
    'hit': pose(WALK, (1800, 195, 2145, 556), 1971, (1944, 250), (1914, 312), (2036, 370)),
    'raise': pose(FIGHT, (38, 85, 330, 590), 171, (206, 216), (164, 275), (274, 345)),
    'strike': pose(FIGHT, (365, 160, 690, 590), 497, (552, 216), (470, 278), (634, 400)),
    'after': pose(FIGHT, (730, 160, 1050, 590), 863, (870, 216), (800, 282), (930, 400)),
    'charge': pose(FIGHT, (1040, 175, 1406, 590), 1166, (1304, 268), (1212, 302), (1352, 380)),
    'kneel': Pose(FIGHT, (1464, 165, 1806, 590), 1600, 580, LARGE,
                  flakes=(((1664, 210), 'rust', 'wide'), ((1560, 214), 'moss', 'small'), ((1616, 356), 'rust', 'small'))),
    'rest': pose(FIGHT, (1846, 160, 2142, 590), 1950, (1958, 216), (1888, 278), (2012, 345)),
}

LEG = (([(76, 384), (136, 384), (136, 420), (118, 462), (76, 462), (74, 420)], ((108, 392), (96, 452))),
       ([(50, 462), (76, 446), (116, 446), (112, 470), (96, 498), (76, 516), (40, 516), (46, 480)], ((92, 456), (56, 514))))
NEAR = Leg(WALK, *LEG, ([(20, 510), (84, 510), (84, 548), (20, 548)], (50, 514), 546))
FAR = Leg(WALK, *LEG, ([(168, 506), (256, 506), (256, 548), (168, 548)], (188, 514), 546))
GAIT = Gait(pace=5, lift=(2, 4, 2), hips=18, aside={'near': -1, 'far': 3}, drop=(1, 1, 1, 0, 1, 1, 1, 0),
            pitch=(6, 0, 0, 0, -16, -28, -10, 4))
UPPER = [(0, 0), (345, 0), (345, 380), (256, 380), (256, 495), (170, 495), (166, 418), (140, 418), (136, 404), (0, 404)]
SHIELD = Soldier(POSES, belt=30, neck=46, legs={'near': NEAR, 'far': FAR}, gait=GAIT, upper=UPPER, still=4)

ARM = [(38, 85), (165, 85), (165, 160), (134, 240), (150, 246), (170, 268), (152, 296), (126, 300), (38, 300)]
SHOULDER = (150, 272)
MACE_REACH = 31


def armless(pixels):
    out = pixels.copy()
    out[masked(FIGHT, ARM)[..., 3] > 0] = 0

    return out


def swung(degrees, came_from=None):
    """The raised arm on its way over his shield."""
    raised = POSES['raise']
    out = board()
    out.lay(raised.grid(keep=armless))
    out.lay(shrunk(turned(masked(FIGHT, ARM), degrees, SHOULDER), (raised.at, raised.floor), LARGE))
    if came_from is not None:
        middle = ((SHOULDER[0] - raised.at) / LARGE, (raised.floor - SHOULDER[1]) / LARGE)
        out.smear(cut_air(middle, MACE_REACH, 96 + degrees, 96 + came_from))

    return out


def struck():
    out = SHIELD.posed('strike')
    out.smear(cut_air((0, 44), 34, 8, 62))

    return out


def attack():
    posed = SHIELD.posed

    return [posed('stance'), posed('after', -1), posed('raise', -1), posed('raise', -2, (1, 1)), swung(-50, 0), struck(),
            posed('strike', breath=(1, 1)), posed('after'), posed('after', breath=(1, 1)), posed('stance')]


def shove():
    posed = SHIELD.posed

    return [posed('stance', breath=(1, 1)), posed('crouch', -1), posed('crouch', -2), posed('charge', 2), posed('charge', 3),
            posed('charge', 1), posed('after'), posed('stance')]


def block():
    return [SHIELD.posed('crouch'), SHIELD.posed('crouch', -1), SHIELD.posed('crouch')]


def kneel():
    return [SHIELD.posed('crouch'), SHIELD.posed('kneel'), SHIELD.posed('kneel'), SHIELD.posed('kneel')]


ROWS = {'idle': SHIELD.idle, 'walk': SHIELD.walk, 'attack': attack, 'hurt': SHIELD.hurt, 'ko': SHIELD.fallen,
        'shove': shove, 'block': block, 'kneel': kneel}

ROWS |= wall_rows(SHIELD, SHIELD.posed('crouch'))
