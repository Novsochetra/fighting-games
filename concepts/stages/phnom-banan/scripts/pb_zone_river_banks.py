"""What breaks the Riverbank's clay faces: great roots that come down from the turf and grip them, heaps of
river stones at their feet, half in the water; and the raiders' jute sacks and the wading buffalo, whose
shared pictures are too cold and too black for this scene.

    PYTHONDONTWRITEBYTECODE=1 nice -n 10 ~/flux3-env/bin/python pb_zone_river_banks.py
"""
import numpy as np
from PIL import Image

from pb_art import BACKDROPS, save
from pb_dress_day_tools import canvas, lay
from pb_fit import folded
from pb_kit_day_tones import noise
from pb_layers_day_kit import aired
from pb_zone_river_dress import keep, play

BARK = np.array([(34, 28, 26), (62, 42, 32), (96, 66, 44), (132, 94, 60), (168, 126, 82), (204, 164, 110), (232, 200, 146)], float)


def through(points, tall):
    """The middle of a root for every row from the first of `points` to the last, on a smooth bend."""
    xs, ys = (np.array(values, float) for values in zip(*points))
    rows = np.arange(round(ys[0]), min(round(ys[-1]) + 1, tall))
    slopes = np.gradient(xs, ys)
    out = np.zeros(len(rows))
    for i in range(len(xs) - 1):
        inside = (rows >= ys[i]) & (rows <= ys[i + 1])
        long = ys[i + 1] - ys[i]
        share = (rows[inside] - ys[i]) / long
        out[inside] = ((2 * share**3 - 3 * share**2 + 1) * xs[i] + (share**3 - 2 * share**2 + share) * long * slopes[i]
                       + (-2 * share**3 + 3 * share**2) * xs[i + 1] + (share**3 - share**2) * long * slopes[i + 1])

    return rows, out


def lay_root(out, points, wides, seed):
    """One root down the picture: round, lit from the upper left, its bark in long strands, a dark line
    where it leaves the wall and its shade on the wall to the right of it."""
    grain = np.random.default_rng(seed).uniform(0, 6.28)
    rows, middle = through(points, len(out))
    steep = np.abs(np.gradient(middle))
    for step, row in enumerate(rows):
        share = step / max(1, len(rows) - 1)
        wide = wides[0] + (wides[1] - wides[0]) * share**0.8
        # one that runs aslant is cut wider by a row
        half = wide / 2 * np.hypot(1, min(steep[step], 2.4)) * (1 + 0.1 * np.sin(step * 0.55 + grain))
        left, right = round(middle[step] - half), round(middle[step] + half - 0.6)
        for column in range(max(0, left - 1), min(out.shape[1], right + 3)):
            if column > right + 1:
                if out[row, column, 3] == 0:
                    out[row, column] = (30, 26, 24, 96)
            elif column > right:
                out[row, column] = (*BARK[0], 255)
            elif column < left:
                if out[row, column, 3] > 0:
                    out[row, column] = (*BARK[0], 255)
            else:
                across = 0.2 if right == left else (column - left) / (right - left)
                out[row, column] = (*BARK[bark(across, step, grain, share)], 255)


def bark(across, step, grain, share):
    tone = 5.5 - across * 3.8 - share * 0.9
    tone += 0.9 * (np.sin(across * 6 + step * 0.13 + grain) > 0.7) - 0.9 * (np.sin(across * 8 - step * 0.09 + grain) < -0.75)

    return int(np.clip(round(tone), 1, 6))


# the great root of the rain tree, over the den's brow and down the pillar beside it: the points each
# passes through and how wide it is at both ends, back to front
GREAT = (
    (((58, 26), (72, 38), (77, 56), (74, 74), (80, 96)), (4, 1.5)),
    (((44, 22), (40, 40), (32, 56), (30, 74), (23, 92)), (4, 1.5)),
    (((2, 0), (12, 7), (26, 13), (42, 19), (54, 27), (60, 42), (56, 60), (60, 78), (66, 97)), (8, 3)),
    (((36, 16), (47, 28), (47, 44), (42, 62), (45, 80), (40, 95)), (5, 2)),
    (((57, 50), (64, 60), (66, 72), (72, 84)), (3, 1)),
)
LESS = (
    (((30, 0), (22, 10), (24, 24), (17, 38), (18, 50)), (3, 1)),
    (((16, 0), (14, 12), (7, 22), (9, 34), (4, 46)), (4, 1)),
    (((13, 14), (18, 24), (15, 34)), (2, 1)),
)


def bank_roots():
    for name, size, spec in (('great', (90, 98), GREAT), ('less', (36, 52), LESS)):
        out = np.zeros((size[1], size[0], 4), np.uint8)
        for i, (points, wides) in enumerate(spec):
            lay_root(out, points, wides, 411 + 17 * i)
        save(folded(Image.fromarray(out), 16), f'dress/rb-roots-{name}.png')


MOSS = ((58, 74, 40), (92, 104, 48), (134, 140, 62), (182, 176, 88), (220, 208, 128))
ROCK = np.array([(28, 44, 42), (52, 64, 56), (84, 92, 76), (122, 124, 100), (164, 160, 128), (196, 188, 150), (220, 210, 172)], float)


