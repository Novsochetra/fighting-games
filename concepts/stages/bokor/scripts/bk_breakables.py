"""Bokor's own breakables sheet, in the frames of the lake's (`assets/sprites/lake/`, 8 frames of
48 x 30, each thing whole then broken): a lichen jar, a weathered crate, a teal travel trunk (in the
basket's frames) and a garden urn (in the sack's). Their colours are cooled and calmed, so they are
not the warmest, most saturated things in a grey world.
"""
import numpy as np
from PIL import Image

from bk_cut import fold, leaned, no_pink, resized, sheet_pieces, trimmed

FRAME = (48, 30)
# (sheet, whole piece, broken piece, height of the whole thing in world pixels)
KINDS = [
    ('bk-breakables-urns', 0, 5, 26),
    ('bk-breakables-crates', 0, 2, 24),
    ('bk-breakables-crates', 1, 3, 22),
    ('bk-breakables-urns', 1, 7, 22),
]


def calmed(image, grey=0.4):
    values = np.asarray(image).astype(float)
    mean = values[..., :3].mean(axis=2, keepdims=True)
    values[..., :3] += (mean - values[..., :3]) * grey

    return leaned(Image.fromarray(values.astype(np.uint8), 'RGBA'), (90, 120, 120), 0.15)


def pair(sheet, whole, broken, height):
    found = [piece for _, piece in sheet_pieces(sheet, join=3)]
    scale = height / trimmed(found[whole]).height

    return [calmed(no_pink(trimmed(resized(found[index], scale)))) for index in (whole, broken)]


def sheet():
    out = Image.new('RGBA', (FRAME[0] * 8, FRAME[1]))
    frames = [frame for kind in KINDS for frame in pair(*kind)]
    for i, frame in enumerate(frames):
        frame.thumbnail(FRAME)
        out.alpha_composite(frame, (i * FRAME[0] + (FRAME[0] - frame.width) // 2, FRAME[1] - frame.height))

    return fold(out, 48)
