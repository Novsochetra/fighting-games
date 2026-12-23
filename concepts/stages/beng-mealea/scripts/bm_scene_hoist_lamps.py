"""The raiders' lamps in the hoist's shaft, on its stones and their camps: rounds of light like the gallery's own
(bm_scene_pass_reach.py), that thin out by small steps over whatever they fall on."""
import numpy as np

from bm_kit_matter import noise
from bm_scene_pass_amber import STEPS, WEIGHTS, in_amber, steps_of
from bm_scene_pass_things import looked_at, toward
from bm_scene_pass_whole import by_lines

# how dark what lies between two stones of the shaft is, the greatest that is lit as one, and how wide and tall the stones
# of a course are
GAP, WHOLE, COURSE = 0.15, 800, (18, 11)
# how much of a stone's light is its middle's, and how far one is set back from the next
EVEN, SET_BACK = 0.36, 0.06
# in steps: what an edge turned to the lamp has more, what one turned from it has less, and how sharp an edge is one
GAINS, LOSES, BITE = 1.3, 0.8, 9
# behind who stands there the stones are never lighter than this, but close round the lamp: they are orange themselves
HELD, CLOSE = 0.56, 13
# where no light is let in only such an edge has some of it, and no more steps than this
RIM, RIMMED = 0.45, 3


def lamplit(pixels, lamp, inside, wide=70, tall=60, leaks=0.0):
    """One lamp's amber as the hall's own rounds are made (bm_scene_pass_amber.py), whole where it is let in (`inside`);
    elsewhere `leaks` says how much of it comes out, and with none a rim is all that it lights."""
    there, light = pixels[..., 3] > 0, pixels[..., :3] @ WEIGHTS
    y, x = np.indices(light.shape).astype(float)
    far = np.hypot((x - lamp[0]) / wide, (y - lamp[1]) / tall) + 0.05 * noise(light.shape[::-1], (16, 16), 31)
    share = on_stones(np.clip(1.02 - far, 0, 1), stones(light, inside & there))
    near = np.hypot(x - lamp[0], y - lamp[1])
    share = np.where(share > HELD, share - (share - HELD) * 0.75 * np.clip((near - CLOSE) / 9, 0, 1), share)

    way = toward(lamp, light.shape, 0)
    ahead, behind = looked_at(light, way, 1.4), looked_at(light, tuple(-one for one in way), 1.4)
    faces = np.clip((light - ahead) * BITE, 0, GAINS)
    edges = (faces - np.clip((light - behind) * BITE, 0, LOSES) * (ahead >= light)) * np.clip(share * 5, 0, 1)
    out = share * leaks + edges * leaks / STEPS if leaks else np.where(faces > RIM, share, 0)
    level = np.where(inside, steps_of(share + edges / STEPS), np.minimum(steps_of(out), STEPS if leaks else RIMMED))
    warm = (level > 0) & there
    # in steps of five, or every stone would bring colours of its own
    pixels[warm, :3] = ((in_amber(pixels[..., :3].astype(float), level) / 5).round() * 5).clip(0, 255)[warm]

    return pixels


def stones(light, there):
    """Which stone each pixel is of, 0 for none; what no line of its own divides goes by courses as low as those round it."""
    y, x = np.indices(light.shape)
    names, course = by_lines(light, there, GAP), y // COURSE[1]
    by_course = names.max() + 1 + course * 64 + (x + course % 2 * 9) // COURSE[0]

    return np.where(np.bincount(names.ravel())[names] < WHOLE, names, by_course) * there


def on_stones(share, names):
    """A stone is a little more even than the light on it, and one that is set back from its neighbours darker."""
    count = int(names.max()) + 1
    size = np.maximum(np.bincount(names.ravel(), minlength=count), 1)
    middle = np.bincount(names.ravel(), share.ravel(), minlength=count) / size
    back = np.random.default_rng(7).uniform(-SET_BACK, SET_BACK, count)
    whole = (1 - EVEN) * share + EVEN * middle[names] + back[names] * np.clip(share * 6, 0, 1)

    return np.where(share > 0, np.where(names > 0, whole, share), 0).clip(0, 1)
