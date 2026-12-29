"""The colour rules of the cave dressing: no plum, no emerald, sixteen colours, and changes of hue."""
import colorsys

import numpy as np
from PIL import Image

from pb_fit import folded

INK = (16, 30, 36)


def mapped(piece, change):
    """`change(rgb, h, s, v)` gives the new colour of each of the piece's colours."""
    values = np.asarray(piece.convert('RGBA')).copy()
    solid = values[..., 3] > 0
    if not solid.any():
        return piece

    kinds, inverse = np.unique(values[solid][:, :3], axis=0, return_inverse=True)
    out = np.array([change(kind.astype(float), *colorsys.rgb_to_hsv(*(kind / 255))) for kind in kinds])
    values[solid, :3] = np.clip(out, 0, 255)[inverse.reshape(-1)]

    return Image.fromarray(values)


def hsv_rgb(hue, saturation, value):
    return np.array(colorsys.hsv_to_rgb(hue / 360, saturation, value)) * 255


def rule_colour(rgb, hue_share, sat, value):
    hue = hue_share * 360
    if value < 0.11:
        return np.array(INK, float)
    if 245 <= hue <= 348 and sat > 0.1:
        return hsv_rgb(204 if value < 0.45 else 26, sat * 0.75, value)
    if 100 <= hue <= 170 and sat > 0.45 and value > 0.3:
        return hsv_rgb(82 if hue < 140 else 176, sat * 0.7, value * 0.94)

    return rgb


def ruled(piece):
    return mapped(piece, rule_colour)


def finished(piece, colours=16):
    piece = ruled(piece)

    return ruled(folded(ruled(folded(piece, colours)), colours))


def toned(piece, multiply=(1, 1, 1), lift=0, saturation=1.0):
    def change(rgb, hue_share, sat, value):
        grey = rgb @ np.array([0.3, 0.59, 0.11])

        return rgb if value < 0.11 else (grey + (rgb - grey) * saturation) * np.array(multiply) + lift

    return mapped(piece, change)


def rehued(piece, spans):
    """`spans`: (from hue, to hue, new hue, saturation share, value share) for colours in that band."""
    def change(rgb, hue_share, sat, value):
        for low, high, hue, deeper, brighter in spans:
            if low <= hue_share * 360 < high and sat > 0.08 and value > 0.11:
                return hsv_rgb(hue, min(1, sat * deeper), min(1, value * brighter))

        return rgb

    return mapped(piece, change)


def recoloured(piece, ramp, where=None, span=None):
    """Each colour takes the ramp's tone of its own lightness, darkest to lightest."""
    values = np.asarray(piece.convert('RGBA')).copy()
    pick = values[..., 3] > 0
    if where is not None:
        pick = pick & where(values[..., :3].astype(int))
    if not pick.any():
        return piece

    light = values[pick][:, :3].astype(float) @ np.array([0.3, 0.59, 0.11])
    low, high = span or (np.percentile(light, 2), np.percentile(light, 98))
    share = np.clip((light - low) / max(high - low, 1), 0, 1)
    values[pick, :3] = np.array(ramp)[np.round(share * (len(ramp) - 1)).astype(int)]

    return Image.fromarray(values)
