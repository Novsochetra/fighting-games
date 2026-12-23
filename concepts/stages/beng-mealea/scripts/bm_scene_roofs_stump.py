"""The stump of a tower at the raiders' camp: the set piece's own stones from its top to its foot, gilded
where they look at the low sun and blue on their right third, every one with its dark joint; and the
stones that have slipped off it at the step up to the camp."""
import numpy as np
from PIL import Image

from bm_art import outlined
from bm_inks import MOSS, STONE
from bm_kit_matter import noise, ramp
from bm_scene_roofs_tones import lightness, toned

LINE = (20, 38, 58)
GILT = STONE['roof']
# the same stones out of the sun
SHADED = ramp('#14263a', '#1f3f5c', '#2f5a7a', '#44738f', '#5f8c9f', '#8aa79f', '#c4bd8f', '#ecd08a')
# the fire of the camp on what faces it
FIRELIT = ramp('#3a2a28', '#6b3f28', '#9a5a2a', '#c87f34', '#e8a344', '#f8c55e', '#ffe08c', '#fff0be')


def turned(shape):
    """0 where a stone looks at the sun, 1 where the stump turns away from it: a line that runs down it a
    third in from its right, in and out with the courses."""
    tall, wide = shape
    y, x = np.mgrid[0:tall, 0:wide]
    course = y // 7
    edge = wide * 0.5 + (y / tall) * wide * 0.2 + (course * 5 % 7) - 3

    return x > edge


def stump(whole):
    pixels = np.asarray(whole)
    step = np.clip((lightness(pixels) - 26) / 178 * 7.4, 0, 7).round().astype(int)
    away = turned(step.shape)
    out = np.zeros_like(pixels)
    out[..., :3] = np.where(away[..., None], SHADED[step], GILT[np.where(step > 5, 6, step + (step > 1))])

    row, column = np.mgrid[0:whole.height, 0:whole.width]
    warm = away & (column - (whole.height - row) * 0.35 > 60 + noise((whole.width, whole.height), (5, 4), 3) * 3)
    out[warm, :3] = FIRELIT[np.clip(step - 1, 0, 7)][warm]

    rgb = pixels[..., :3].astype(int)
    solid = pixels[..., 3] > 0
    green = (rgb[..., 1] > rgb[..., 2] + 40) & (rgb[..., 1] > rgb[..., 0] - 20) & (rgb[..., 1] > 110)
    moss = np.asarray(toned(whole, MOSS['roof'][1:6], 80, 200))
    out[green & solid] = moss[green & solid]
    out[..., 3] = np.where(solid, 255, 0)

    edge = solid & ~(np.pad(solid, 1)[1:-1, :-2] & np.pad(solid, 1)[1:-1, 2:])
    out[edge, :3] = LINE

    return Image.fromarray(out)


# what lies over the step: [left, top, right, foot, how light, how far it leans], the farther ones first
SLIPPED = ((14, 2, 34, 15, 4.4, 0.0), (1, 12, 19, 25, 4.0, 0.16), (17, 14, 37, 26, 3.6, -0.06), (32, 17, 45, 26, 3.4, 0.1))


def slipped():
    """Broken roof stones where the ridge steps up to the camp, each with its lit edge, a crack and its
    blue side, and dry grass that has found the joints between them."""
    wide, tall = 48, 28
    out = np.zeros((tall, wide, 4), np.uint8)
    for number, (left, top, right, foot, base, lean) in enumerate(SLIPPED):
        y, x = np.mgrid[0:tall, 0:wide]
        head = top + np.round((x - left) * lean)
        there = (x >= left) & (x < right) & (y >= head) & (y < foot)
        corner = (x - left) + (y - head) < 2
        corner |= (right - 1 - x) + (y - head) < 2 + number % 2 * 2
        there &= ~corner

        across = (x - left) / (right - left)
        tone = base + 0.6 - (y - head) / (foot - top) * 1.6 + noise((wide, tall), (5, 3), number) * 0.6
        tone = np.where(y < head + 2, 6.4, tone)
        crack = np.abs(x - left - (right - left) * 0.45 - np.round(np.sin(y * 0.9 + number) * 1.5)) < 0.6
        tone = np.where(crack & (y > head + 1) & (y < head + 8), 1, tone)
        steps = np.clip(tone.round(), 0, 7).astype(int)
        blue = across > 0.68 + (y % 3) * 0.02

        one = np.zeros_like(out)
        one[..., :3] = np.where(blue[..., None], SHADED[np.clip(steps - 1, 0, 7)], GILT[steps])
        one[..., 3] = np.where(there, 255, 0)
        lit = there & ~np.pad(there, ((0, 0), (1, 0)))[:, :-1]
        one[lit, :3] = GILT[6]

        stone = np.asarray(outlined(Image.fromarray(one), LINE))
        out[stone[..., 3] > 0] = stone[stone[..., 3] > 0]

    tufts(out, ((18, 14, 0), (35, 17, 4), (3, 12, 9)))

    return Image.fromarray(out)


def tufts(out, spots):
    for middle, foot, seed in spots:
        random = np.random.default_rng(seed)
        for blade in range(7):
            lean, high = (blade - 3) * 0.55, int(random.integers(4, 9))
            for up in range(high):
                x, y = middle + int(round(lean * up * 0.7)) + blade // 3, foot - up
                if 0 <= x < out.shape[1] and 0 <= y < out.shape[0]:
                    out[y, x] = (*MOSS['roof'][min(6, 2 + up * 4 // high + (blade < 3))], 255)
