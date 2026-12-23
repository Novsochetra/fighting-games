"""The Pole Vaulter with his pole: a run on three painted steps and a drawn one and their mirrors in shade, a jab
wound up slowly and let go in one frame."""
import numpy as np

from bm_raider_layers import moved, stacked, swapped
from bm_raider_limbs import limb
from bm_raider_pole import pole, thrust
from bm_raider_vaulter_bodies import headed, jabbing, lunging, standing
from bm_raider_vaulter_limbs import under_him
from bm_raider_vaulter_parts import STAGE, head, legs, running_chest, swinging_chest, tails

LONG = 112
# how far his pictures of the jab are set ahead, so that his hind foot stays where it stands on guard
STEP = 7


def slope(over, along):
    """A tilt that goes one row over in a whole number of pixels, so every step of the pole is as long."""
    return float(np.degrees(np.arctan2(over, along)))


# he stands with his pole aslant, nose up, and keeps it so as he jabs and lands
GUARD = slope(7, 4)


def staff(hold, degrees, ahead, sag=(0, 0)):
    return pole(STAGE, hold, degrees, LONG - ahead, ahead, sag)


def footed(grip, degrees, foot=0):
    """The pole through his grip with its end `foot` pixels over the floor."""
    back = (grip[1] - foot) / np.sin(np.radians(degrees))

    return staff(grip, degrees, LONG - back)


def run(step, near, up, kind, tilt=0, swing=0, lag=0, hem='level', sway=0, nod=0):
    """A step of his run: chest, arms and pole ride on the legs, his head lower as he lands. `sway` is how far his
    body falls behind its own feet, or gets ahead of them; with a `tilt` under nothing he has the nose down."""
    chest, hands = (moved(layer, sway, up) for layer in swinging_chest(swing, lag, hem, tilt < 0))
    face = stacked(tails(kind, sway, up), head(sway, up - nod))
    below = under_him(near == 'front') if step == 'under' else legs(step, near)
    lower, ahead = (0, 68) if tilt > 0 else (2.5, 54)
    stick = staff((1.5 + sway + swing, 28.5 - lower + up), tilt, ahead)

    return stacked(below, chest, stick, hands, face)


def ready(chest, nod, kind, degrees=GUARD, foot=0, reach=7):
    """On his guard, the pole aslant with its end on the floor at `foot`: chest and head lower by whole pixels over
    still legs and his fists ride on it, the far one `reach` rows over the near."""
    legs_, chest_, hands = standing()
    fists = []
    for low, high, middle, up in ((26, 37, 32, 0), (38, 50, 43, reach - 11)):
        spot = foot + (middle + up - chest) / np.tan(np.radians(degrees)), middle + up - chest
        fists.append((moved(STAGE.cut(hands, STAGE.box(10, low, 24, high)), round(spot[0] - 18), up - chest), spot))

    (near, _), (far, (x, y)) = fists
    wrist = limb(STAGE, ((15.5, 38 - chest), (x - 2, y)), (1.8, 1.6), ('white', 'wrap_shade', 'wrap_shade'))
    man = stacked(legs_, moved(chest_, 0, -chest), (wrist, False))

    return stacked(man, staff((foot, 0), degrees, LONG), near, far, headed('stance', kind, 0, 1 - nod))


def levelled(legs_, degrees, ahead, along, up, kind, sag=(0, 0)):
    """Between his guard and a jab: the running chest over `legs_`, `along` and `up` from where it stands."""
    chest, hands = running_chest()
    place = (along, 2 + up)
    face = stacked(tails(kind, *place), head(*place))
    staff_ = staff((1.5 + along, 30.5 + up), degrees, ahead, sag)

    return stacked(legs_, moved(chest, *place), staff_, moved(hands, *place), face)


def leaving(ahead, back, down, kind, sag=(0, 0), degrees=2):
    """On his way back out of the lunge, both feet still where they stood in it: his hips and his chest come `back`, his
    knees with them, and the pole down to his hip."""
    rest, hands = lunging('drawn')
    low = STAGE.leaning(STAGE.cut(rest, STAGE.box(-30, -3, 30, 18)), 4, 18, -back)
    high = STAGE.cut(rest, STAGE.box(-30, 17, 30, 60))
    place = (-back, -down)
    whole = stacked(
        low, moved(high, *place), staff((1 - back, 20 - down), degrees, ahead, sag), moved(hands, *place),
        headed('drawn', kind, *place),
    )

    return moved(whole, STEP, 0)


def lunge(ahead, back, kind, down=0):
    """The pole runs on under his near arm, behind his chest and out at his back."""
    stick = staff((32, 28), 0, ahead)
    # its underside dark towards the end, or it is lost against pale stone
    under = STAGE.box(32 + ahead - 30, 27, 32 + ahead, 27)
    stick = swapped(stick, STAGE.inks, dict(cloth='cloth_dark', cloth_shade='cloth_dark'), under)
    layers = (stick, *jabbing(), headed('lunge', kind, 0, -down))

    return stacked(*(moved(layer, STEP - back, 0) for layer in layers))


def thrusting(ahead, back, kind):
    """The jab as it lands, and the light it leaves."""
    return lunge(ahead, back, kind), thrust(STAGE, (32 + ahead + STEP - back, 27))
