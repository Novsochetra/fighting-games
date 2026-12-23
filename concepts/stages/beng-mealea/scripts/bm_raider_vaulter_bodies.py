"""The Pole Vaulter's other bodies: each of his pictures without its pole and its head, both of which
are drawn again. A body is `(rest, hands)`: the pole goes between the two."""
import numpy as np

from bm_raider_inks import CLEAR
from bm_raider_layers import moved, rounded, stacked, swapped
from bm_raider_limbs import limb
from bm_raider_vaulter_bits import TOES_UP
from bm_raider_vaulter_heads import KEY
from bm_raider_vaulter_joints import bent_leg
from bm_raider_vaulter_limbs import creased, in_shade, leg, lit_edge
from bm_raider_vaulter_parts import SKIN, STAGE, TURNS, head, pose, shaded_leg, tails
from bm_raider_vaulter_turned import far_leg

# what goes (the painted pole, his head and his krama's ends), his hands, and how far his head
# stands from the running one's
BODIES = dict(
    stance=dict(
        gone=[(17, -4, 40, 80), (5, 45, 16, 60), (8, 42, 16, 60), (-3, 45, 5, 54)],
        hands=[(16, 40, 20, 44), (16, 29, 20, 33)], head=(1, -2),
    ),
    drawn=dict(
        gone=[(-60, 17, -8, 22), (10, 18, 12, 21), (12, 36, 26, 50), (15, 34, 26, 50), (4, 38, 12, 48)],
        hands=[(-7, 18, -3, 21), (5, 18, 9, 21)], head=(9, -10),
    ),
    lunge=dict(
        gone=[(35, 20, 80, 34), (15, 32, 28, 48), (6, 35, 15, 44)],
        hands=[(29, 25, 34, 29)], head=(11, -12),
    ),
    hang=dict(
        gone=[(14, -4, 40, 39), (17, 38, 40, 66), (9, -4, 14, 24), (3, -4, 9, 14), (6, 49, 20, 66), (-3, 50, 6, 60)],
        hands=[(14, 32, 18, 37), (17, 40, 21, 44)], head=(2, 3),
    ),
    landed=dict(
        gone=[(-40, 41, 60, 48), (2, 30, 13, 40), (6, 26, 11, 40)],
        hands=[(-6, 40, -1, 44), (16, 40, 20, 44)], head=(0, -17),
    ),
    over=dict(
        gone=[(-40, -60, -24, -2), (-16, 11, -7, 24), (-25, 11, -17, 24)],
        hands=[(-28, -3, -24, 3)], head=(-20, -36),
    ),
)


def body(name):
    """A pose without pole and head, and its hands: `(rest, hands)`."""
    table = BODIES[name]
    layer = pose(name)
    hands = STAGE.empty()
    for place in table['hands']:
        hands = stacked(hands, STAGE.cut(layer, STAGE.box(*place), SKIN))

    rest = STAGE.without(layer, *(STAGE.box(*place) for place in table['gone']))

    return rounded(rest, STAGE.inks, TURNS), hands


def lunging(name):
    """A body in one of the two lunges: its front leg is the far one, in the shade of the hind one and set off from it."""
    rest, hands = body(name)
    front = STAGE.area((6, 16), (12, 16), (12, 20), (30, 20), (30, -3), (8, -3), (8, 10), (6, 10))
    rest = shaded_leg(rest, front, True, False)
    rest[STAGE.stroke((6, 16), (6, 11)) & (rest != CLEAR)] = STAGE.inks.at['line']

    return rest, hands


