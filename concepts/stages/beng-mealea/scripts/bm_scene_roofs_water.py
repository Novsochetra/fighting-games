"""The still water of the last gallery and what moves over it: the kerb it stands behind, glints, the blades
of the evening as they swell, and the row of pillars that her light goes by behind."""
import numpy as np
from PIL import Image

from bm_art import BACKDROPS, light
from bm_scene_fall_light import LEFT as FALL_LEFT, TOP as FALL_TOP
from bm_scene_fall_stones import block
from bm_scene_roofs_courses import COLD, EVENINGS
from bm_scene_roofs_flood import FLOOD
from bm_scene_roofs_last import BLADES, CRACK, END, LEAN, ROWS, TOP, WATER, bay, gap, rows_and_columns

# the screen's last row, how far under the water's line the kerb has its head, and how far the wall that holds
# the water at its end stands over it
DOWN, KERB, OVER = 216, 18, 7
# what is left of that wall, stone over stone: [left, top, right, foot] from the water's end and its line
STOP = ((0, -7, 7, 1), (-1, 0, 11, 8), (0, 7, 9, 14), (8, 9, 12, 17), (-2, 13, 9, 21), (0, 20, 12, 28), (8, 15, 12, 21))


def posts():
    """The nearer row of the pillars by itself, for her light to go by behind it."""
    x, y = rows_and_columns()
    pitch, thick, start, head, foot = ROWS[1][:5]
    place = (x - start) % pitch
    cap = (y < head + 3) | (y >= foot - 3)
    there = ((place < thick) | cap & ((place == thick) | (place == pitch - 1))) & (y >= head) & (y < WATER) & gap(x, y)
    whole_bay = np.asarray(bay()).copy()
    whole_bay[~there] = 0

    return Image.fromarray(whole_bay)


def edge(tall=DOWN - WATER, wide=END + 12):
    """The water again before the stones of the floor, the worn kerb it stands behind and the wall it ends at:
    from OVER rows above the water's line down."""
    seen = np.asarray(bay())[WATER - TOP:, :wide]
    rgb = np.tile(COLD[0], (tall, wide, 1))
    rgb[: seen.shape[0]] = seen[..., :3]
    kerb(rgb, wide)
    out = np.zeros((OVER + tall, wide, 4), np.uint8)
    out[OVER:, :END] = np.dstack([rgb.round(), np.full((tall, wide), 255)])[:, :END]
    stop(out)

    return Image.fromarray(out)


def stop(out):
    """The wall at the water's end, broken off a hand over its line."""
    laid = np.full((*out.shape[:2], 3), -1.0)
    for number, (left, top, right, foot) in enumerate(STOP):
        spot = (FALL_LEFT + END + left, FALL_TOP + OVER + top, FALL_LEFT + END + right, FALL_TOP + OVER + foot)
        block(laid, spot, COLD, 3.6 - top * 0.05, 77 + number)

    there = laid[..., 0] >= 0
    out[there, :3], out[there, 3] = laid[there].round(), 255


def kerb(rgb, wide):
    """One course of it and the head of the next, no joint over another, the upper one worn here and there."""
    random = np.random.default_rng(12)
    for start, top, foot, base in ((-4, KERB + 7, KERB + 14, 2.3), (-17, KERB, KERB + 8, 3.2)):
        column = start
        while column < wide:
            across = int(random.integers(17, 36))
            worn = int(random.integers(0, 2)) if top == KERB else 0
            first, last = max(column, 0), min(column + across, wide)
            spot = (FALL_LEFT + first, FALL_TOP + top + worn, FALL_LEFT + last, FALL_TOP + foot)
            block(rgb, spot, COLD, base + random.uniform(-0.3, 0.3), int(random.integers(1 << 20)))
            column += across - 1


def glints(beats=4):
    """Lines of light that run over the still water, gold about the ends of the blades."""
    frames = []
    for beat in range(beats):
        out = np.zeros((10, END, 4), np.uint8)
        random = np.random.default_rng(50 + beat)
        for _ in range(17):
            left, row, long = int(random.integers(26, END - 24)), int(random.choice([0, 0, 2, 3, 5, 7])), int(random.integers(3, 13))
            out[row, left:left + long] = (*FLOOD[6 - row // 3], 255)

        for start, half, _ in BLADES:
            middle = start + (WATER - CRACK) * LEAN + int(random.integers(-3, 4))
            for row, reach in ((0, half * 2.6), (2, half * 1.6), (5, half)):
                out[row, int(middle - reach):int(middle + reach)] = (*EVENINGS[3][7 - row // 2], 255)

        frames.append(Image.fromarray(out))

    return frames


def breathing():
    """What the blades swell by as the leaves outside let more of the sun through."""
    x, y = rows_and_columns()
    cover = np.zeros(x.shape)
    for start, half, full in BLADES:
        away = np.abs(x - start - (y - CRACK) * LEAN) / (half * 1.6 * (1 + (y - CRACK) / 90))
        cover = np.maximum(cover, np.clip(1.4 - away, 0, 1) * full)

    return light(cover * (y >= CRACK - 4) * (y < WATER + 2), (190, 136, 62), 0.42)


def crumbs():
    """What runs out from under the ridge, as far as the water."""
    return [Image.open(BACKDROPS / f'fx/trickle-{beat}.png').convert('RGBA').crop((0, 0, 11, 28)) for beat in range(4)]
