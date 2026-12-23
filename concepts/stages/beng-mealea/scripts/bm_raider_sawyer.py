"""The Sawyer on his feet: the saw held ready, swung up before him, and let fall."""
import numpy as np

from bm_raider_layers import moved, stacked
from bm_raider_saw import saw
from bm_raider_sawyer_bodies import fleshed, hacking, heaving, standing, upright
from bm_raider_sawyer_hacks import HAT
from bm_raider_sawyer_hats import slung
from bm_raider_sawyer_heads import CLENCHED
from bm_raider_sawyer_joints import far_fist, gripping, on_saw, reaching
from bm_raider_sawyer_parts import SKIN, STAGE, hat, head, scarf
from bm_raider_sawyer_turned import shining

# on the painted hack: his chest and arms bent over the blade, and what is left of that round his hands
BENT = ((-24, 60), (-24, 21), (2, 21), (10, 12), (30, 12), (30, 60))
BLADE = STAGE.area((21, 11), (23, 15), (45, 10), (45, -3), (30, -3)) | STAGE.box(20, -3, 45, 12)


def ready(down, nod, kind, degrees=22, lag=0):
    """The saw held before him in both hands: chest and head lower over still legs."""
    legs_, chest, near, far = standing()
    blade = saw(STAGE, (8, 28 - down), degrees, 13, 6)
    # the far fist slides with the stick as it tips
    slid = round(8 * (np.tan(np.radians(degrees)) - np.tan(np.radians(22)))) - down

    return stacked(
        hat(3, 1 - down + lag), legs_, moved(chest, 0, -down), scarf(1, 1 - down), blade, moved(near, 0, -down),
        moved(far, 0, slid), head(1, 1 - nod, kind=kind),
    )


def swung(hold, degrees, kind):
    """The saw on its way up before him, both arms bent under it."""
    near, far = (on_saw(hold, degrees, along) for along in (-3, 3))

    return stacked(
        hat(1, -6), heaving(), reaching((4, 37), far, far=True), upright(), saw(STAGE, hold, degrees, 9, 7),
        far_fist(far), scarf(2, -5, 'back'), head(2, -5, kind=kind), gripping((-4, 35), near),
    )


def hacked(along, down, degrees, kind, face=CLENCHED, reach=8):
    """The blow lands: chest and arms bent over the blade, the hat still a pixel off his back from the way down."""
    body, hands = hacking()
    low = STAGE.cut(body, STAGE.box(-24, -2, 24, 24))
    chest = STAGE.cut(STAGE.without(shining('hacked', 0, (HAT,)), BLADE), STAGE.area(*BENT))
    place = (along, -down)
    blade = saw(STAGE, (17 + along, 16 - down), degrees, reach, 4)

    return stacked(
        slung('bent', -9 + along, 47 - down), low, (moved(chest, *place), False), blade, moved(hands, *place),
        head(13 + along, -10 - down, face, kind),
    )


def rising(degrees, up, tilt, kind):
    """Half out of the lunge, his feet still wide: the bent chest comes up round his hips, the saw with it."""
    body = moved(shining('hacked', degrees, (HAT,)), 0, up)
    chest = STAGE.cut(body, STAGE.area((-24, 60), (-24, 25), (6, 25), (9, 60)))
    arms = fleshed(STAGE.cut(body, STAGE.area((7, 60), (4, 25), (14, 18), (36, 18), (36, 60))))
    hands = STAGE.cut(arms, STAGE.box(14, 18, 26, 32), SKIN)

    return stacked(
        slung('stooping', -14, 47 + up), heaving(), (chest, False), (arms, False), saw(STAGE, (19, 25 + up), tilt, 8, 4), hands,
        head(6, up - 5, kind=kind),
    )