def stone(size, seed, mossy):
    """A river stone in five flat planes, moss on its head."""
    wide, tall = size
    y, x = np.mgrid[0:tall, 0:wide]
    across, down = (x + 0.5) / wide * 2 - 1, (y + 0.5) / tall * 2 - 1
    rough = noise((32, 32), (9, 7), seed)[:tall, :wide]
    inside = np.abs(across) ** 2.5 + np.abs(down) ** 2.3 + rough * 0.14 < 0.98

    plane = 3.3 - across * 1.7 - down * 1.9 + rough * 0.9
    plane -= 1.1 * ((across + down * 0.6 + rough * 0.3) > 0.45)
    tones = np.clip(np.round(plane), 0, 6).astype(int)
    rim = inside & ~(np.roll(inside, -1, 0) & np.roll(inside, -1, 1))
    tones = np.where(rim, np.minimum(tones, 1), tones)

    out = np.zeros((tall, wide, 4), np.uint8)
    out[inside, :3] = ROCK[tones][inside]
    out[inside, 3] = 255

    if mossy:
        head = inside & (down < -0.28 + rough * 0.34 + 0.12 * np.sin(x * 1.3 + seed))
        green = np.clip(np.round(3 - across * 1.2 - (down + 0.6) * 3.4), 0, 4).astype(int)
        out[head, :3] = np.array(MOSS)[green][head]

    return Image.fromarray(out)


HEAPS = {
    'a': ((58, 24), ((34, 6, 22, 15, 1), (4, 9, 24, 16, 1), (22, 2, 22, 20, 0), (0, 17, 12, 8, 0), (44, 15, 14, 10, 0), (17, 17, 13, 8, 1))),
    'b': ((40, 18), ((14, 1, 22, 16, 1), (0, 7, 18, 12, 0), (28, 9, 12, 9, 0), (11, 12, 10, 6, 1))),
    'c': ((74, 22), ((2, 8, 20, 14, 0), (16, 1, 26, 20, 1), (38, 7, 22, 15, 0), (56, 11, 17, 11, 1), (32, 15, 12, 7, 0), (8, 15, 12, 7, 1))),
}


def heaps():
    for name, (size, laid) in HEAPS.items():
        out = canvas(*size)
        for i, (x, y, wide, tall, mossy) in enumerate(laid):
            lay(out, stone((wide, tall), 61 + 13 * i + wide, mossy), x, y)
        # they stand in the river: their feet are wet and dark
        pixels = np.asarray(out).astype(float)
        for row in range(size[1]):
            wet = np.clip((row - size[1] + 9) / 9, 0, 1) * 0.5
            pixels[row, :, :3] = pixels[row, :, :3] * (1 - wet) + np.array((26, 60, 56)) * wet
        save(folded(Image.fromarray(pixels.round().astype(np.uint8)), 16), f'dress/rb-rocks-{name}.png')


JUTE = np.array([(48, 36, 28), (84, 62, 42), (124, 94, 60), (162, 128, 82), (196, 162, 108), (224, 196, 142), (244, 226, 180)], float)


def jute():
    """The rice sacks in jute, by the light and dark of the shared picture."""
    picture = np.asarray(Image.open(BACKDROPS / 'dress' / 'rice-sacks.png').convert('RGBA')).astype(float)
    light = picture[..., :3] @ (0.3, 0.59, 0.11)
    solid = picture[..., 3] > 0
    order = np.clip((light - 34) / (light[solid].max() - 34), 0, 1) ** 0.86 * 6
    out = np.zeros_like(picture)
    out[..., :3] = JUTE[np.round(order).astype(int)]
    red = solid & (picture[..., 0] > picture[..., 2] + 60)
    out[red, :3] = (150, 58, 40)
    out[..., 3] = solid * 255
    keep('sacks', Image.fromarray(out.astype(np.uint8)))


def buffalo():
    """Wet hides in the far water: slate, with the sky on their backs."""
    for name, source, count in (('wader', 'dress/buffalo-wading', 4), ('calf', 'fx/air-calf', 2)):
        frames = []
        for i in range(count):
            piece = Image.open(BACKDROPS / f'{source}-{i}.png').convert('RGBA')
            pixels = np.asarray(piece).astype(float)
            pixels[..., :3] = np.minimum(255, pixels[..., :3] * 1.25 + (30, 32, 30))
            frames.append(aired(Image.fromarray(pixels.round().astype(np.uint8)), '#cfe0d8', 0.12, 16))
        play(name, frames)


def chute():
    """The stones the trough's overflow has washed bare on the bank's face, slick and dark."""
    out = canvas(34, 50)
    laid = ((6, 0, 20, 10), (3, 8, 16, 11), (17, 7, 14, 12), (7, 17, 21, 12), (2, 26, 15, 11), (16, 27, 16, 12), (6, 36, 22, 13))
    for i, (x, y, wide, tall) in enumerate(laid):
        lay(out, stone((wide, tall), 200 + 11 * i, i in (1, 5)), x, y)
    pixels = np.asarray(out).astype(float)
    pixels[..., :3] = pixels[..., :3] * (0.5, 0.62, 0.6) + (6, 16, 14)
    keep('chute', Image.fromarray(pixels.round().astype(np.uint8)))


if __name__ == '__main__':
    bank_roots()
    heaps()
    chute()
    jute()
    buffalo()
