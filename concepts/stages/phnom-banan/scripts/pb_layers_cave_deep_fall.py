"""The underground fall: its foot in the lake, the mist about it, and the frames of its water, each the
painted streaks a step further down.
"""
import numpy as np
from PIL import Image

from pb_layers_cave_air import swept
from pb_layers_cave_dark import slice_of
from pb_layers_cave_kit import cut, joined, mirrored, read

FALL_AT = 280
FRAMES, STEP = 16, 16
ACROSS, LONG = 40, 152
CLOUD = [(300, 289), (304, 284), (312, 281), (316, 272), (324, 270), (328, 262), (336, 266), (346, 258), (356, 252), (368, 256), (378, 244), (390, 234), (404, 228), (414, 238), (430, 240), (438, 228), (448, 232), (456, 244), (470, 242), (482, 250), (490, 264), (500, 268), (506, 278), (514, 282), (519, 289)]


def water(width):
    """The second lake from its far shore to the screen's foot: clean stretches of the painted water,
    each beginning on another beat."""
    clean = slice_of(362, 440, 286, 351)
    left = slice_of(150, 206, 298, 351)
    tall = Image.new('RGBA', (left.width, clean.height))
    tall.paste(clean.crop((0, 0, left.width, 12)), (0, 0))
    tall.paste(left, (0, 12))
    order = [clean, tall, mirrored(clean), clean, mirrored(tall), clean, tall, mirrored(clean), clean, tall, clean, clean]
    whole = order[0]
    for each in order[1:]:
        whole = joined(whole, each, 10)

    out = Image.new('RGBA', (width, whole.height + 8), whole.getpixel((4, whole.height - 1)))
    out.paste(whole.crop((0, 0, min(width, whole.width), whole.height)), (0, 0))

    return out


def mist():
    return swept(cut(read('cavern-deep', 624), CLOUD).crop((300, 226, 520, 290)))


def fall_frames():
    column = np.asarray(slice_of(416, 428, 38, 286)).copy()
    column = np.concatenate([column, column[:FRAMES * STEP - len(column)]])
    splash = np.asarray(slice_of(402, 442, 274, 291)).copy()
    white = splash[..., 0] > 0xc0
    out = np.zeros((LONG, ACROSS * FRAMES, 4), np.uint8)

    for beat in range(FRAMES):
        left = beat * ACROSS
        out[:LONG - 3, left + 14:left + 26] = np.roll(column, beat * STEP, axis=0)[:LONG - 3]
        foam = splash if beat % 4 < 2 else splash[:, ::-1]
        shown = white if beat % 4 < 2 else white[:, ::-1]
        place = out[LONG - 17:, left:left + ACROSS]
        place[shown] = foam[shown]

    # white water: the one thing in the cavern as pale as day
    solid = out[..., 3] > 0
    out[solid, :3] = np.round(out[solid, :3] * 0.62 + np.array([0xec, 0xf8, 0xf2]) * 0.38)

    return Image.fromarray(out, 'RGBA')
