"""The Island while the False Naga holds the healing water: the same paintings in a second palette, `<name>-robbed.png`,
pixel for pixel. The gold is out of the stone, the sky is a day without sun, and the great tree on the near shore keeps its
tones. They are read from the finished pictures: build those first (np_zone_island.py, _life.py, _mirror.py).
"""
from dataclasses import dataclass

import numpy as np
from PIL import Image

from np_art import BACKDROPS, save
from np_settle import eyes, settled
from np_zone_island_life import PAD
from np_zone_island_temple import door_in, sanctuary

TO_CONES = np.linalg.inv(np.array([[0.2105, 1.9780, 0.0259], [0.7936, -2.4286, 0.7828], [-0.0041, 0.4506, -0.8087]]))
TO_LINE = np.linalg.inv(np.array([[0.4122, 0.2119, 0.0883], [0.5363, 0.6807, 0.2817], [0.0515, 0.1074, 0.6300]]))


@dataclass(frozen=True)
class Tone:
    """Light goes to `floor + gain * light`, no further up than `top`; `keeps` is how much of its own colour stays, and what comes
    in its place runs from `shade` to `light` (OKLab's green to red, blue to yellow)."""

    floor: float
    gain: float
    keeps: float
    light: tuple = (-0.012, 0.006)
    shade: tuple = (0.004, -0.022)
    top: float = 1.0


STONE = Tone(0.15, 0.61, 0.30, light=(-0.014, 0.004), shade=(0.010, -0.022))
LEAVES = Tone(0.11, 0.68, 0.50, light=(-0.016, 0.006), shade=(-0.008, -0.012))
HORSE = Tone(0.25, 0.46, 0.26, light=(-0.012, 0.000), shade=(0.006, -0.020))
SKY = Tone(0.10, 0.80, 0.60, light=(-0.002, -0.004), shade=(0.002, -0.014))
LAKE = Tone(0.05, 0.84, 0.74, light=(-0.010, -0.004), shade=(-0.004, -0.010), top=0.66)
SHORE = Tone(0.18, 0.68, 0.50, light=(-0.010, -0.004), shade=(-0.004, -0.014))


def rgb_of(lab):
    line = np.clip((lab @ TO_CONES) ** 3 @ TO_LINE, 0, 1)

    return np.where(line <= 0.0031308, line * 12.92, 1.055 * line ** (1 / 2.4) - 0.055) * 255


def toned(rgb, tone):
    lab = eyes(rgb)
    light = lab[..., :1]
    tint = np.asarray(tone.shade) + (np.asarray(tone.light) - np.asarray(tone.shade)) * np.clip((light - 0.3) / 0.6, 0, 1)
    raised = tone.floor + tone.gain * light
    raised = np.where(raised > tone.top, tone.top + (raised - tone.top) * 0.35, raised)

    return rgb_of(np.concatenate([raised, lab[..., 1:] * tone.keeps + tint], axis=-1))


def laid(picture, masks):
    """The picture with each tone on its own part of it."""
    values = np.asarray(picture.convert('RGBA')).astype(float)
    for tone, mask in masks:
        values[mask, :3] = toned(values[mask][:, :3], tone)

    return Image.fromarray(np.clip(values, 0, 255).round().astype(np.uint8))


def opened(name):
    return Image.open(BACKDROPS / f'{name}.png').convert('RGBA')


def is_leaf(values):
    red, green, blue = (values[..., i].astype(int) for i in range(3))

    return (green > red - 16) & (blue < green * 0.72)


def mass_from(solid, seed):
    """All of the picture that hangs together with `seed`."""
    mass = solid & seed
    while True:
        near = np.pad(mass, 1)
        near = near[1:-1, 1:-1] | near[:-2, 1:-1] | near[2:, 1:-1] | near[1:-1, :-2] | near[1:-1, 2:]
        grown = near & solid
        if (grown == mass).all():
            return mass

        mass = grown


def lamp_out(picture):
    """No lamp burns while the water is held: the door is as dark on its floor as it is under its lintel."""
    values = np.asarray(picture).copy()
    rows, columns = door_in(sanctuary(), PAD)
    room = values[rows, columns]
    room[UNLIT:] = room[UNLIT - 1]

    return Image.fromarray(values)


def temple():
    """The sanctuary and the horse; the great tree is another mass, at the picture's left edge."""
    picture = lamp_out(opened('island-temple'))
    values = np.asarray(picture)
    solid = values[..., 3] > 0
    rows, columns = np.mgrid[0:solid.shape[0], 0:solid.shape[1]]
    tree = mass_from(solid, columns == 0)
    horse = mass_from(solid & ~tree & (columns < 190), (rows > 90) & (columns > 134))
    leaf = solid & is_leaf(values) & ~tree & ~horse
    stone = solid & ~tree & ~horse & ~leaf

    return laid(picture, [(STONE, stone), (LEAVES, leaf), (HORSE, horse)])


def whole(name, tone, under=None):
    picture = opened(name)
    solid = np.asarray(picture)[..., 3] > 0
    if under is None:
        return laid(picture, [(tone, solid)])

    row, below = under
    rows = np.arange(solid.shape[0])[:, None]

    return laid(picture, [(tone, solid & (rows < row)), (below, solid & (rows >= row))])


HORIZON = 98
# rows of the dark room its lamp's light does not reach
UNLIT = 6
# so near, two tones of the new palette are one
NEAR = 0.006
PICTURES = {
    'island-temple': temple,
    'island-sky': lambda: whole('island-sky', SKY, (HORIZON, LAKE)),
    'island-cloudbank': lambda: whole('island-cloudbank', SKY),
    'island-clouds': lambda: whole('island-clouds', SKY),
    'island-far': lambda: whole('island-far', SHORE, (HORIZON, LAKE)),
}
# what lies on the lake as loops: its lapping about the stone, and the sanctuary turned over in it
LOOPS = {'dress/is-shore': (SHORE, 4), 'dress/is-mirror': (STONE, 4)}


def build(folder=None):
    for name, picture in PICTURES.items():
        save(settled(picture(), NEAR), f'{name}-robbed.png')

    for name, (tone, count) in LOOPS.items():
        for beat in range(count):
            save(whole(f'{name}-{beat}', tone), f'{name}-robbed-{beat}.png')


if __name__ == '__main__':
    build()
