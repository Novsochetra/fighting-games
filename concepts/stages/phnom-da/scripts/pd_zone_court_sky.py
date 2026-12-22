"""The court's sky once the Yeak has bowed: the same clouds broken up, what was their shade now clear
sky, what was their light now rose and gold from the sun under them."""
import numpy as np
from PIL import Image

from pd_art import BACKDROPS
from pd_hill_kit import fewer_colours, picture_of, rgba

# by how light a pixel of the storm's sky is: what it turns into, overhead and down by the horizon
LEVELS = (40, 72, 96, 120, 146, 176, 206, 240)
OVERHEAD = ((74, 112, 146), (88, 126, 156), (112, 146, 168), (156, 166, 174), (204, 176, 166), (238, 196, 150),
            (250, 218, 160), (255, 243, 212))
LOW = ((150, 158, 154), (166, 172, 162), (192, 184, 162), (216, 186, 150), (236, 186, 126), (246, 200, 124), (252, 224, 158),
       (255, 246, 216))
HORIZON = 134


def dawn():
    sky = rgba(Image.open(BACKDROPS / 'court-sky.png'))
    light = sky[..., :3] @ np.array([0.3, 0.59, 0.11])

    def tones(ramp):
        return np.stack([np.interp(light, LEVELS, [colour[i] for colour in ramp]) for i in range(3)], axis=-1)

    height, width = light.shape
    across = np.arange(width)[None, :, None] / width
    down = np.clip(np.arange(height) / HORIZON, 0, 1)[:, None, None]
    share = np.clip(down * 1.25 - 0.25 - across * 0.25, 0, 1)
    lit = tones(OVERHEAD) * (1 - share) + tones(LOW) * share
    out = sky.copy()
    out[:HORIZON, :, :3] = lit[:HORIZON]

    return fewer_colours(picture_of(out), 72)
