"""Brings a thing of another sheet to the colours it has in the evening light: its light, its hue and its speckle, and no new
pixel."""
import numpy as np

from pk_wall_painted_cut import solid


def tone(piece, gain=1, calm=1, most=255):
    """`calm` under 1 makes the speckle quieter; `most` holds the light edges down, their hue kept."""
    out, on = piece.copy(), solid(piece)
    art = piece[on, :3]
    middle = art.mean(0)
    art = ((art - middle) * calm + middle) * np.array(gain)
    out[on, :3] = art * np.minimum(1, most / np.maximum(art.max(-1, keepdims=True), 1))

    return np.clip(out, 0, 255)


def warmed(piece):
    """No blue in a shade: the sheets of single things have a cold one, this sunset has none."""
    out = piece.copy()
    out[..., 1] = np.minimum(out[..., 1], 0.8 * out[..., 0])
    out[..., 2] = np.minimum(out[..., 2], 0.76 * out[..., 1])

    return out


def like(piece, colour, calm=1, most=255):
    mean = piece[solid(piece), :3].mean(0)

    return tone(piece, np.array(colour) / mean, calm, most)
