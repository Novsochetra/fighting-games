"""The hoist on its last stretch, as it comes up out of the lamp's gold into the blue hour: from the picture its lamp
burns in to the one it stands in at the court, step by step, so its timber never changes colour at once. The last of them
has the gold the first of the court's lamps lays on its near post, which is there as it comes to rest.
Made after `ride/hoist-dusk` and the court's lights: `bm_scene_sanctuary.py ride/hoist-eve-0 ...`."""
import numpy as np
from PIL import Image

from bm_art import onto, palette_of
from bm_scene_sanctuary_hoist import lying
from bm_scene_sanctuary_relit import HALF
from bm_scene_sanctuary_seen import HOIST_AT, ROAD, places

STEPS = 8
# its lamp has these beats still, and burns down with them
FLAMES = 3


def at_rest():
    """As it stands in the court with the lamp beside it lit."""
    whole = lying('ride/hoist-dusk')
    across, rise = places()['lamps'][0][:2]
    whole.alpha_composite(lying('fx/heap-lit-hoist-0').crop((0, 0, whole.width - (across - HALF[0] - HOIST_AT[0]), 2 * HALF[1])),
                          (across - HALF[0] - HOIST_AT[0], ROAD - rise - HALF[1] - HOIST_AT[1]))

    return whole


def evening(step):
    lit, rest = (np.asarray(one).astype(float) for one in (lying(f'ride/hoist-lit-{step % FLAMES}'), at_rest()))
    share = (step + 1) / STEPS
    # where only one of them is painted, the flame over its bowl, it is there till the light is half gone
    both = (lit[..., 3] > 0) & (rest[..., 3] > 0)
    rgb = np.where(both[..., None], lit + (rest - lit) * share, lit if share < 0.5 else rest)
    done = Image.fromarray(rgb.round().astype(np.uint8))

    return onto(done, palette_of([done], 32))


EVENING = {f'ride/hoist-eve-{step}': lambda step=step: evening(step) for step in range(STEPS)}
