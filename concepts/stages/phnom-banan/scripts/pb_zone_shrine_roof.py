"""What comes down from the Shrine Cave's roof: the torn hole over the terraces with its bough, roots
and ferns, single dripstones and fern tufts out of the same painting, and the tall columns."""
import numpy as np
from PIL import Image

from pb_art import grown, labelled, save, trimmed
from pb_fit import folded
from pb_layers_cave_kit import cut, mirrored, placed, read
from pb_layers_day_kit import LIGHT, rgb
from pb_zone_shrine_ledges import column
from pb_zone_shrine_rim import SHADE

ROOF = ('cave-roof', 418)
LEAF = [(40, '#1f3a30'), (75, '#3f5c33'), (115, '#6d8438'), (150, '#a2a848'), (190, '#d8d27c')]
WOOD = [(40, '#4a3324'), (80, '#7a5636'), (130, '#ad8350'), (190, '#e6c688')]


def along(light, ramp):
    rows, inks = zip(*ramp)

    return np.stack([np.interp(light, rows, [rgb(ink)[i] for ink in inks]) for i in range(3)], axis=-1)


def roof():
    """The painting with its bright greens gone over to olive, its shade to the cave's teal, and the
    rests of its magenta to wood."""
    values = np.asarray(read(*ROOF, keyed=True, colours=48)).copy()
    red, green, blue = (values[..., i].astype(int) for i in range(3))
    light = values[..., :3].astype(float) @ LIGHT
    shown = values[..., 3] > 0
    leaf = shown & (green > red + 8) & ((green > blue + 58) | ((green > blue + 30) & (light < 92)))
    shade = shown & ~leaf & (green > red + 6)
    wood = shown & ~leaf & ~shade & ((blue > green + 4) | ((red > blue + 46) & (light < 175)))
    # the magenta's rests among the leaves are leaf, and wood only along the bough
    padded = np.pad(leaf, 1).astype(int)
    near = sum(np.roll(padded, (y, x), (0, 1)) for y in (-1, 0, 1) for x in (-1, 0, 1))[1:-1, 1:-1]
    among = wood & (near >= 3)
    leaf, wood = leaf | among, wood & ~among
    for mask, ramp in ((leaf, LEAF), (shade, SHADE), (wood, WOOD)):
        values[mask, :3] = along(light, ramp)[mask].round().astype(np.uint8)

    return Image.fromarray(values, 'RGBA')


def hole():
    """The torn hole over the terraces, its top 40 rows past the screen's."""
    whole = cut(roof(), [(0, 40), (194, 40), (192, 74), (186, 104), (178, 100), (172, 112), (150, 140), (112, 124), (76, 134), (40, 145), (0, 118)])

    return folded(placed(194, [(whole.crop((0, 40, 194, 145)), 0, 0)]), 40)


def tooth(box, corners=None):
    """One dripstone: its cream, and the shade that belongs to it."""
    piece = roof().crop(box)
    values = np.asarray(piece).copy()
    cream = (values[..., 0].astype(int) >= values[..., 1].astype(int) - 8) & (values[..., 3] > 0)
    labels, count = labelled(cream)
    largest = labels == 1 + int(np.argmax([(labels == label).sum() for label in range(1, count + 1)]))
    beside = np.zeros_like(largest)
    beside[:, 1:] |= largest[:, :-1]
    beside[:, 2:] |= largest[:, :-2]
    values[~(largest | beside)] = 0

    return folded(trimmed(Image.fromarray(values, 'RGBA')), 14)


def tuft(corners):
    piece = np.asarray(cut(roof(), corners)).copy()
    red, green, blue = (piece[..., i].astype(int) for i in range(3))
    leaf = (green > blue + 14) & (piece[..., 3] > 0) & (red < 226)
    piece[~grown(leaf, 1)] = 0
    piece[(red > 196) & (blue > 140)] = 0

    return folded(trimmed(Image.fromarray(piece, 'RGBA')), 14)


def falling():
    """The dripstone that comes down: 48 rows, its crack in shade and its broken root pale."""
    stone = np.asarray(tooth((160, 6, 190, 58))).copy()
    out = np.zeros((49, 27, 4), np.uint8)
    part = stone[-48:, 1:28]
    out[:48, :part.shape[1]] = part
    for i, (x, y) in enumerate([(4, 8), (5, 9), (6, 9), (7, 10), (8, 11), (9, 11), (10, 12), (11, 12), (12, 11), (13, 12), (14, 13), (15, 13), (16, 14)]):
        if out[y, x, 3] and i % 4 < 3:
            out[y, x, :3] = rgb('#a48f6b' if i % 4 else '#6f8a80')

    return Image.fromarray(out, 'RGBA')


PIECES = {
    'zs-drop': falling,
    'zs-tooth-long': lambda: tooth((160, 6, 190, 58)),
    'zs-tooth-pair': lambda: tooth((26, 12, 50, 52)),
    'zs-tooth-short': lambda: tooth((224, 6, 238, 30)),
    'zs-fern-low': lambda: tuft([(206, 56), (234, 62), (232, 84), (220, 104), (214, 100), (208, 80)]),
    'zs-column': lambda: folded(column((7, 8, 72, 170)), 16),
    'zs-column-twist': lambda: folded(column((138, 8, 188, 170)), 16),
    'zs-column-twin': lambda: folded(mirrored(column((79, 8, 131, 170))), 16),
}

if __name__ == '__main__':
    save(hole(), 'shrine-torn-roof.png')
    for name, make in PIECES.items():
        save(make(), f'dress/{name}.png')
