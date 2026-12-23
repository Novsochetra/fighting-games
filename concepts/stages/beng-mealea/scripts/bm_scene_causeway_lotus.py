"""Lotus for the moat: the leaves and buds of the lotus sheets in the zone's own greens, and, drawn here pixel by pixel,
the open flowers, whose petals are too fine to be made smaller, and flat pads from the side. All stand on their water
row."""
import numpy as np
from PIL import Image

from bm_art import onto, palette_of, pieces, shrunk, snapped, trimmed, without_specks
from bm_inks import LOTUS, MARIGOLD, OUTLINE
from bm_inks_zones import LEAF
from bm_scene_causeway_temple import light_of, onto_ramp

GREEN = LEAF['moat'][:6]
# (sheet, place on it) of what is used, by a name
PARTS = dict(
    low=('moat-lotus-r2', 0), leaf=('moat-lotus-r2', 1), curled=('moat-lotus-r2', 2),
    pod=('moat-lotus-r2', 4), bud=('moat-lotus-r2', 5), wide=('moat-lotus-r2b', 0), tall=('moat-lotus-r2b', 1),
    cup=('moat-lotus-r2b', 2), spear=('moat-lotus-r2b', 4), stubs=('moat-lotus-r2b', 6),
    seed=('moat-lotus-r2b', 8), trunk=('moat-lotus-r2b', 7),
)

# the left half of an open flower with its middle column; the right one is the same turned round, a step down
FLOWERS = dict(
    open=(
        '..........k', '......k..kw', '.....kwk.kw', '.....kwwkww', '....kwwwkww', '.k..kwwkwww', 'kwk.kwwkwww', 'kwwkkwckwww', '.kwwkwckwww',
        '.kwwwkckwww', '..kwwwkkwwc', 'kk.kcwwckcc', 'kwkkkcwwkcc', '.kwwykkckkk', '..kyyGykyyy', '...kkkGGyyG', '......kkkkk', '..........G',
        '..........G',
    ),
    flower=(
        '........k', '....k..kw', '...kwk.kw', '.k.kwwkww', 'kwkkwwkww', 'kwwkwckww', '.kwwkckww', '.kcwwkkcw', 'kkkcwwkcc', 'kyykkckkk',
        '.kkyyyyGG', '...kkkkkk',
    ),
)
AWAY = str.maketrans('wcyG', 'csGd')
PETALS = dict(w=LOTUS[5], c=LOTUS[4], s=LOTUS[3], y=GREEN[5], G=GREEN[3], d=GREEN[2], k=OUTLINE['moat'])


def flower(name):
    rows = [row + row[-2::-1].translate(AWAY) for row in FLOWERS[name]]
    out = np.zeros((len(rows), len(rows[0]), 4), np.uint8)
    for y, row in enumerate(rows):
        for x, letter in enumerate(row):
            if letter != '.':
                out[y, x] = (*PETALS[letter], 255)

    return Image.fromarray(out)


def part(name, scale=0.58):
    if name in FLOWERS:
        return flower(name)

    sheet, place = PARTS[name]
    picture = [one for _, one in pieces(snapped(sheet), share=0.002)][place]
    pixels = np.asarray(picture.convert('RGBA')).copy()
    red, green, blue = [pixels[..., i].astype(int) for i in range(3)]
    # its painted waterline stays behind: the water here has its own
    pixels[(blue > green - 6) & (blue > red + 40)] = 0
    clean = trimmed(without_specks(Image.fromarray(pixels), 4))
    small = shrunk(onto(clean, palette_of([clean], 14)), width=max(3, round(clean.width * scale)))

    return relit(small)


def relit(picture):
    pixels = np.asarray(picture).copy()
    light = light_of(pixels)
    red, green, blue = [pixels[..., i].astype(int) for i in range(3)]
    petal = (light > 150) & (red > green - 12)

    out = pixels.copy()
    out[..., :3] = onto_ramp(light, GREEN, 22, 150)
    out[petal, :3] = onto_ramp(light, LOTUS[2:], 150, 246)[petal]

    # the heart of an open flower is gold, and only its heart: between its petals gold reads as bars
    row, across = np.mgrid[0:light.shape[0], 0:light.shape[1]]
    heart = np.abs(across - light.shape[1] / 2) + row < light.shape[1] * 0.3
    gold = petal & (light < 205) & (red > blue + 40)
    out[gold & heart, :3] = MARIGOLD[4]
    out[gold & ~heart, :3] = LOTUS[2]
    solid = pixels[..., 3] > 0
    out[~solid] = 0

    return Image.fromarray(out)


def pad(width, notch=0.3, lit=4):
    """A flat leaf from the side: a lens three or four rows deep, light along its far rim."""
    rows = 4 if width > 13 else 3
    out = np.zeros((rows + 1, width, 4), np.uint8)
    x = np.arange(width)
    middle = (width - 1) / 2
    for row in range(rows):
        half = middle * np.sqrt(max(0, 1 - ((row - (rows - 1) / 2) / (rows / 2 + 0.2)) ** 2))
        on = np.abs(x - middle) <= half
        tone = GREEN[max(1, lit - row)]
        out[row, on] = (*tone, 255)
        out[row, on & (x < middle * 0.7) & (row < 2)] = (*GREEN[min(5, lit + 1 - row)], 255)

    slot = int(width * (0.5 + notch / 2))
    out[1:rows - 1, slot:slot + 2] = (*GREEN[1], 255)
    under = np.abs(x - middle) < middle * 0.8
    out[rows, under] = (*OUTLINE['moat'], 255)

    return Image.fromarray(out)


def group(width, height, items):
    """`items` are (picture, left, how far its foot is over the group's own foot)."""
    out = Image.new('RGBA', (width, height))
    for picture, left, over in items:
        out.alpha_composite(picture, (left, height - over - picture.height))

    return out
