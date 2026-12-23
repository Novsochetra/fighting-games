"""The Pole Vaulter's parts: his frame, his head and krama where they belong, his legs in each step of his
run and the one chest that runs on them all."""
import numpy as np

from bm_raider_inks import CLEAR
from bm_raider_kept import poses_of
from bm_raider_layers import moved, rounded, stacked, swapped
from bm_raider_vaulter_bits import FOREARM, HEMS
from bm_raider_vaulter_heads import AHEAD, KEY, TAILS
from bm_raider_vaulter_limbs import in_shade
from bm_raider_vaulter_stage import STAGE

SKIN = ('skin', 'skin_mid', 'skin_shade', 'skin_dark')
FAR_CLOTH = dict(straw='cloth_shade', cloth='cloth_shade', cloth_shade='cloth_dark', cloth_dark='skin_dark')
NEAR_CLOTH = dict(cloth_shade='cloth', cloth_dark='cloth_shade', skin_dark='cloth_dark')

# what a bare limb and a trouser leg darken to on the side turned from the light
TURNS = dict(skin='skin_mid', skin_mid='skin_shade', cloth='cloth_shade', cloth_shade='cloth_dark')

# each step's hind and front leg, how far his chest stands from the first's, and which leg the
# painter drew in the shade
STEPS = dict(
    planted=dict(
        hind=[(-30, 0), (-30, 24), (-5, 24), (-4, 19), (-5, 12), (-5, 0)],
        front=[(1, 24), (10, 24), (14, 0), (0, 0), (-1, 14), (-2, 18), (0, 20)],
        far='hind', along=-2, top=24, up=0,
    ),
    push=dict(
        hind=[(-22, -1), (-22, 24), (-2, 24), (-2, 20), (-1, 19), (-3, 18), (-5, 13), (-7, 9), (-11, -1)],
        front=[(3, 24), (12, 24), (12, 13), (3, 13), (2, 5), (-3, 5), (-6, 11), (-4, 13), (0, 17), (1, 20)],
        far='hind', along=1, top=24, up=0,
    ),
    flight=dict(
        hind=[(-22, -1), (-22, 14), (-12, 24), (-4, 24), (-2, 21), (-2, 18), (-5, 10), (-10, 6), (-12, -1)],
        front=[(4, 25), (12, 25), (25, 10), (25, 0), (14, 0), (2, 15), (1, 19)],
        far='hind', along=-1, top=24, up=0,
    ),
    reach=dict(
        hind=[(-27, 12), (-27, 24), (-13, 26), (-5, 26), (-6, 14), (-17, 12)],
        front=[(-4, 26), (0, 26), (8, 14), (16, 4), (16, -1), (3, -1), (-1, 9), (-4, 14), (-6, 19)],
        far='front', along=-1, top=26, up=0,
    ),
)


def pose(name):
    return STAGE.stood(poses_of('vaulter')[name])


def head(along=0, up=0, face=AHEAD):
    """His head as it stands on the running chest, moved."""
    return moved(STAGE.painted(face, 1, 55, KEY), along, up)


def tails(kind, along=0, up=0):
    return moved(STAGE.painted(TAILS[kind], -4, 52, KEY), along, up)


def shaded_leg(layer, where, is_far, was_far):
    """A leg in the shade of the other, or out of it, whichever way the painter had it."""
    inks = STAGE.inks
    if is_far:
        cloth = {} if was_far else FAR_CLOTH
        return in_shade(swapped(layer, inks, cloth, where), where)

    return swapped(layer, inks, NEAR_CLOTH, where) if was_far else layer


def waist(layer, top):
    """The band his chest stands on, run on upwards, so the chest may rise without a gap."""
    row = STAGE.cut(layer, STAGE.box(-9, top - 1, 3, top - 1))
    out = layer
    for up in range(4):
        out = np.where(out == CLEAR, moved(row, 0, up), out)

    return out


def legs(step, near):
    """A step's legs under the running chest, `near` naming the leg on our side: 'hind' or 'front'."""
    table = STEPS[step]
    layer = STAGE.cut(pose(step), STAGE.box(-40, -3, 40, table['top']))
    for name in ('hind', 'front'):
        layer = shaded_leg(layer, STAGE.area(*table[name]), name != near, name == table['far'])

    return moved(waist(rounded(layer, STAGE.inks, TURNS), table['top']), table['along'], table['up'])


def running_chest(planting=False):
    """Chest, arms and coil as he runs, without the pole, its hands apart: `(chest, hands)`. He carries it nose up, so
    his far hand is higher than the near one, and lower as he puts the nose down for `planting` it."""
    layer = pose('planted')
    near, far = (STAGE.cut(layer, STAGE.box(left, 24, left + 5, 29), SKIN) for left in (-9, 8))
    chest = STAGE.without(
        STAGE.cut(layer, STAGE.box(-14, 25, 16, 60)),
        STAGE.box(-6, 46, 20, 60), STAGE.box(2, 43, 20, 60), STAGE.box(-40, 25, -11, 27), STAGE.box(14, 24, 40, 28),
    )
    if planting:
        return chest, stacked(moved(near, 0, 2), moved(far, 0, -2))

    chest = STAGE.without(chest, STAGE.box(3, 25, 14, 37))

    return stacked(chest, (STAGE.painted(FOREARM, 3, 37, KEY), False)), stacked(moved(near, 0, -1), moved(far, 0, 6))


def swinging_chest(swing, lag, hem, planting):
    """The running chest in motion: his shoulders turn with his arms, `swing` pixels ahead or back, against his
    hips; the coil on his back rides `lag` higher or lower, and his vest flaps behind."""
    chest, hands = running_chest(planting)
    near = STAGE.area((-10, 25), (-10, 38), (-6, 41), (-1, 41), (0, 37), (-4, 33), (-5, 25))
    far = STAGE.box(3, 25, 14, 37) & np.isin(chest, [STAGE.inks.at[name] for name in (*SKIN, 'white', 'wrap_shade')])
    coil = STAGE.area((-12, 33), (-12, 42), (-7, 47), (2, 47), (2, 44), (-5, 43), (-9, 39), (-9, 33))
    trunk = STAGE.without(chest, near, coil, STAGE.box(-14, 25, -11, 34), far)
    trunk[(near & STAGE.box(-8, 26, 0, 39)) & (trunk == CLEAR)] = STAGE.inks.at['blue_dark']
    flap = STAGE.painted(HEMS[hem], -13, 33, KEY)
    high = STAGE.spots()[1] > 35
    turn = (swing > 0) - (swing < 0)
    shoulders = moved(STAGE.cut(trunk, high), turn, 0)
    body = np.where(shoulders != CLEAR, shoulders, STAGE.cut(trunk, ~high))
    limbs = moved(np.where(near | far, chest, CLEAR), swing, 0)

    return stacked(flap, (moved(STAGE.cut(chest, coil), turn, lag), False), body, (limbs, False)), moved(hands, swing, 0)
