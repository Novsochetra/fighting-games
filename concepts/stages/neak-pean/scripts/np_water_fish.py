"""The fish of the clear water, all facing right: olive-gold carp in the water's
own colours with teal for their dark lines (np_air_life.py saves these under their old names,
`fx/air-<name>-0..3`), and the small ones out of `rework/o-fish-small`, each kind in four pictures: straight,
its tail swung toward us, away from us, and the fish turning round.

    fx/fry-barb-0..3     what a shoal of the living layers is made of
    fx/air-fry-0..3      a small one that swims alone, in the four beats of its tail
    fx/shoal-fish-0..11  the shoals of the clear water: four of a half-grown barb, of a small one, of a slim one
"""
import numpy as np
from PIL import Image

from np_art import MISSION, painting, pieces, trimmed
from np_fit import folded, shrunk

FLIP = Image.Transpose.FLIP_LEFT_RIGHT
LIGHT = np.array([0.3, 0.59, 0.11])
LEVELS = [30, 84, 132, 176, 224]
OLIVE = [(26, 82, 80), (74, 108, 74), (146, 146, 80), (206, 190, 112), (240, 232, 178)]
# the small fish: how many game pixels the whole painting is wide for each kind, its row there, and in which
# of the four pictures its tail beats once to each side
SMALL = {'barb': (171, 2), 'half-grown': (134, 2), 'small': (104, 2), 'slim': (112, 1)}
ROWS, POSES, COLOURS = 3, 4, 18
BEATS = (0, 1, 0, 2)


def on_ramp(fish, ramp, lift=0):
    pixels = np.asarray(fish.convert('RGBA')).copy()
    light = pixels[..., :3] @ LIGHT + lift
    for part in range(3):
        pixels[..., part] = np.interp(light, LEVELS, [tone[part] for tone in ramp])

    pixels[pixels[..., 3] == 0] = 0

    return Image.fromarray(pixels)


def tail_beat(fish, lift, share=0.34):
    """The fish with the hind `share` of it a pixel up or down: it faces right, its tail is left."""
    pixels = np.asarray(fish)
    out = np.zeros((fish.height + 2, fish.width, 4), np.uint8)
    cut = max(2, round(fish.width * share))
    out[1 + lift : 1 + lift + fish.height, :cut] = pixels[:, :cut]
    out[1 : 1 + fish.height, cut:] = pixels[:, cut:]

    return Image.fromarray(out)


def swimming(name, fish):
    return {f'{name}-{i}': tail_beat(fish, lift) for i, lift in enumerate((0, 1, 0, -1))}


def swimmers():
    cuts = pieces(painting('life-fish-r2'))
    carp = cuts[1].transpose(FLIP)
    small = lambda cut, width, colours: trimmed(shrunk(folded(cut, colours), width=width))

    return {
        **swimming('air-carp', on_ramp(small(carp, 21, 10), OLIVE, -8)),
        **swimming('air-carp-small', on_ramp(small(carp, 14, 8), OLIVE, -14)),
        **{f'air-fry-{i}': small_fish('small')[pose] for i, pose in enumerate(BEATS)},
    }


def small_fish(kind):
    """Its four pictures on canvases of one size, its nose on the same column: only the tail comes and goes."""
    wide, row = SMALL[kind]
    sheet = painting(str(MISSION / 'chatgpt/rework/o-fish-small.png'), width=wide, colours=COLOURS)
    tall, across = sheet.height / ROWS, sheet.width / POSES
    band = [sheet.crop((round(across * i), round(tall * row), round(across * (i + 1)), round(tall * (row + 1)))) for i in range(POSES)]
    boxes = [cell.getchannel('A').getbbox() for cell in band]
    top, foot = min(box[1] for box in boxes), max(box[3] for box in boxes)
    size = max(box[2] - box[0] for box in boxes)

    return [cell.crop((box[2] - size, top, box[2], foot)) for cell, box in zip(band, boxes)]


def build():
    barbs = {f'fry-barb-{i}': one for i, one in enumerate(small_fish('barb'))}
    shoals = small_fish('half-grown') + small_fish('small') + small_fish('slim')

    return barbs | {f'shoal-fish-{i}': one for i, one in enumerate(shoals)}
