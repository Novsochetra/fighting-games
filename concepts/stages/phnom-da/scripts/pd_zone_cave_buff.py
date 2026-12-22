"""Flowstone as it is in a wet cave, not snow: its cream warmed to buff, iron run down it in streaks,
and a wet line of light down its lit side."""
import numpy as np

from pd_hill_kit import fewer_colours, picture_of, rgba
from pd_kit_matter import noise

BUFF = np.array([1.02, 0.95, 0.82])
RUST = np.array([150, 84, 44])
GREY = np.array([(62, 62, 72), (176, 182, 182)], float)
WET = np.array([236, 232, 214])


def buffed(picture, seed, streaks=0.08):
    """The pale stone toward buff (the darks keep their own colour), rust in thin runs from the top,
    and the first lit pixel of every row a wet highlight."""
    pixels = rgba(picture)
    height, width = pixels.shape[:2]
    solid = pixels[..., 3] > 0
    light = pixels[..., :3] @ np.array([0.3, 0.59, 0.11]) / 255
    pale = np.clip((light - 0.45) / 0.4, 0, 1)[..., None]
    pixels[..., :3] = pixels[..., :3] * (1 + (BUFF - 1) * pale)

    runs = noise((width, max(height, 16)), (2.2, 40), seed)[:height]
    fade = np.clip(1 - np.arange(height) / (height * 0.8), 0.25, 1)[:, None]
    rust = (runs > 1 - streaks * 6) & solid & (light > 0.3)
    pixels[rust, :3] += (RUST - pixels[rust, :3]) * (0.45 * fade[np.nonzero(rust)[0]])

    for y in range(height):
        lit = np.flatnonzero(solid[y] & (light[y] > 0.62))
        if len(lit) and y % 3:
            pixels[y, lit[0], :3] = WET

    return picture_of(pixels)


def day_lit(picture):
    """The great column by the crack: the day comes at it from the left, so its dark strand there is grey
    stone again, cold down its lit side, and all of it falls off into buff shade to the right."""
    pixels = rgba(picture)
    height, width = pixels.shape[:2]
    x = np.arange(width)[None]
    light = (pixels[..., :3] @ np.array([0.3, 0.59, 0.11]) / 255)[..., None]
    raised = GREY[0] + (GREY[1] - GREY[0]) * np.clip(light * 1.9, 0, 1)
    strand = np.clip((30 - x) / 9, 0, 1)[..., None] * np.clip((0.5 - light) / 0.2, 0, 1)
    pixels[..., :3] += (raised - pixels[..., :3]) * strand
    across = np.clip((x - 6) / (width - 16), 0, 1)[..., None]
    pixels[..., :3] *= np.array([0.9, 0.92, 0.95]) + (np.array([0.7, 0.66, 0.62]) - np.array([0.9, 0.92, 0.95])) * across

    return fewer_colours(picture_of(pixels), 26)


def rooted(picture, seed, deep=9):
    """A veil that comes out of the roof's joints, not off a level line: each fold begins where its stone ends."""
    pixels = rgba(picture)
    begins = np.round((noise((pixels.shape[1], 8), (8, 8), seed)[0] * 0.8 + 0.5) * deep)
    pixels[np.arange(pixels.shape[0])[:, None] < begins[None], 3] = 0

    return picture_of(pixels)
