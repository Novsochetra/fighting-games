"""The Causeway's far view and its middle trees (the second background; the user refused the first): `way-vista.png`, one long picture
of the temple in the mist, the old wood, the quiet lake and the meadow, and `way-mid-*.png`. Written to
`assets/backdrops/banteay-srei-dawn/`, or to the folder given.

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python way_vista.py [folder]
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image

from sd_art import BACKDROPS, MISSION, backdrop_colour, graded, labelled, pieces, trimmed
from sd_one_sheet import pixelized
from way_far import AIR, CELL, hazed, joined

WAY = MISSION / 'chatgpt/way'
COLOURS = 48
PINK = 26
# painted columns that tell a view's light at its edge, those that ease into the next one, and rows taken together
EDGE = 200
EASE = 640
SMOOTH = 24
# of a row must be land on both sides
FULL = 0.8
# game pixels of a crumb left in the sky
CRUMB = 60
# the lake comes a second time, for the last strip of the zone only
VISTAS = ('temple', 'wood', 'lake', 'meadow', 'lake')
ZONE = 1452
# game columns before the temple's picture, which already show from the zone before: its own edge, turned round
LEAD = 128
# painted rows over the far view that hold only sky
TOP = 0
HAZE = {'temple': 0.16, 'wood': 0.2, 'lake': 0.12, 'meadow': 0.14}
# the lake was painted a little violet
LIGHT = {'lake': (0.96, 1.04, 0.92)}
# name: painting, box in it, height in game pixels
TREES = {
    'tall': ('trees-tall', (0, 0, 736, 1024), 196),
    'rain': ('trees-tall', (400, 320, 1536, 1024), 132),
    'palm-lean': ('trees-palm-bamboo', (30, 20, 390, 1000), 168),
    'bamboo': ('trees-palm-bamboo', (530, 220, 1110, 1000), 140),
    'nest': ('trees-palm-bamboo', (1110, 270, 1536, 1000), 118),
}

FAR_LAND = ('palm-lean', 'bamboo', 'nest')


def without_pink(picture):
    """the backdrop, and the sun's bands where they are painted over nothing but backdrop"""
    rgb = np.asarray(picture.convert('RGB')).astype(int)
    red, green, blue = (rgb[..., i] for i in range(3))
    clear = (np.minimum(red, blue) - green > PINK) & (np.abs(rgb - backdrop_colour(rgb)).sum(-1) < 420)
    out = np.dstack([rgb, np.where(clear, 0, 255)]).astype(np.uint8)
    out[clear] = 0

    return Image.fromarray(out)


def sunny_bands(picture):
    """where the sun's bands cross the painted-out sky they took its pink on, and would hang there like scraps"""
    pixels = np.asarray(picture).copy()
    red, green, blue = (pixels[..., i].astype(int) for i in range(3))
    pixels[(red > 226) & (red - green > 32) & (blue > 146)] = 0

    return Image.fromarray(pixels)


def vista(name):
    picture = without_pink(Image.open(WAY / f'vista-{name}.png'))
    if name == 'wood':
        picture = sunny_bands(picture)

    return np.asarray(hazed(graded(picture, multiply=LIGHT.get(name, (1, 1, 1)), saturation=0.86), AIR, HAZE[name]))


def smooth(rows):
    pad = np.pad(rows, ((SMOOTH, SMOOTH), (0, 0)), mode='edge')
    share = np.ones(2 * SMOOTH + 1) / (2 * SMOOTH + 1)

    return np.stack([np.convolve(pad[:, i], share, 'valid') for i in range(rows.shape[1])], 1)


def lights_apart(end, start):
    """how far apart the lights of two edges are, row by row; nothing where one of them is open sky"""
    solid = [side[..., 3:] > 0 for side in (end, start)]
    lights = [(side[..., :3] * mask).sum(1) / np.maximum(mask.sum(1), 1) for side, mask in zip((end, start), solid)]
    both = np.minimum(*(mask.mean(1) for mask in solid)) > FULL

    return smooth((lights[1] - lights[0]) * both)


def eased(first, second):
    """two views have two lights: each goes halfway to the other's as they meet"""
    apart = lights_apart(first[:, -EDGE:], second[:, :EDGE])
    toward = np.linspace(0, 0.5, EASE)[None, :, None]
    first, second = first.astype(float), second.astype(float)
    first[:, -EASE:, :3] += apart[:, None] * toward
    second[:, :EASE, :3] -= apart[:, None] * toward[:, ::-1]

    return [np.clip(side, 0, 255).round().astype(np.uint8) * (side[..., 3:] > 0) for side in (first, second)]


def far_view(names):
    whole = vista(names[0])
    whole = np.concatenate([whole[:, : LEAD * CELL][:, ::-1], whole], 1)
    for name in names[1:]:
        whole = joined(*eased(whole, vista(name)))
    picture = Image.fromarray(whole[TOP:, : (LEAD + ZONE) * CELL])

    return picture, (picture.width // CELL, picture.height // CELL)


def without_far_land(picture):
    """the painter put pale land behind some of the trees that stand alone"""
    pixels = np.asarray(picture).copy()
    red, green, blue = (pixels[..., i].astype(int) for i in range(3))
    land = (blue > 146) & (green - red > -34) & (np.arange(len(pixels))[:, None] > len(pixels) * 0.5)
    pixels[land] = 0

    return Image.fromarray(pixels)


def largest(picture):
    return trimmed(max(pieces(picture), key=lambda part: (np.asarray(part)[..., 3] > 0).sum()))


def tree(name):
    file, box, height = TREES[name]
    piece = without_pink(Image.open(WAY / f'{file}.png')).crop(box)
    if name in FAR_LAND:
        piece = without_far_land(piece)
    piece = largest(piece)
    piece = hazed(graded(piece, saturation=0.8), AIR, 0.2)

    return piece, (round(piece.width * height / piece.height), height)


def whole_of(picture, name):
    if name != 'vista':
        return largest(picture)

    pixels = np.asarray(picture)
    labels, count = labelled(pixels[..., 3] > 0)
    sizes = np.bincount(labels.ravel(), minlength=count + 1)
    kept = pixels.copy()
    kept[sizes[labels] < CRUMB] = 0

    return Image.fromarray(kept)


if __name__ == '__main__':
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else BACKDROPS
    parts = [far_view(VISTAS), *(tree(name) for name in TREES)]

    seen = set()
    for name, picture in zip(['vista', *(f'mid-{name}' for name in TREES)], pixelized('way-vista', parts, COLOURS)):
        picture = whole_of(picture, name)
        picture.save(out / f'way-{name}.png', optimize=True)
        seen |= {colour for _, colour in picture.getcolors(1 << 18) if colour[3]}
        print(name, picture.size)
    print(len(seen), 'colours')
