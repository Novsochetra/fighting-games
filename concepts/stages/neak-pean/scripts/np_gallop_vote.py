"""A painting whose brush is finer than its own pixels, put on whole pixels by a vote: every pixel takes the
tone most of it is painted in, out of the tones the animal already has in the game. The middle of a cell,
as own_pixels reads it, would be a stray hair as often as not.

    from np_gallop_vote import tones_of, voted
    strokes = voted('rework/g-buffalo-swim', tones_of(turning), LIGHT, 3.96, [(1, 2), (3, 2), (3, 2), (1, 2)])
    poses = voted('rework/g-elder', tones, LIGHT, 6.3)
"""
import numpy as np
from PIL import Image

from np_art import graded, trimmed
from np_gallop_cut import cell, figures
from np_settle import eyes

MARGIN, SOLID, AT_ONCE = 6, 0.5, 4000


def tones_of(pictures):
    pixels = np.concatenate([np.asarray(picture).reshape(-1, 4) for picture in pictures])

    return np.unique(pixels[pixels[:, 3] > 0][:, :3], axis=0)


def nearest(rgb, tones):
    """Which of the tones each colour is nearest to, as the eye sees them."""
    seen, known = eyes(rgb), eyes(tones)
    parts = [seen[i : i + AT_ONCE] for i in range(0, len(seen), AT_ONCE)]

    return np.concatenate([((part[:, None] - known) ** 2).sum(-1).argmin(-1) for part in parts])


def on_pixels(solid, tone, tones, pitch, corner):
    """The figure on pixels that begin at `corner`, and how much of its painting has the tone it got."""
    left, top = corner
    wide, high = int((solid.shape[1] - left) / pitch), int((solid.shape[0] - top) / pitch)
    out, agreed = np.zeros((high, wide, 4), np.uint8), 0
    for y, x in np.ndindex(high, wide):
        spot = cell(top, y, pitch), cell(left, x, pitch)
        painted = solid[spot]
        if painted.mean() >= SOLID:
            votes = np.bincount(tone[spot][painted], minlength=len(tones))
            out[y, x] = (*tones[votes.argmax()], 255)
            agreed += votes.max()
        else:
            agreed += (~painted).sum()

    return trimmed(Image.fromarray(out)), agreed


def clearest(solid, tone, tones, pitch):
    """On the pixels that cut least of what is painted in two."""
    corners = np.ndindex(int(pitch), int(pitch))

    return max((on_pixels(solid, tone, tones, pitch, corner) for corner in corners), key=lambda cut: cut[1])


def voted(name, tones, light, pitch, corners=None):
    """`corners`: how far into the margin each figure's first pixel begins, so that what is the same in all
    of them, a head or a back, falls on the same pixels in each; without them each begins where it is clearest."""
    rgb, masks = figures(name)
    lit = np.asarray(graded(Image.fromarray(rgb.astype(np.uint8)), **light))[..., :3]
    found = []
    for mask, corner in zip(masks, corners or [None] * len(masks), strict=True):
        ys, xs = np.nonzero(mask)
        box = (slice(ys.min() - MARGIN, ys.max() + MARGIN + 1), slice(xs.min() - MARGIN, xs.max() + MARGIN + 1))
        solid, tone = mask[box], np.zeros(mask[box].shape, int)
        tone[solid] = nearest(lit[box][solid], tones)
        cut = on_pixels(solid, tone, tones, pitch, corner) if corner else clearest(solid, tone, tones, pitch)
        found.append(cut[0])

    return found
