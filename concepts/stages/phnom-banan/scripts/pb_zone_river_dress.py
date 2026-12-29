"""The Riverbank's own dressing, `dress/rb-*`: the raiders' works at the culvert and the toll camp, what grows out of the bank and what lies under the water. The table that
names them is `phnom-banan-dress-shore.js`, written by hand.

    PYTHONDONTWRITEBYTECODE=1 nice -n 10 ~/flux3-env/bin/python pb_zone_river_dress.py
"""
import numpy as np
from PIL import Image

from pb_art import BACKDROPS, save
from pb_dress_day_ordered import olive
from pb_dress_day_tools import calm, canvas, graded, lay, small, specks, trim
from pb_fit import folded
from pb_kit_day_tones import noise
from pb_zone_river_layers import parts


def keep(name, picture, colours=16):
    picture = trim(folded(specks(calm(picture), 3), colours))
    save(picture, f'dress/rb-{name}.png')

    return picture


def play(name, frames, colours=16):
    """Frames on one palette and one canvas, so that nothing but the motion changes."""
    wide, tall = frames[0].size
    strip = canvas(wide * len(frames), tall)
    for i, frame in enumerate(frames):
        lay(strip, frame, wide * i, 0)
    strip = folded(calm(strip), colours)
    for i in range(len(frames)):
        save(strip.crop((wide * i, 0, wide * (i + 1), tall)), f'dress/rb-{name}-{i}.png')


def weathered(name, index, factor, light=0.94, soft=0.8):
    piece = graded(calm(parts(name)[index]), (light, light, light), soft)

    return small(piece, factor=factor) if factor < 1 else piece


def works():
    crane = parts('camp-things')[2]
    post = trim(crane.crop((20, 0, crane.width, 51)))
    keep('crane', graded(calm(post), (0.92, 0.94, 0.96), 0.78))
    keep('kegs', weathered('camp-things', 1, 0.8))
    keep('dugout', weathered('bridge-boats', 1, 0.78, 0.86))
    keep('raider-boat', weathered('bridge-boats', 3, 0.52, 0.96, 0.9))


def cooking():
    """The pot on its three poles, the painted fire under it leaning and leaping."""
    whole = small(graded(calm(parts('camp-things')[5]), (0.98, 0.98, 0.98), 0.9), factor=0.62)
    pixels = np.asarray(whole)

    hot = (pixels[..., 0] > 200) & (pixels[..., 1] > 90) & (pixels[..., 2] < 150) & (pixels[..., 3] > 0)
    rows_on = np.arange(whole.height)[:, None]
    middle = np.abs(np.arange(whole.width)[None] - whole.width // 2) < 8
    hot &= (rows_on > whole.height * 0.66) & middle
    ys, xs = np.nonzero(hot)
    left, right, top, foot = xs.min(), xs.max(), ys.min(), ys.max()

    frames = []
    for i, tongues in enumerate(((5, 8, 4), (7, 6, 6), (4, 9, 5), (6, 7, 7))):
        frame = whole.copy()
        for tongue, tall in enumerate(tongues):
            flame(frame, (left + 1 + tongue * (right - left - 1) // 2, foot), tall, (i + tongue) % 2)
        frames.append(frame)

    play('cooking', frames)
    print('cooking', whole.size, 'fire at', ((left + right) // 2, (top + foot) // 2))


FLAME = ((198, 74, 34), (236, 132, 46), (252, 196, 82), (255, 240, 176))


def flame(out, root, tall, lean):
    x, foot = root
    for step in range(tall):
        share = step / tall
        half = round((1 - share) * 1.7)
        shift = round((lean * 2 - 1) * share * 1.6)
        for across in range(-half, half + 1):
            tone = 0 if share > 0.75 else 1 if abs(across) == half else 3 if share < 0.35 else 2
            spot = (x + across + shift, foot - step)
            if 0 <= spot[0] < out.width and 0 <= spot[1] < out.height:
                out.putpixel(spot, (*FLAME[tone], 255))


def green():
    for name, index, factor in (('fern', 0, 0.42), ('leafy', 1, 0.4), ('tuft', 2, 0.44)):
        piece = olive(calm(parts('front-plants')[index]))
        keep(name, small(graded(piece, (1.02, 1.0, 0.92), 0.78), factor=factor))
    vine = small(olive(calm(parts('front-plants')[7])), factor=0.5)
    keep('vine', graded(vine, (1.0, 0.98, 0.92), 0.8))


# under the water: dark to light
SUNK = ((24, 58, 54), (38, 78, 66), (62, 102, 78), (96, 130, 92), (138, 160, 112), (186, 196, 142))


def boulder(size, seed):
    """A river stone with the light on its upper left, its foot already in the dark."""
    wide, tall = size
    y, x = np.mgrid[0:tall, 0:wide]
    across, down = (x - (wide - 1) / 2) / (wide / 2), (y - tall) / tall
    rough = noise((max(wide, 8), max(tall, 8)), (7, 5), seed)[:tall, :wide] * 0.1
    inside = np.abs(across) ** 2.6 + np.abs(down) ** 2.2 + rough < 1
    light = 3.4 - across * 1.5 - (down + 1) * 3.4 + rough * 6
    tones = np.clip(light.round(), 0, 5).astype(int)
    out = np.zeros((tall, wide, 4), np.uint8)
    out[inside, :3] = np.array(SUNK)[tones][inside]
    out[inside, 3] = 255

    return Image.fromarray(out)


def heap(size, stones_in):
    out = canvas(*size)
    for i, (x, wide, tall) in enumerate(stones_in):
        lay(out, boulder((wide, tall), 90 + i * 7 + wide), x, size[1] - tall)

    return out


WEED = ((22, 58, 50), (44, 84, 58), (82, 116, 66), (128, 150, 84))


def weeds():
    """Ribbon weed leaning with the stream, its tips drifting to and fro."""
    frames = []
    for i in range(6):
        out = np.zeros((18, 34, 4), np.uint8)
        for blade, (x, tall) in enumerate(((5, 11), (8, 15), (11, 12), (15, 16), (19, 13), (22, 9))):
            swing = np.sin(i / 6 * 2 * np.pi + blade * 0.8)
            for step in range(tall):
                share = step / tall
                column = round(x + share * 6 + swing * share * 2.2)
                tone = 0 if step < 2 else 1 if share < 0.5 else 2 if share < 0.85 else 3
                out[17 - step, column] = (*WEED[tone], 255)
                if share < 0.7:
                    out[17 - step, column + 1] = (*WEED[max(0, tone - 1)], 255)
        frames.append(Image.fromarray(out))
    play('weed', frames)


def drowned():
    keep('stones-a', heap((58, 13), ((0, 12, 6), (8, 26, 12), (30, 17, 8), (44, 13, 5))))
    keep('stones-b', heap((40, 10), ((0, 20, 9), (17, 11, 5), (28, 12, 7))))
    keep('stones-c', heap((76, 15), ((0, 15, 7), (12, 18, 10), (34, 30, 14), (60, 15, 6))))
    weeds()
    jar = Image.open(BACKDROPS / 'dress' / 'clay-pot.png').convert('RGBA')
    keep('sunk-pot', graded(jar, (0.42, 0.72, 0.62), 0.6))


if __name__ == '__main__':
    works()
    cooking()
    green()
    drowned()
