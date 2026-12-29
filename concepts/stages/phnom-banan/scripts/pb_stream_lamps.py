"""What the fires burn in, without their flames, which the game draws: the stone bowl (embers and cold),
a torch on its pole, the clay lamp on its bracket and a lantern on its hook, swung four ways.

    ~/flux3-env/bin/python pb_stream_lamps.py [trial folder]
"""
import sys

import numpy as np
from PIL import Image, ImageOps

from pb_art import painting, save, trimmed
from pb_fit import shrunk

STONE = [(28, 41, 47), (47, 63, 67), (78, 90, 86), (113, 118, 104), (150, 147, 124), (190, 178, 142)]
RIM = (226, 158, 74)
EMBER = [(92, 38, 20), (176, 66, 22), (232, 122, 34), (250, 196, 84)]
WOOD = [(40, 29, 24), (74, 50, 34), (112, 77, 46), (160, 114, 66), (204, 158, 96)]


def light_of(rgb):
    return rgb @ np.array([0.3, 0.59, 0.11])


def painted(picture, choose):
    values = np.asarray(picture.convert('RGBA')).copy()
    solid = values[..., 3] > 0
    values[solid, :3] = [choose(np.array(colour, int)) for colour in values[solid][:, :3]]

    return Image.fromarray(values)


def step(ramp, light, low, high):
    share = (light - low) / (high - low)

    return ramp[int(np.clip(share * len(ramp), 0, len(ramp) - 1))]


def stone_and_ember(colour):
    red, green, blue = colour
    light = light_of(colour)
    if red > 190 and green > 170 and blue < 110:
        return RIM
    if red > green + 45 and red > 110:
        return step(EMBER, light, 60, 190)
    if red > blue + 40 and light < 70:
        return step(WOOD, light, 10, 120)

    return step(STONE, light, 16, 205)


def bowl(box, coals):
    """The painted flame and its sparks come off: over the coals only the rim of the bowl is kept."""
    cut = painting('braziers').crop(box)
    values = np.asarray(cut).copy()
    values[:coals] = 0

    return trimmed(painted(Image.fromarray(values), stone_and_ember))


def bowls():
    lit, cold = bowl((50, 26, 90, 78), 19), bowl((8, 40, 48, 78), 0)
    wide, deep = max(lit.width, cold.width), max(lit.height, cold.height)
    out = Image.new('RGBA', (wide * 2, deep))
    out.alpha_composite(lit, (0, deep - lit.height))
    out.alpha_composite(cold, (wide, deep - cold.height))

    return out


def warm_wood(colour):
    light = light_of(colour)
    if light < 30:
        return (22, 29, 33) if light < 14 else (36, 42, 44)

    return step(WOOD, light, 30, 190)


def torch():
    head = np.asarray(painting('lamps-r2').crop((90, 22, 106, 53))).copy()
    flame = (head[..., 0] > 200) & (head[..., 2] < 200) & (np.arange(31)[:, None] < 5)
    head[flame] = 0
    head = trimmed(painted(Image.fromarray(head), warm_wood))
    pole = Image.new('RGBA', (4, 18))
    for y in range(18):
        joint = y in (5, 13)
        for x, colour in enumerate((WOOD[2], WOOD[4] if joint else WOOD[3], WOOD[1] if joint else WOOD[2], WOOD[0])):
            pole.putpixel((x, y), (*colour, 255))

    out = Image.new('RGBA', (head.width, head.height + pole.height))
    out.alpha_composite(pole, ((head.width - 4) // 2, head.height))
    out.alpha_composite(head, (0, 0))

    return out


CLAY = [(56, 30, 22), (104, 50, 30), (150, 76, 40), (190, 108, 60)]
MOSS = [(28, 46, 48), (50, 74, 70), (82, 108, 92), (120, 142, 112)]


def lamp_colour(colour):
    red, green, _ = colour
    light = light_of(colour)

    return step(CLAY, light, 20, 130) if red > green + 20 else step(MOSS, light, 20, 140)


def sconce():
    cut = np.asarray(painting('lamps-r2').crop((16, 20, 42, 52))).copy()
    bright = (cut[..., 0] > 215) & (cut[..., 1] > 90)
    cut[:7][bright[:7]] = 0
    cut[:6] = 0

    return trimmed(painted(Image.fromarray(cut), lamp_colour))


GLASS = [(214, 128, 44), (246, 184, 82), (253, 232, 170)]
TIN = [(24, 38, 44), (42, 62, 66), (72, 98, 94), (118, 144, 126)]


def tin(colour):
    red, green, blue = colour
    light = light_of(colour)
    if red > blue + 60 and light > 120:
        return step(GLASS, light, 140, 240)
    if red > green + 14:
        return step(WOOD, light, 10, 150)

    return step(TIN, light, 16, 140)


def lantern():
    """Hung by its hook on the middle of the cell's top: the stream comes from the right, so the
    painting's two swung ones are turned round, and one of them once more for the way back."""
    upright, some, more = [
        shrunk(painted(trimmed(painting('lamps-r2').crop(box)), tin), height=32)
        for box in ((15, 56, 42, 113), (51, 56, 82, 113), (92, 56, 122, 113))
    ]
    poses = [some, upright, ImageOps.mirror(some), ImageOps.mirror(more)]
    hooks = [3, upright.width // 2, some.width - 4, more.width - 4]
    out = Image.new('RGBA', (32 * len(poses), 32))
    for i, (pose, hook) in enumerate(zip(poses, hooks)):
        out.alpha_composite(pose, (i * 32 + 16 - hook, 0))

    return out


if __name__ == '__main__':
    for name, made in {'bowl': bowls, 'torch': torch, 'sconce': sconce, 'lantern': lantern}.items():
        picture = made()
        print(save(picture, f'{sys.argv[1]}/fire-{name}.png' if len(sys.argv) > 1 else f'fx/fire-{name}.png'), picture.size)
