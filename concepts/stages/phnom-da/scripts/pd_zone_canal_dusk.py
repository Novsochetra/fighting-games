"""The ferry under the storm: the straw break is gone from the sky, so what her lamp does not reach goes a quarter
down toward slate, wet along what faces the sky, and what stands round the lamp has all its warmth left. The game
lays this over her own picture as she goes on into the rain (`dusk` in `data/boats.js`)."""
import numpy as np

from pd_back_water_kit import picture_of
from pd_zone_canal_glow import warmth

SLATE = np.array((74, 90, 104), float)
WET = np.array((158, 176, 184), float)
SHADE = np.array((0.6, 0.67, 0.76))
WARM = np.array((255, 178, 92), float)
# how far the lamp keeps the storm off her altogether, and how far it still tells
NEAR, FAR, STEPS = 22, 50, 6


def in_the_storm(picture, lamp):
    pixels = np.array(picture)
    rgb = pixels[..., :3].astype(float)
    kept = np.round(np.clip((FAR - away(pixels.shape, lamp)) / (FAR - NEAR), 0, 1) * STEPS)[..., None] / STEPS
    grey = rgb.mean(-1, keepdims=True)
    cold = (rgb * 0.72 + grey * 0.28) * SHADE * 0.9 + SLATE * 0.1
    top = skyward(pixels) & (kept[..., 0] < 0.62)
    cold[top] = cold[top] * 0.72 + WET * 0.28

    near = warmth(pixels.shape, lamp, FAR * 0.8)[..., None]
    lit = rgb * 0.94 + (WARM - rgb) * near * 0.06
    out = pixels.copy()
    out[..., :3] = np.clip(cold * (1 - kept) + lit * kept, 0, 255)

    return picture_of(np.where(pixels[..., 3:] > 0, out, 0))


def away(shape, lamp):
    rows, columns = np.mgrid[0:shape[0], 0:shape[1]]

    return np.hypot(columns - lamp[0], (rows - lamp[1]) * 0.86)


def skyward(pixels):
    """What has nothing over it for three rows: a sack's shoulder, the ridge, a rail, the gunwale."""
    solid = pixels[..., 3] > 200
    clear = np.ones_like(solid)
    for up in (1, 2, 3):
        clear &= ~np.pad(solid, ((up, 0), (0, 0)))[:-up]

    return solid & clear
