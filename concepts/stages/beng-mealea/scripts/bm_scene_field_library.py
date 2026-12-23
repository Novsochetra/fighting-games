"""The heart of the third screen: the small library, whole, after library.png, its plinth sunk behind the
terrace so its floor is the road's. In its openings a deep green room, a candle's light in the doorway."""
from pathlib import Path

import numpy as np
from PIL import Image

from bm_art import graded, onto, palette_of, snapped
from bm_glow import threshold
from bm_kit_matter import ramp
from bm_scene_field_light import struck, sunlit
from bm_scene_field_tones import in_tones, lightness, stretched

SHEET = Path(__file__).resolve().parents[1] / 'chatgpt/library.png'
ROOM = ramp('#1f4440', '#28524a', '#33604f')
# the noon on its stone, no brighter than sandstone is: the white is left for the candles
SUNLIT = ramp('#25443a', '#3f5a48', '#5f7048', '#867f4a', '#ad9450', '#cdb15e', '#e4ca79', '#f0dd98')
CANDLE = ramp('#3f5a44', '#6b6a3c', '#a87c36', '#dba445')
DEEP = ramp('#0f2d2e', '#17403f', '#22534e', '#30675b', '#497c64')
# (left, top, right, bottom) of its openings in the painting put on 256 columns
WINDOWS = [(40, 94, 82, 120), (172, 94, 216, 120)]
DOOR = (112, 86, 144, 133)
# where its upper left corner stands in the zone
AT = (672, 26)
# its plinth goes down behind the terrace: the picture ends just under the road, or its pale stone would show in the
# chinks of the rubble under it
SUNK = 154


def room(size):
    width, height = size
    out = np.zeros((height, width, 4), np.uint8)
    out[..., 3] = 255
    y, x = np.mgrid[0:height, 0:width]
    stones = ((y // 8) + ((x + 5 * ((y // 8) % 2)) // 11)) % 3
    out[..., :3] = ROOM[np.where((y % 8 == 0) | ((x + 5 * ((y // 8) % 2)) % 11 == 0), 0, 1 + (stones == 2))]

    return out


def doorway(size):
    """The room behind the door: a second frame in it, and past that its back wall, which the candles on the sill light
    from below, in steps. Over them it is as dark as a room without a window."""
    width, height = size
    y, x = np.mgrid[0:height, 0:width]
    side = np.minimum(x, width - 1 - x)
    course = y // 7
    joint = (y % 7 == 0) | ((x + 6 * (course % 2)) % 12 == 0)
    near = 1 - np.hypot((x - width / 2) / (width * 0.62), (y - height + 5) / (height * 0.7))
    step = np.floor(near * 5.2 + threshold(height, width) * 0.7 - 0.6)
    out = DEEP[np.where(joint, 0, 1 + (near > 0.1) + ((course * 5 + x // 12) % 3 == 0))]
    for level in range(4):
        out[(step == level + 1) & ~(joint & (level < 3))] = CANDLE[level]

    # the second frame stands before that wall: its inner edges have the candles, its faces have not
    frame = (side < 7) | (y < 15)
    out[frame] = DEEP[np.where((side == 3) | (y == 10), 0, 1)][frame]
    edge = (side == 6) & (y >= 15)
    out[edge] = np.where((y > height * 0.55)[..., None], CANDLE[2], DEEP[4])[edge]
    out[(y == 14) & (side >= 6)] = DEEP[3]

    return np.dstack([out, np.full((height, width), 255)]).astype(np.uint8)


def in_the_noon(image, hit):
    """Where the beam falls the stone turns gold by its own light and shade, so the carving keeps its form."""
    pixels = np.asarray(image.convert('RGBA')).copy()
    gold = in_tones(stretched(lightness(pixels), 34, 240), SUNLIT)
    red, green = pixels[..., 0].astype(int), pixels[..., 1].astype(int)
    # its moss stays green
    hit = hit & (pixels[..., 3] > 0) & ((green - red < 6) | (red < 90))
    pixels[hit, :3] = gold[hit]

    return Image.fromarray(pixels)


def library():
    whole = graded(snapped(SHEET, width=256), multiply=(1.03, 1.02, 0.95))
    pixels = np.asarray(whole).copy()
    inside = np.zeros((*pixels.shape[:2], 4), np.uint8)
    for box, inner in [*((box, room) for box in WINDOWS), (DOOR, doorway)]:
        left, top, right, bottom = box
        part = pixels[top:bottom, left:right]
        clear = part[..., 3] == 0
        part[clear] = inner((right - left, bottom - top))[clear]
        if box == DOOR:
            inside[top:bottom, left:right][clear] = part[clear]

    box = Image.fromarray(pixels).getbbox()
    out, inside = Image.fromarray(pixels).crop(box), Image.fromarray(inside).crop(box)
    out = out.crop((0, 0, out.width, SUNK - AT[1]))
    hit = struck(out.size, *AT, 'library')
    out = in_the_noon(sunlit(out, hit, shade=0.86), hit)
    # the noon stops at its sill: behind that is only what its candles light
    out.alpha_composite(inside.crop((0, 0, *out.size)))

    return onto(out, palette_of([out], 42))
