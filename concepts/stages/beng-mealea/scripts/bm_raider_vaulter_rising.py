"""The Pole Vaulter half way up off his back: rolled up on one hand and one knee, the other foot set, and his far hand
raising the pole, whose end is still on the floor behind him."""
from bm_raider_layers import stacked
from bm_raider_limbs import limb
from bm_raider_vaulter import staff
from bm_raider_vaulter_back import CHEST, CHEST_KEY
from bm_raider_vaulter_bodies import fist_at
from bm_raider_vaulter_coil import coil
from bm_raider_vaulter_heads import AHEAD, KEY, TAILS
from bm_raider_vaulter_limbs import NEAR, bare_arm, creased, leg
from bm_raider_vaulter_stage import STAGE

# his hand flat on the floor, and his foot under him, up on its toes
PALM = '''
.oo..
oooo.
ooooo
mm.mm
'''
TOES = '''
.oo..
ooooo
mooom
.mom.
.oom.
'''


def kneeling_leg():
    """The near one, folded under him: its knee on the floor ahead, his weight on the heel."""
    shin = limb(STAGE, ((9, 3.5), (-4, 3)), (2.6, 2), ('cloth_shade', 'cloth_dark', 'cloth_dark'))
    thigh = limb(STAGE, ((0, 9), (5, 8.5), (11.5, 5)), (5, 4.6, 3.8), NEAR['cloth'])

    return stacked(STAGE.painted(TOES, -9, 4, KEY), shin, creased(thigh, 'cloth_shade', ((-1, 12), (3, 8)), ((4, 12), (7, 7))))


def rolled_up():
    """Three ticks between his back and his feet."""
    shoulder, elbow, hand = (-10, 24), (-14.5, 14), (-17, 4.5)
    far = (-2, 26), (6, 22), (13, 25)

    return stacked(
        staff(far[-1], 30, 66), leg((3, 11), (14, 16), (13.5, 3.5), near=False), coil((-9, 9), (-13, 12), (-15, 18), (-13, 24)),
        bare_arm(*far, False), fist_at(far[-1]), STAGE.painted(CHEST['rising'], -13, 27, CHEST_KEY), kneeling_leg(),
        STAGE.painted(TAILS['fall'], -19, 32, KEY), STAGE.painted(AHEAD, -14, 39, KEY), bare_arm(shoulder, elbow, hand),
        (STAGE.painted(PALM, -19, 3, KEY), False),
    )
