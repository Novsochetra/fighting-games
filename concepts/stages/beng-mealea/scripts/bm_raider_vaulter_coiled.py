"""The Pole Vaulter sitting back into his jab: all his weight on the bent hind leg, the front one stretched out on its
heel, the pole drawn back past his hip."""
from bm_raider_layers import moved, stacked
from bm_raider_vaulter import staff
from bm_raider_vaulter_bits import TOES_UP
from bm_raider_vaulter_bodies import headed, lunging
from bm_raider_vaulter_heads import KEY
from bm_raider_vaulter_limbs import creased, leg
from bm_raider_vaulter_parts import STAGE

# each: how far his painted chest, his arms and his head go, his legs' joints, near and far, the far heel, the folds of
# his breeches, and how the pole lies and how much of it is ahead of his near hand
COILS = dict(
    sinking=dict(
        place=(-6, 1), near_leg=((-1, 21), (4, 13), (-11, 4)), far_leg=((3, 20), (12, 14), (18.5, 5)), heel=17,
        folds=(((-2, 18), (2, 14)), ((1, 19), (4, 16))), pole=(4, 38),
    ),
    drawn=dict(
        place=(-10, -1), near_leg=((-5, 19), (2, 11.5), (-11, 4)), far_leg=((-1, 18), (10, 12.5), (19, 5)), heel=18,
        folds=(((-6, 16), (-2, 12)), ((-3, 17), (0, 14))), pole=(2, 38),
    ),
)


def coiled(name, kind):
    table = COILS[name]
    rest, hands = lunging('drawn')
    chest = STAGE.cut(rest, STAGE.box(-30, 17, 30, 60))
    x, y = table['place']
    front = STAGE.without(leg(*table['far_leg'], near=False), STAGE.box(8, -4, 40, 5))

    return stacked(
        front, (STAGE.painted(TOES_UP, table['heel'], 5, KEY), False),
        creased(leg(*table['near_leg']), 'cloth_shade', *table['folds']), moved(chest, x, y),
        staff((1 + x, 20 + y), *table['pole']), moved(hands, x, y), headed('drawn', kind, x, y),
    )
