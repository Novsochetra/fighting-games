"""The Wall Spearman: a long spear low at his hip and a round shield, from stone-spear-walk and -fight."""
import numpy as np

from bc_soldier_board import cut_air
from bc_soldier_cut import masked, shrunk, turned
from bc_soldier_frames import Soldier, board
from bc_soldier_legs import Gait, Leg
from bc_soldier_poses import Pose, filled
from bc_soldier_wall import wall_rows

STEP = 5.5
WALK, FIGHT = 'stone-spear-walk', 'stone-spear-fight'

# the shoulder and the hip that carry lichen in every pose, off that pose's own shoulder and hip
def flakes(shoulder, hip, calf, shield):
    return ((shoulder, 'rust', 'wide'), (hip, 'moss', 'small'), (calf, 'moss', 'long'), (shield, 'rust', 'long'))


POSES = {
    'stance': Pose(WALK, (1480, 170, 1840, 540), 1660, 530, STEP, eye=(1678, 212), crack=(1640, 292),
                   flakes=flakes((1600, 262), (1612, 385), (1578, 470), (1772, 290))),
    'hit': Pose(WALK, (1850, 170, 2210, 540), 2035, 530, STEP, eye=(1960, 202), crack=(1985, 292),
                flakes=flakes((1935, 270), (2000, 385), (1970, 475), (2118, 280))),
    'drawn': Pose(FIGHT, (20, 195, 356, 560), 155, 550, STEP, eye=(206, 232), crack=(168, 312),
                  flakes=flakes((134, 282), (140, 390), (92, 488), (300, 310))),
    'lunge': Pose(FIGHT, (364, 240, 860, 560), 478, 550, STEP, eye=(606, 279), crack=(560, 362),
                  flakes=flakes((556, 312), (510, 415), (424, 500), (662, 372))),
    'after': Pose(FIGHT, (860, 195, 1166, 560), 974, 550, STEP, eye=(1026, 232), crack=(988, 312),
                  flakes=flakes((948, 282), (958, 400), (908, 488), (1112, 310))),
    'bash': Pose(FIGHT, (1200, 210, 1545, 560), 1309, 550, STEP, eye=(1384, 250), crack=(1346, 322),
                 flakes=flakes((1306, 294), (1290, 405), (1236, 500), (1522, 320))),
    'kneel': Pose(FIGHT, (1585, 190, 1822, 560), 1710, 550, STEP, crack=(1700, 372),
                  flakes=flakes((1648, 356), (1652, 460), (1612, 520), (1800, 420))),
}
# standing still, as he is carved: the spear is let down until its head is by his own
REST_SPEAR = 50


def spear_let_down(pixels):
    head = pixels.copy()
    head[206:] = 0
    head[:, 1992:] = 0
    out = pixels.copy()
    out[:206 + REST_SPEAR, 1950:1992][head[:206 + REST_SPEAR, 1950:1992, 3] > 0] = 0
    out[:206, 1950:1986] = 0
    lowered = np.roll(head, REST_SPEAR, axis=0)
    out[lowered[..., 3] > 0] = lowered[lowered[..., 3] > 0]

    return out


POSES['rest'] = Pose(FIGHT, (1930, 110, 2135, 560), 2034, 550, STEP, eye=(2040, 208), crack=(2024, 290),
                     flakes=flakes((1988, 268), (1996, 375), (2004, 480), (2108, 310)), also=spear_let_down)

UPPER = [(1470, 150), (1840, 150), (1840, 400), (1722, 400), (1722, 389),
         (1700, 374), (1688, 380), (1676, 399), (1674, 426),
       (1644, 426), (1644, 404), (1596, 398), (1470, 398)]
NEAR = Leg(WALK, ([(500, 384), (549, 384), (549, 420), (541, 452), (512, 452), (502, 425)], ((524, 392), (526, 445))),
           ([(486, 432), (541, 432), (541, 460), (522, 508), (490, 508)], ((524, 445), (507, 503))),
           ([(486, 500), (552, 500), (552, 532), (486, 532)], (507, 503), 531))