def jabbing():
    """His body with both arms out along the pole, back to front: the far arm, his chest, the near arm, its fist."""
    rest, fist = lunging('lunge')
    out = STAGE.box(8, 26, 40, 31)
    arm = STAGE.cut(rest, out & ~STAGE.box(12, 26, 40, 26), (*SKIN, 'white', 'wrap_shade'))
    chest = swapped(rest, STAGE.inks, dict.fromkeys((*SKIN, 'line'), 'blue_dark'), STAGE.box(8, 26, 13, 30))
    chest = STAGE.without(chest, out & ~STAGE.box(8, 26, 13, 31))
    wrist = limb(STAGE, ((17, 26.2), (19.5, 27.4)), (1.9, 1.7), ('white', 'white', 'wrap_shade'))
    forearm = limb(STAGE, ((11, 18), (16.5, 25)), (2.4, 2.1), ('skin_mid', 'skin_shade', 'skin_shade'))
    far = stacked(forearm, (wrist, False), in_shade(moved(fist, -9, -1)))

    return far, chest, moved(arm, 1, 1), moved(fist, 1, 1)


def headed(name, kind, along=0, up=0):
    """The head of a pose and the ends of its krama."""
    x, y = BODIES[name]['head']

    return stacked(tails(kind, x + along, y + up), head(x + along, y + up))


def standing():
    """His ready stance in two: `(legs, chest, hands)`, both soles on the floor."""
    rest, hands = body('stance')
    legs = STAGE.longer(STAGE.cut(rest, STAGE.box(-20, -4, 16, 26)), STAGE.box(4, -4, 16, 9), 6, 1)
    chest = STAGE.cut(rest, STAGE.box(-20, 26, 16, 60))

    legs = in_shade(legs, STAGE.box(3, -4, 18, 14))

    return moved(legs, 0, 1), moved(chest, 0, 1), moved(hands, 0, 1)


def fist_at(hand):
    """A fist closed round his pole, its middle at `hand`."""
    return moved(STAGE.cut(standing()[2], STAGE.box(10, 26, 24, 37)), round(hand[0]) - 18, round(hand[1]) - 32)


def hind_leg():
    """His weight on it, its foot where he stood on guard."""
    folds = ((-3, 21), (1, 18)), ((-1, 16), (3, 14)), ((3, 20), (5, 17))

    return creased(leg((1, 24), (3, 14), (-12, 4)), 'cloth_shade', *folds)


def stepping_off():
    """Into a jab: his hind foot stays where he stood on guard, the front one goes out on its heel."""
    front = STAGE.without(bent_leg((5, 23), (14, 5), False), STAGE.box(8, -4, 30, 5))

    return stacked(front, (STAGE.painted(TOES_UP, 12, 5, KEY), False), hind_leg())


def stepping_back():
    """Half up out of the jab: his hind foot still there, the front one coming back over its toes."""
    return stacked(bent_leg((5, 23), (11, 7), False), hind_leg())


def arms_up():
    """Chest and arms as he holds the pole over his head: `(chest, near arm, hands)`."""
    rest, hands = body('landed')
    arm = STAGE.box(-6, 23, 1, 40)
    skins = (*SKIN, 'white', 'wrap_shade')
    chest = STAGE.without(STAGE.cut(rest, STAGE.box(-12, 17, 20, 60)), STAGE.box(-12, 17, -8, 17), STAGE.box(6, 17, 20, 21))

    return chest, STAGE.cut(rest, arm, skins), hands


def tucked():
    """His legs drawn up under him, as he hangs on the pole."""
    near = STAGE.cut(body('hang')[0], STAGE.box(-12, 8, 9, 34))

    return moved(stacked(far_leg(), near), 0, -8)


def squat():
    """His legs as he comes down on them."""
    legs = STAGE.cut(body('landed')[0], STAGE.area((-15, -2), (-15, 17), (1, 17), (3, 16), (6, 18), (16, 20), (16, -2)))
    # the ends of the cord round his near knee, a knot of bright specks once they are so small
    legs = STAGE.without(legs, STAGE.box(-16, 10, -11, 15))
    legs = swapped(legs, STAGE.inks, dict(straw='cloth', skin='cloth_shade'), STAGE.box(-11, 11, 0, 16))
    front = STAGE.box(1, 12, 18, 21)
    legs = np.where(front, lit_edge(swapped(legs, STAGE.inks, dict(cloth='cloth_shade'), front), 'cloth_shade', 'cloth'), legs)

    return in_shade(legs, STAGE.box(2, -2, 18, 12))
