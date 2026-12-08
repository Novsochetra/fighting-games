"""Bokor's painted light and fog tide, as the game's `fx` pictures (assets/backdrops/bokor/fx/).

Light is drawn added onto the picture, so each light here is its colour with a cover that falls
off softly and then breaks into an ordered dither over its last third, never a hard rim: a lamp's
round halo, the cone and floor pool under a wall lamp or the chandelier, and daylight falling
through the cellar vault's holes, wider at its foot and brightest on the floor. The fog tide is
the painted bank (`bk-fx-fog-wall-b`) with its tongues along the ground, at the cover its densest
part may have so the level shows through, and the four frames of fog parting round a raider.
"""
import numpy as np
from PIL import Image
from scipy import ndimage

from bk_cut import array, glow, light_pieces, picture, trimmed

AMBER = (255, 186, 104)
CANDLE = (255, 160, 80)
DAY = (196, 222, 226)
LEVELS = 7
BAYER = np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]) / 16


def dithered(cover):
    height, width = cover.shape
    threshold = np.tile(BAYER, (height // 4 + 1, width // 4 + 1))[:height, :width]

    return np.floor(cover * LEVELS + threshold) / LEVELS


def lit(cover, colour, rim):
    # dithered only where the `rim` mask is, never a stipple inside the light
    cover = np.clip(cover, 0, 1)
    cover = np.where(rim, dithered(cover), cover)
    out = np.zeros((*cover.shape, 4))
    out[..., :3] = colour
    out[..., 3] = cover * 255

    return picture(out)


def soft(distance):
    return np.clip(1 - distance, 0, 1) ** 1.6


def halo(size, colour, peak=1.0):
    rows, columns = np.mgrid[0:size, 0:size] + 0.5
    distance = np.hypot(columns - size / 2, rows - size / 2) / (size / 2)

    return lit(soft(distance) * peak, colour, distance > 0.66)


def beam(width, height, top, foot, colour, strength=0.2, pool=(60, 14, 0.7)):
    rows, columns = np.mgrid[0:height, 0:width] + 0.5
    share = rows / height
    half = (top + (foot - top) * share) / 2
    across = np.abs(columns - width / 2)
    inside = across < half
    body = np.where(inside, strength * np.clip(share * 1.6 - 0.4, 0, 1), 0)
    body *= np.clip((half - across) / 3, 0.35, 1)
    rim = inside & (across > half - 3)
    pool_width, pool_height, pool_alpha = pool
    distance = np.hypot((columns - width / 2) / (pool_width / 2), (rows - (height - pool_height / 2)) / (pool_height / 2))
    floor = pool_alpha * soft(distance)

    return lit(np.maximum(body, floor), colour, rim)


def flipped(image):
    return image.transpose(Image.Transpose.FLIP_TOP_BOTTOM)


def lights():
    return {
        'halo-amber': halo(48, AMBER),
        'halo-candle': halo(28, CANDLE),
        'pool-lamp': beam(64, 88, 10, 44, AMBER),
        'pool-chandelier': beam(88, 104, 18, 64, AMBER, pool=(72, 16, 0.8)),
        'shaft-day': beam(84, 200, 36, 64, DAY, strength=0.2, pool=(72, 16, 0.6)),
        'shaft-day-short': beam(84, 132, 36, 60, DAY, strength=0.16, pool=(72, 14, 0.42)),
        # the attic's lamp glowing up out of the roof's skylight well, a cone turned upward
        'glow-up': flipped(beam(72, 64, 20, 64, DAY, strength=0.2, pool=(64, 10, 0.3))),
    }


def fog_paint(image, cover):
    # the bank thins upward, so the level shows through it
    values = array(image)
    values[..., :3] = values[..., :3] * 0.8 + 255 * 0.2
    height, width = values.shape[:2]
    thinning = np.linspace(0.5, 1, height)[:, None]
    # the thin streaks ahead of each row's dense body fade out, so the billows lead and no
    # straight upright edge shows
    dense = ndimage.uniform_filter(values[..., 3], size=11) > 0.55 * values[..., 3].max()
    starts = np.where(dense.any(axis=1), dense.argmax(axis=1), width)[:, None]
    columns = np.arange(width)[None, :]
    lead = np.clip((columns - starts + 24) / 24, 0, 1)
    values[..., 3] = np.clip(values[..., 3] * 1.25, 0, 255) * cover * thinning * lead

    return picture(values)


def tide():
    bank = glow('bk-fx-fog-wall-b', 504 / 1568)
    plain = glow('bk-fx-fog-wall', 504 / 1568)
    parts = [trimmed(piece.convert('RGBA')) for piece in light_pieces('bk-fx-fog-part', 0.15)][:4]
    parting = {}
    for i, part in enumerate(parts):
        values = array(part)
        values[..., 3] = values[..., :3].max(axis=2) * 0.8
        parting[f'tide-part-{i}'] = picture(values)

    return {
        'tide-bank': fog_paint(bank, 0.68),
        'tide-bank-back': fog_paint(plain, 0.26),
        **parting,
    }


def fx():
    return {**lights(), **tide()}