FAR = Leg(WALK, ([(1676, 398), (1692, 382), (1706, 384), (1712, 392), (1722, 405), (1735, 430), (1732, 450),
                  (1690, 450), (1676, 425)], ((1694, 395), (1714, 440))),
          ([(1688, 432), (1732, 432), (1732, 505), (1697, 505)], ((1713, 440), (1714, 501))),
          ([(1694, 498), (1770, 498), (1770, 532), (1694, 532)], (1714, 501), 531))
GAIT = Gait(pace=7, lift=(2, 6, 3), hips=19, aside={'near': -1, 'far': 1}, drop=(1, 2, 1, 0, 1, 2, 1, 0),
            pitch=(8, 0, 0, 0, -20, -34, -14, 6))

ARM = [(583, 317), (612, 318), (645, 326), (690, 321), (862, 321), (862, 352), (720, 357), (684, 356), (674, 350),
       (640, 351), (574, 343)]
SHOULDER = (588, 331)
BEHIND_ARM = [(600, 318), (662, 318), (674, 334), (676, 352), (600, 352)]


def armless(pixels):
    out = pixels.copy()
    out[masked(FIGHT, ARM)[..., 3] > 0] = 0
    dark = filled(BEHIND_ARM, (36, 58, 62))(out)
    chest = filled([(572, 317), (604, 317), (604, 352), (572, 352)], (58, 84, 84))(dark)

    return chest


def arm_grid(degrees, back=0):
    """The striking arm with its spear, turned at the shoulder, `back` cells drawn in."""
    pixels = turned(masked(FIGHT, ARM), degrees, SHOULDER)

    return shrunk(np.roll(pixels, -round(back * STEP), axis=1), (478, 550), STEP)


SPEAR = Soldier(POSES, belt=34, neck=51, legs={'near': NEAR, 'far': FAR}, gait=GAIT, upper=UPPER)


def lunge(degrees, back=0, along=0):
    out = board()
    out.lay(POSES['lunge'].grid(keep=armless), along)
    out.lay(arm_grid(degrees, back), along)

    return out


SHAFT = [(1940, 100), (1990, 100), (1990, 300), (1940, 300)]


def without_spear(pixels):
    """The upper end of his spear leaves no mark in the wall: only he does."""
    out = pixels.copy()
    out[masked(FIGHT, SHAFT)[..., 3] > 0] = 0

    return out


def shape():
    out = board()
    out.lay(POSES['rest'].grid(keep=without_spear))

    return out


def thrust(back=0, streak=False):
    out = lunge(0, back)
    if streak:
        out.smear([(along, up, 6 if along > 40 else 5) for up, first, last in ((44, 24, 58), (36, 18, 50), (41, 71, 80))
                   for along in range(first, last)])

    return out


def swept(degrees, came_from=None):
    """The spear at an angle, with the air it cut since `came_from`."""
    out = lunge(degrees)
    if came_from is not None:
        middle = ((SHOULDER[0] - 478) / STEP, (550 - SHOULDER[1]) / STEP)
        out.smear(cut_air(middle, 50, degrees, came_from))

    return out


def attack():
    posed = SPEAR.posed

    return [posed('stance'), posed('after', -1), posed('drawn', -1), posed('drawn', -2, (1, 1)), thrust(9),
            thrust(streak=True), thrust(1), thrust(4), posed('after'), posed('stance', breath=(0, 1))]


def sweep():
    posed = SPEAR.posed

    return [posed('after', -1), posed('drawn', -1), posed('drawn', -2, (1, 1)), swept(66), swept(40, 78), swept(10, 58),
            swept(-20, 34), swept(-22), posed('after'), posed('stance', breath=(0, 1))]


def block():
    return [SPEAR.posed('bash', -2), SPEAR.posed('bash', -3), SPEAR.posed('bash', -2)]


def kneel():
    return [SPEAR.posed('after', breath=(2, 3)), SPEAR.posed('kneel'), SPEAR.posed('kneel', breath=(0, 1)),
            SPEAR.posed('kneel', breath=(1, 2))]


ROWS = {'idle': SPEAR.idle, 'walk': SPEAR.walk, 'attack': attack, 'hurt': SPEAR.hurt, 'ko': SPEAR.fallen,
        'sweep': sweep, 'block': block, 'kneel': kneel}

ROWS |= wall_rows(SPEAR, SPEAR.posed('kneel'), shape())
