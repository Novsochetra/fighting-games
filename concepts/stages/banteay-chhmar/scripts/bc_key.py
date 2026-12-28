"""Clears a painting's magenta backdrop (pink-red to violet) before it goes to Pixelize."""
import numpy as np
from PIL import Image

from bc_pieces import grown

NEAR_BACKDROP = 90
# painted pixels, a little over one game pixel: the pink that bled from the backdrop goes no further
RIM = 6


def backdrop_colour(rgb):
    edges = [rgb[:6], rgb[-6:], rgb[:, :6], rgb[:, -6:]]
    border = np.concatenate([edge.reshape(-1, 3) for edge in edges]).astype(int)
    red, green, blue = border.T
    pink = border[(red > green + 60) & (blue > green + 30)]

    return np.median(pink if len(pink) > 400 else border, axis=0)


def cleared(picture):
    """Clear before Pixelize, or the backdrop eats colours and leaves a purple rim."""
    rgb = np.asarray(picture.convert('RGB')).astype(int)
    red, green, blue = rgb[..., 0], rgb[..., 1], rgb[..., 2]
    away = np.abs(rgb - backdrop_colour(rgb)).sum(-1)
    clear = (away < NEAR_BACKDROP) | ((red > green + 60) & (blue > green + 45))

    out = np.dstack([rgb, np.where(clear, 0, 255)]).astype(np.uint8)
    # only beside the backdrop: a violet shadow inside a thing keeps its colour
    rim = grown(clear, RIM) & ~clear & (red > green + 14) & (blue > green + 22)
    dark = np.minimum(np.minimum(red, green), blue)
    out[rim] = np.dstack([dark, dark, np.minimum(dark + 10, 255), np.full_like(dark, 255)])[rim]
    out[clear] = 0

    return Image.fromarray(out)


def cleared_round_violet(picture):
    """For a thing that is violet itself: only the backdrop's own hard pink goes, and no colour is changed."""
    rgb = np.asarray(picture.convert('RGB')).astype(int)
    red, green, blue = rgb[..., 0], rgb[..., 1], rgb[..., 2]
    away = np.abs(rgb - backdrop_colour(rgb)).sum(-1)
    clear = (away < 2 * NEAR_BACKDROP) | ((np.minimum(red, blue) > 130) & (green < 55))
    # the outline is near black, and the backdrop has bled into it
    bled = grown(clear, RIM) & ~clear & (green < 45) & (np.minimum(red, blue) > green + 28)
    out = np.dstack([rgb, np.where(clear, 0, 255)]).astype(np.uint8)
    out[bled, :3] = np.minimum(out[bled, :3], (green[bled] + 14)[:, None])
    out[clear] = 0

    return Image.fromarray(out)
