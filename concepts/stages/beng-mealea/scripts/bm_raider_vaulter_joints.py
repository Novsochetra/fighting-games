"""The Pole Vaulter's painted leg, bent at the knee as a pose needs it: the near one in the light, the far in shade."""
from bm_raider_joints import Halves
from bm_raider_layers import rounded, swapped
from bm_raider_vaulter_limbs import in_shade
from bm_raider_vaulter_parts import FAR_CLOTH, NEAR_CLOTH, TURNS
from bm_raider_vaulter_stage import STAGE

LEG = Halves(
    STAGE, 'vaulter', 'lunge', ((706, 330), (778, 328), (772, 414)),
    (
        ((690, 318), (716, 306), (745, 302), (790, 302), (806, 325), (802, 360), (756, 358), (744, 349), (712, 352), (692, 346)),
        ((754, 344), (802, 344), (794, 370), (790, 396), (830, 418), (830, 440), (748, 440), (750, 400), (758, 366)),
    ),
)
# threads of his vest that come with the hip
THREADS = dict(blue='cloth_dark', blue_dark='cloth_dark', blue_light='cloth_shade', sheen='cloth_dark')


def bent_leg(hip, heel, near=True, over=True):
    layer = swapped(LEG.reaching(hip, heel, over), STAGE.inks, THREADS)
    if near:
        return rounded(swapped(layer, STAGE.inks, NEAR_CLOTH), STAGE.inks, TURNS)

    return in_shade(swapped(layer, STAGE.inks, FAR_CLOTH))
