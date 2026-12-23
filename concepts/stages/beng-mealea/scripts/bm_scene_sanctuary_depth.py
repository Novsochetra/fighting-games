"""How deep under the walk line a stone lies, by its colour alone: what holds the court up is a step darker and bluer than
what one stands on, and what lies behind that another, so a fighter, his floor and the wall under it are three things."""
import numpy as np
from PIL import Image

from bm_inks import MOSS, OUTLINE, STONE
from bm_kit_matter import ramp
from bm_scene_sanctuary_inks import BLUES

# the inks of the hour, and where each goes a storey down
UNDER_STONE = ramp('#0b2236', '#0f2f4a', '#154463', '#1e5c70', '#33767e', '#5c9c98', '#93c6b5', '#cbe6d6')
UNDER_ODD = ramp('#0c1d34', '#12304c', '#1c4866', '#2f6282', '#4f7d96', '#80a5b2', '#b0cdcb', '#d8e6da')
UNDER_MOSS = ramp('#0e2a32', '#193f43', '#2e594e', '#4f7759', '#7c9668', '#adb88c', '#d5dcbd')
WAS = np.concatenate([[OUTLINE['heap']], STONE['heap'], BLUES, MOSS['heap']]).astype(int)
BECOMES = np.concatenate([[OUTLINE['heap']], UNDER_STONE, UNDER_ODD, UNDER_MOSS[:len(MOSS['heap'])]]).round().astype(np.uint8)
# what lies behind them has this much of the gallery's own dark before it
DARK, SHARE = np.array([13, 48, 60.]), 0.42


def under_floor(image):
    """Every ink of the hour a storey down; whatever is none of them stays as it is."""
    pixels = np.asarray(image).copy()
    away = np.abs(pixels[..., None, :3].astype(int) - WAS).sum(-1)
    here = (pixels[..., 3] > 0) & (away.min(-1) == 0)
    pixels[here, :3] = BECOMES[away.argmin(-1)][here]

    return Image.fromarray(pixels)


def farther_in(image, storeys=1):
    """A stone behind the first row of them: its lights are nearly gone, its lines are no darker than its own shade."""
    pixels = np.asarray(under_floor(image)).astype(float)
    solid = pixels[..., 3] > 0
    share = 1 - (1 - SHARE) ** storeys
    pixels[solid, :3] += (DARK - pixels[solid, :3]) * share

    return Image.fromarray(pixels.round().astype(np.uint8))
