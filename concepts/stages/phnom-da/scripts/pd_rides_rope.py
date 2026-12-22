"""Rope and timber for the rides: the hoist's twisted rope, its guide timbers, and how one picture is laid on another."""
import numpy as np

from pd_kit_matter import ramp
from pd_kit_wood import post

TIMBER = ramp('#17120f', '#2e2620', '#4a4033', '#6a5f4b', '#8a7e63', '#a99c7d', '#c9bc9a')
HEMP = ramp('#2a1a12', '#5c3a22', '#8f6238', '#c08e52', '#e6bd7c')


def coloured(tones, colours):
    solid = ~np.isnan(tones)
    steps = np.clip(np.nan_to_num(tones).round().astype(int), 0, len(colours) - 1)
    out = np.zeros(tones.shape + (4,), np.uint8)
    out[solid, :3] = colours[steps[solid]]
    out[solid, 3] = 255

    return out


def twisted(tall=8, wide=5):
    """Two strands of rope laid round each other, one turn tall."""
    tones = np.full((tall, wide), np.nan)
    for row in range(tall):
        for column in range(wide):
            turn = (column + row) % 4
            tones[row, column] = (3.8, 3.0, 1.8, 0.9)[turn] - (column == wide - 1) * 0.9
        tones[row, 0] = 0.6

    return tones


def rope(tall):
    return coloured(np.tile(twisted(), (tall // 8 + 1, 1))[:tall], HEMP)


def on(canvas, piece, left, top):
    """One picture on another, cut at its edges."""
    spot = canvas[top : top + piece.shape[0], left : left + piece.shape[1]]
    solid = piece[: spot.shape[0], : spot.shape[1], 3] > 0
    spot[solid] = piece[: spot.shape[0], : spot.shape[1]][solid]

    return canvas


def guide(tall=192, wide=8, seed=5, base=3.1):
    """A squared guide timber, tiling upward: a joint with its iron strap, a rope lashing and a wedge
    between them, each once in its length so it never reads as rungs."""
    tones = np.full((tall, wide + 4), np.nan)
    grain = post(tall, wide, seed, base)
    tones[:, 2 : 2 + wide] = grain
    tones[:, 1] = 0.5
    tones[:, 1 + wide] = np.minimum(tones[:, 1 + wide], 0.6)
    joint = 58
    tones[joint, 2 : 2 + wide] = 0.3
    for step in range(wide):
        tones[joint + 1 + step // 2, 2 + step] = 0.4
    picture = coloured(tones, TIMBER)
    lashing = 132
    for turn in range(3):
        for column in range(wide + 2):
            tone = np.interp(column / (wide + 1), (0, 0.3, 1), (3, 4, 1))
            picture[lashing + turn * 2, 1 + column] = (*HEMP[int(round(tone))].astype(int), 255)
            picture[lashing + turn * 2 + 1, 1 + column] = (*HEMP[0].astype(int), 255)

    return picture


def darker(pixels, shade):
    out = pixels.copy()
    out[..., :3] = (out[..., :3] * np.array(shade)).round().astype(np.uint8)

    return out


def guides():
    return darker(guide(base=2.7), (0.72, 0.7, 0.7))


def dim_rope(tall):
    """The weight's rope, at the back of the shaft."""
    return darker(rope(tall), (0.62, 0.6, 0.6))
