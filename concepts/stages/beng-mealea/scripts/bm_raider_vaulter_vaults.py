"""The Pole Vaulter off the floor: on his pole, over it, coming down with it over his head."""
import numpy as np

from bm_raider_layers import moved, stacked
from bm_raider_vaulter import LONG, slope, staff
from bm_raider_vaulter_back import flying
from bm_raider_vaulter_bits import HEMS
from bm_raider_vaulter_bodies import arms_up, headed
from bm_raider_vaulter_heads import KEY
from bm_raider_vaulter_joints import bent_leg
from bm_raider_vaulter_limbs import bare_arm
from bm_raider_vaulter_parts import SKIN, STAGE, head, tails
from bm_raider_vaulter_turned import torso_hung, torso_over


def planted(grip, spot, least=0):
    """The pole from a `spot` of the floor through his grip, however high he hangs on it: with `least` of it over his
    grip, its foot comes off the floor once he is higher than that."""
    way = np.subtract(grip, spot)

    return staff(grip, float(np.degrees(np.arctan2(way[1], way[0]))), max(LONG - float(np.hypot(*way)), least))


def swung_up(degrees, grip, spot, kind, at, legs, place=(4, -8)):
    """Leaning back from the pole, his legs swinging up past it, one on either side: `legs` is hip and heel of the
    near one and the far."""
    chest = torso_hung(degrees)
    hands = STAGE.cut(chest, STAGE.box(*at['hands']), SKIN)
    face = stacked(tails(kind, *at['head']), head(*at['head']))
    near, far = bent_leg(*legs[0]), bent_leg(*legs[1], False)
    far, chest, near, hands, face = (moved(part, *place) for part in (far, chest, near, hands, face))

    return stacked(far, chest, planted(grip, spot), near, hands, face)


def over(name, grip, spot, kind):
    return flying(name, planted(grip, spot, 7), kind)


def trailing(name, grip, degrees, ahead, kind):
    """The pole off the floor and drawn after him."""
    return flying(name, staff(grip, degrees, ahead), kind)


def swinging_down(along, up):
    """Past the top and falling: his knees swing in under his chest, and the pole comes after him, up over the back of
    his head, his hands apart on it and his elbows still bent."""
    near, far = (-14, 29), (8, 32)
    hands = arms_up()[2]
    body = torso_over()
    chest = STAGE.without(body, STAGE.box(-40, 15, 40, 40) | (STAGE.box(-14, 13, 4, 15) & np.isin(body, [STAGE.inks.at[name] for name in (*SKIN, 'white', 'wrap_shade')])))
    layers = (
        bare_arm((3, 13), (9.5, 21), far, False), bent_leg((1, 7), (6, -7), False), bent_leg((-3, 6), (-2, -8)), chest,
        staff((-7, 30), slope(1, 7), 46), tails('lift', -10, -29), head(-10, -29), bare_arm((-6, 12.5), (-14, 19), near),
        moved(STAGE.cut(hands, STAGE.box(-10, 38, 5, 46)), near[0] + 3, near[1] - 42),
        moved(STAGE.cut(hands, STAGE.box(10, 38, 24, 46)), far[0] - 18, far[1] - 42),
    )

    return stacked(*(moved(layer, along, up) for layer in layers))


def reaching_down():
    """The end of a hop: one leg down for the floor, the other still drawn up, his vest and his krama left above."""
    near, far = bent_leg((-4, 25), (1, 5)), bent_leg((3, 26), (6, 12), False)
    flap = STAGE.painted(HEMS['high'], -13, 34, KEY)

    return stacked(flap, lifted(stacked(far, near), 10, 'lift', 0, (5, 5)))


def lifted(legs_, rise, kind, degrees=0, sag=(0, 0)):
    """The pole held level over his head, his chest `rise` over where it sits on his heels."""
    chest, arm, hands = arms_up()
    face = headed('landed', kind, 0, rise)

    return stacked(
        legs_, moved(chest, 0, rise), staff((7, 43 + rise), degrees, 56, sag), face, moved(arm, 0, rise),
        moved(hands, 0, rise),
    )
