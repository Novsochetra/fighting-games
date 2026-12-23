"""The canvas's `hard-light` turned round: what has to be laid over a colour for another to come out."""
import numpy as np
from PIL import Image

from bm_art import BACKDROPS
from bm_scene_pass_parts import LEFT, OVERSCAN


def laid_over(base, target):
    """For every pixel what turns `base` into `target`, both 0 to 255."""
    under, wanted = np.clip(base / 255, 1 / 255, 254 / 255), np.clip(target / 255, 0, 1)
    darker, lighter = wanted / (2 * under), 1 - (1 - wanted) / (2 * (1 - under))

    return (np.where(wanted <= under, darker, lighter) * 255).round().clip(0, 255)


def laid_under(tone, target):
    """What a picture has to be for `target` to come out of it under a `tone` darker than a half."""
    return (target / (2 * tone / 255)).round().clip(0, 255)


def under_shade(spot, target):
    """What a picture whose corner is at `spot` of the zone (its offset, its row) has to be for `target` to come out
    of it under the zone's own light (bm_scene_pass_light.py), which must be painted before it."""
    left, top = spot[0] - LEFT, spot[1] + OVERSCAN
    shade = np.asarray(Image.open(BACKDROPS / 'fx/pass-shade.png').convert('RGB')).astype(float)
    tone = np.clip(shade[top:top + target.shape[0], left:left + target.shape[1]] / 255, 1 / 255, 254 / 255)
    wanted = target / 255
    out = np.where(tone < 0.5, wanted / (2 * tone), 1 - (1 - wanted) / (2 * (1 - tone)))

    return (out * 255).round().clip(0, 255)
