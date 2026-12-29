"""The sky and the river behind the Sangker bridge, `br-plate`: the afternoon an hour on from the
Riverbank's, teal going over into cream gold, its clouds lit from under; and the river in steps of
value: the far shine, jade, olive, and deep teal before the bridge, with the sun's road on it."""
import numpy as np
from PIL import Image

from pb_art import pieces, save
from pb_layers_day_kit import LIGHT, art, folded, mix, ramp, rgb
from pb_layers_day_shore import distant_hills
from pb_layers_day_sky import graded_sky
from pb_layers_day_water import HORIZON, strokes_of

LATER = [(0, '#5f9fae'), (28, '#74aeb2'), (50, '#97bfb0'), (68, '#bfcfa6'), (84, '#e4d79f'), (97, '#f6dc9c'), (108, '#fde9b4')]
WATER = [(108, '#f4e6b4'), (112, '#dcdcae'), (118, '#bccda2'), (128, '#9cb890'), (142, '#7fa280'), (158, '#648b72'),
         (176, '#4d7466'), (196, '#3a5f59'), (216, '#2c4d4c')]
GLINT, SHINE, DEEP = '#fff3c0', '#f2dfa0', '#2f5a56'
# the column the low sun's road lies on, and how wide it is at the horizon and at the screen's foot
ROAD, WIDE = 118, (26, 104)


def heap(index):
    """One of the two ordered clouds, cream on its left and gold from below, off its own sky."""
    values = np.asarray(art('sky-gold', 304, keyed=False, colours=32)).copy()
    red, blue = values[..., 0].astype(int), values[..., 2].astype(int)
    values[(red < blue + 14) | (red < 196)] = 0
    # under this lies the gold of the horizon itself
    values[round(values.shape[0] * 0.6):] = 0
    found = sorted(pieces(Image.fromarray(values, 'RGBA'), gap=2, smallest=200), key=lambda one: -one.width)

    return found[index]


def streaks(width, chance):
    """Thin gold bars of cloud low over the plain, each of a few level runs."""
    out = np.zeros((HORIZON, width, 4), np.uint8)
    for x, row, long in ((8, 88, 70), (120, 80, 46), (196, 91, 84), (300, 84, 40), (392, 90, 72), (58, 95, 60), (270, 97, 70)):
        for step in range(3):
            left, wide = x + int(chance.integers(-9, 10)) + step * 6, max(8, long - step * 14)
            out[row + step - 1, max(0, left):left + wide] = (*rgb('#ffe2a0' if step < 2 else '#f6c987').astype(int), 255)

    return Image.fromarray(out, 'RGBA')


def ranges(width):
    """The far hills of the painted valley, the farther the nearer to the light behind them."""
    hills = np.asarray(distant_hills().crop((70, 0, 70 + width, 34))).astype(float)
    light = hills[..., :3] @ LIGHT
    low, high = np.percentile(light[hills[..., 3] > 0], [5, 95])
    share = np.clip((light - low) / (high - low), 0, 1)[..., None]
    hills[..., :3] = mix(np.broadcast_to(rgb('#7ea9a4'), hills[..., :3].shape), rgb('#d9d6ac'), share)

    return Image.fromarray(hills.round().astype(np.uint8), 'RGBA')


def sky(width):
    chance = np.random.default_rng(12)
    tones = graded_sky(width, LATER, steps=15)
    out = Image.fromarray(np.dstack([tones, np.full((HORIZON, width), 255)]).round().astype(np.uint8), 'RGBA')
    out.alpha_composite(streaks(width, chance))
    for index, x, y in ((0, 62, 40), (1, 372, 52)):
        out.alpha_composite(heap(index), (x, y))
    out.alpha_composite(ranges(width), (0, HORIZON - 31))

    return np.asarray(out)[..., :3].astype(float)


def strokes(width, rows, seed):
    """The painted river's strokes with no upright line where its 128 columns begin again."""
    wide = strokes_of(width * 2, rows, seed)
    chance = np.random.default_rng(seed + 9)

    return np.stack([wide[row, start:start + width] for row, start in enumerate(chance.integers(0, width, rows))])


def river(width, seed=31):
    rows = 216 - HORIZON
    tones = strokes(width, rows, seed)
    colours, chance = ramp(WATER), np.random.default_rng(seed)
    out = np.zeros((rows, width, 3))
    for row in range(rows):
        near, base = row / rows, colours(row + HORIZON)
        out[row] = base
        out[row, tones[row] == -1] = mix(base, rgb(DEEP), 0.16 + 0.26 * near)
        out[row, tones[row] == 1] = mix(base, rgb('#dce6b8'), 0.24 - 0.08 * near)
        away = np.abs(np.arange(width) - ROAD) / (WIDE[0] + (WIDE[1] - WIDE[0]) * near)
        lit = np.clip(1.2 - away, 0, 1)
        shine = (tones[row] >= 1) & (chance.random(width) < lit * 0.9)
        out[row, shine] = mix(base, rgb(SHINE), 0.62 - 0.2 * near)
        glint = (tones[row] == 2) & (chance.random(width) < 0.12 + lit * 0.8)
        out[row, glint] = mix(base, rgb(GLINT), 0.88)

    return out


def plate(width=470):
    whole = np.vstack([sky(width), river(width)])

    return folded(Image.fromarray(whole.round().astype(np.uint8)).convert('RGBA'), 48)


if __name__ == '__main__':
    save(plate(), 'br-plate.png')
