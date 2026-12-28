"""Plates, light and fronts of the Long Causeway and the Moat: the silver light that thins as the sun is eaten."""
import numpy as np
from PIL import Image

from bc_layers_cuts import fig, leaves, skies
from bc_layers_kit import TALL, blank, few, mirrored, relit, rgb, stand
from bc_layers_lake import plate

CLOUD = ['#93b0b8', '#b2c6c5', '#d5dccd', '#efe8d0', '#fbf4dd']
COOL_CLOUD = ['#7f9dab', '#9fb6bb', '#c2cfc9', '#dfe2d2', '#f2efdc']
SILVER = {'sun': 148, 'reach': 190, 'glow': 0.42, 'count': 16, 'seed': 15, 'bend': 1.1,
          'stops': ['#6394b0', '#7ba7ba', '#9cbdc3', '#bfd1c8', '#dfe0cb', '#f4ecd0']}
COOL = {'sun': 148, 'reach': 170, 'glow': 0.4, 'count': 16, 'seed': 15, 'bend': 1.1,
        'stops': ['#4f7f9c', '#6c98ac', '#8eb0ba', '#b0c7c6', '#d0d9cd', '#ebe8d4']}
PALE_WATER = ['#e9e8d0', '#c6d6c8', '#9cc3ba', '#6fa9a8', '#458d92', '#2c7480', '#1f606e']
COOL_WATER = ['#dfe4d2', '#b4cbc6', '#84afaf', '#57939a', '#357a86', '#226474', '#195264']
TREE = ['#1c3536', '#35524a', '#5c6f4c', '#8b8f58', '#b9b07a', '#e4d9b0']
DARK = ['#12363c', '#1f4c4a', '#35644c', '#5f8558', '#a3ad70']


def clouds(shift, stops):
    """The same clouds over both zones, `shift` columns along."""
    flat, wide, low, thin, *_ = skies(430)
    torn = skies(430)[8:]

    places = [(wide, 250, 40), (thin, 214, 58), (flat, 396, 66), (torn[0], 338, 30), (low, -10, 50),
              (mirrored(thin), 356, 88), (torn[2], 30, 84)]

    return [(piece, x + shift, row, stops) for piece, x, row in places]


def causeway_plate():
    return plate(452, SILVER, PALE_WATER, clouds(16, CLOUD), 16)


def moat_plate():
    return plate(452, COOL, COOL_WATER, clouds(-28, COOL_CLOUD), 17)


def glitter():
    """The road of light under the sun, its strokes wide apart at the front; it does not move with the road."""
    out = np.zeros((TALL, 120, 4), np.uint8)
    chance = np.random.default_rng(18)
    for row in range(97, 186):
        near = (row - 97) / 88
        half = 5 + 40 * near ** 0.8
        for _ in range(int(3 + 5 * near)):
            middle = 60 + chance.normal(0, half * 0.42)
            long = chance.uniform(2, 5 + 13 * near)
            if chance.random() < 0.72 - 0.35 * near:
                tone = rgb('#fff8dc' if abs(middle - 60) < half * 0.4 else '#e6ead2')
                left, right = int(max(0, middle - long / 2)), int(middle + long / 2) + 1
                out[row, left:right] = (*tone.astype(int), 255)

    return Image.fromarray(out)


def shore():
    """The great fig on the bank between the dry lake and the full one: where it stands, one ends and the other
    begins. Drawn at the road's own pace."""
    out = blank(330)
    tree = fig(560)
    stand(out, relit(tree, TREE, 14), 165 - tree.width // 2, 190)

    return few(out, 24)


def causeway_front():
    """Dark lotus and reeds in the lower corners, never two alike on one screen."""
    out = blank(2440)
    reeds, lotus, fern, taro, _, root, stones, creeper = leaves()
    for piece, x, sunken in [(lotus, 20, 12), (reeds, 330, 14), (mirrored(lotus), 760, 14), (fern, 1150, 16), (stones, 1240, 14),
                             (mirrored(reeds), 1660, 12), (lotus, 1712, 20), (taro, 2130, 16), (reeds, 2380, 12)]:
        stand(out, relit(piece, DARK, 6), x, 215 + sunken)

    return few(out, 16)


def moat_front():
    """Low leaves that pass before the hull."""
    out = blank(2520)
    reeds, lotus, *_ = leaves()
    for piece, x, sunken in [(reeds, 60, 12), (mirrored(lotus), 120, 24), (lotus, 760, 28), (mirrored(reeds), 1430, 20),
                             (lotus, 1490, 26), (reeds, 2200, 14), (mirrored(lotus), 2260, 22)]:
        stand(out, relit(piece, DARK, 6), x, 215 + sunken)

    return few(out, 16)
