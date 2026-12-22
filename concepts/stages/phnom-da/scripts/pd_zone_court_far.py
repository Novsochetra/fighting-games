"""The court's sky and what lies far under its hill, from the hill's own: the break under the cloud a
deep gold rather than white, the flooded plain a long way down (`pd_zone_court_deep.py`), and on the
left one rounded hill with a small tower (`pd_zone_court_hill.py`)."""
import numpy as np
from PIL import Image

from pd_art import home
from pd_hill_kit import fewer_colours, picture_of, rgba
from pd_zone_court_bars import bars
from pd_zone_court_deep import HORIZON, deep
from pd_zone_court_hill import hill

LIGHT = np.array([0.3, 0.59, 0.11])
# the break's light by how bright the storm's sky was there: deep gold, gold, pale gold by the sun
GOLD_LEVELS = (196, 214, 230, 246)
GOLD = ((214, 150, 74), (232, 184, 90), (244, 213, 138), (251, 230, 172))
# the row the painting's wooded rise on the right stands on, and how much of its left is made anew
SHORE, CLEARED = 114, 262
AIR = (208, 184, 132)


def court_sky():
    sky = rgba(Image.open(home('sky-gold.png')))
    light = sky[..., :3] @ LIGHT
    rows = np.arange(sky.shape[0])[:, None]
    # the sun is low on the left: only there does the break stay pale
    near_sun = np.clip(1.2 - np.arange(sky.shape[1])[None] / (sky.shape[1] * 0.35), 0, 1)
    lit = (light > GOLD_LEVELS[0]) & (rows > 40) & (rows < 140)
    level = light - (1 - near_sun) * 14
    gold = np.stack([np.interp(level, GOLD_LEVELS, [tone[i] for tone in GOLD]) for i in range(3)], -1)
    sky[lit, :3] = gold[lit]
    bars(sky)

    return fewer_colours(picture_of(sky), 72)


def rise_on_the_right(far):
    """The painting's wooded rise, on the plain's own end now, in the same gold air as the hill."""
    rise = far[:SHORE, CLEARED:].copy()
    far[:] = 0
    solid = rise[..., 3] > 0
    rise[solid, :3] += (np.array(AIR) - rise[solid, :3]) * 0.5
    far[:HORIZON, CLEARED:] = rise[SHORE - HORIZON:]


def court_far():
    far = rgba(Image.open(home('summit-far.png')))
    rise_on_the_right(far)
    deep(far)
    hill(far)

    return fewer_colours(picture_of(far), 64)
