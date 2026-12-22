"""The raiders' roped stage that hauls him up the last wall."""
import numpy as np

from pd_art import painting
from pd_dress_hill_lift import without_blush, without_strays
from pd_dress_hill_tone import toned
from pd_kit_matter import ramp
from pd_rides_rope import HEMP, on

STAGE_WIDE = 58
BEAM = ramp('#1f1519', '#33232a', '#4a3230', '#64463a', '#80603f', '#a88350')


def warm_beam(body):
    """The painted beam under the planks and its two blocks are grey as stone: as old timber instead,
    each tone in its own place."""
    red, green, blue = (body[..., i].astype(int) for i in range(3))
    grey = (body[..., 3] > 0) & ((red - blue < 34) | (green > red - 10))
    light = body[..., :3] @ np.array([0.3, 0.59, 0.11])
    out = body.copy()
    out[grey, :3] = BEAM[np.clip((light[grey] - 14) / 24, 0, 5).round().astype(int)]

    return out


def block():
    """The wooden block the stage's ropes are made fast to: one rounded cheek, its rim lit on the upper
    left, the axle a dark pin. Tones of `BEAM` from 1, 0 is clear."""
    y, x = np.mgrid[0:9, 0:9]
    far = np.maximum(np.hypot(x - 4, (y - 4) * 0.94), np.abs(x - 4) * 1.08)
    tones = np.where(far < 4.5, 5 - (x + y > 7).astype(int), 0)
    rim = (far >= 3.3) & (far < 4.5)
    tones[rim] = np.where((x + y)[rim] < 7, 6, 1)
    tones[4, 4] = tones[4, 5] = tones[5, 4] = 1

    return tones


def stage():
    """A deck of planks on a bamboo beam, hung by two ropes from a block, its far rail behind him."""
    deck = without_strays(without_blush(painting('hoist-r2b', None, 24)))
    deck = toned(deck, 'raid')
    pixels = np.asarray(deck.crop(deck.getbbox()))
    tall = 82
    canvas = np.zeros((tall, STAGE_WIDE, 4), np.uint8)
    left = pixels[60:, : STAGE_WIDE // 2]
    right = pixels[60:, pixels.shape[1] - STAGE_WIDE // 2 :]
    body = np.concatenate([left, right], 1)
    for side in (0, 1):
        foot = 4 if side == 0 else STAGE_WIDE - 7
        for y in range(6, tall - body.shape[0] + 12):
            share = (y - 6) / (tall - body.shape[0] + 6)
            x = round(STAGE_WIDE / 2 - 1 + (foot - STAGE_WIDE / 2 + 1) * share)
            canvas[y, x : x + 3] = [(*HEMP[tone].astype(int), 255) for tone in ((0, 3, 0) if (y // 2) % 2 else (0, 4, 1))]
    on(canvas, warm_beam(body), 0, tall - body.shape[0])
    canvas[0:9, STAGE_WIDE // 2 - 5 : STAGE_WIDE // 2 + 4][block() > 0] = np.insert(BEAM, 3, 255, 1)[block()[block() > 0] - 1]

    return canvas
