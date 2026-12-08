"""Bokor's air, cut from the pictures painted on flat black: the ground fog, the veil, the sea of
fog round the roof and the fog tide's bank as white paint whose cover is its brightness (`glow`),
so each is an ordinary layer that drifts; and the lamp halo as light on black, added in the game.
A drifting layer must tile, so its two ends are cross-faded into each other.
"""
import numpy as np
from PIL import Image

import bk_air_pieces
from bk_cut import WIDE, array, glow, light_pieces, picture, trimmed

FOG = (226, 234, 232)


def looped(image, overlap=120):
    # the end faded over the start and dropped, so the strip repeats with no seam
    values = array(image)
    width = values.shape[1] - overlap
    ramp = np.linspace(0, 1, overlap)[None, :, None]
    head = values[:, :overlap]
    tail = values[:, width:]
    values[:, :overlap] = head * ramp + tail * (1 - ramp)

    return picture(values[:, :width])


def band(name, top, bottom, gain=1.0, tint=FOG):
    image = glow(name, WIDE, gain=gain, tint=tint)

    return looped(image.crop((0, top, image.width, bottom)))


def placed(image, row, height=216, repeats=4):
    # repeated so a drifting copy always reaches across the screen at its parallax
    out = Image.new('RGBA', (image.width * repeats, height))
    for i in range(repeats):
        out.alpha_composite(image, (i * image.width, row))

    return out


def halo():
    # the first shape of `bk-fx-light` is its brightest, the amber lamp disc
    disc = light_pieces('bk-fx-light', 0.18)[0]

    return trimmed(disc.convert('RGBA')).convert('RGB') if disc.mode == 'RGBA' else disc


def thinned_top(image, share=0.4):
    # each column fades in from its own painted top, so the fade follows the billows and never
    # shows as a ruled line
    values = array(image)
    painted = values[..., 3] > 8
    height = painted.any(axis=1).nonzero()[0]
    span = max(1, int((height.max() - height.min()) * share))
    rows = np.arange(values.shape[0])[:, None]
    tops = np.where(painted.any(axis=0), painted.argmax(axis=0), values.shape[0])[None, :]
    values[..., 3] *= np.clip((rows - tops) / span, 0, 1)

    return picture(values)


def scaled_alpha(image, alpha):
    values = array(image)
    values[..., 3] *= alpha

    return picture(values)


def fog():
    # the cover the build spec gives each use, baked in
    low = thinned_top(band('bk-fx-fog-low', 70, 216, 1.0))
    veil = band('bk-fx-fog-veil', 0, 216, 1.0)
    sea = thinned_top(band('bk-fx-fog-sea', 100, 216, 1.0), 0.2)
    wall = glow('bk-fx-fog-wall-b', WIDE, gain=1.0, tint=FOG)

    return {
        'fog-low-back': placed(scaled_alpha(low, 0.45), 150),
        'fog-low-front': placed(scaled_alpha(low.resize((low.width, 34)), 0.35), 186, repeats=6),
        **{f'fog-veil-{round(alpha * 100)}': placed(scaled_alpha(veil, alpha), 0) for alpha in (0.1, 0.14, 0.24, 0.9)},
        'fog-sea-far': placed(scaled_alpha(sea, 0.6), 118),
        'fog-sea-front': placed(scaled_alpha(sea.resize((sea.width, 30)), 0.7), 194, repeats=6),
        'fog-wall': wall,
        'fog-wisps': bk_air_pieces.wisps(),
    }
