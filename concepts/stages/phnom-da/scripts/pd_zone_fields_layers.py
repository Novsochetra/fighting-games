"""The middle and near ground of the Drowned Fields, set for this road: what stands on it keeps clear
of the far hill with its tower on the three screens the hero stops on, and closes the gaps between
the road's own tall things. A layer's column c is at screen c - parallax * camera."""
import numpy as np
from PIL import Image

from pd_art import graded
from pd_back_water_fields import MID_AIR, SILTED, SKYLIGHT, WATER, close, close_bank, hazy, tones
from pd_back_water_kit import aired, few_colours
from pd_back_water_land import bank, blank, glints, paddy, reflected
from pd_zone_fields_front import front
from pd_zone_fields_houses import long_house, rice_barn
from pd_zone_fields_offering import shelf

MID_RICE = tones('5f7a4e', '7f9a58', 'a5b56c')
# what the wind moves, laid on a layer of its own that sways (`plume`) over the layer it stands in
LEAFY = {'raintree', 'palms', 'bamboo', 'tree', 'banana-a', 'banana-b', 'banana-c', 'arecas', 'palms-a'}
NEAR_RICE = tones('41592f', '607b37', '8a9f48')


def stood_apart(layers, things, line, tint, depth=40):
    """As `stood`: `things` ([name, picture, x, foot], the farthest first) and their picture in the
    water under row `line`; but the leafy ones go on the second layer, where they show in front."""
    rest, fronds = layers
    group, still = blank(rest.width, rest.height), blank(rest.width, rest.height)
    sways = np.zeros((rest.height, rest.width), bool)
    for name, picture, x, foot in things:
        pasted = blank(rest.width, rest.height)
        pasted.paste(picture, (x, foot - picture.height))
        group.alpha_composite(pasted)
        solid = np.asarray(pasted)[..., 3] > 0
        sways = np.where(solid, name in LEAFY, sways)
        if name not in LEAFY:
            still.alpha_composite(pasted)

    under = group.copy()
    under.paste((0, 0, 0, 0), (0, line, rest.width, rest.height))
    rest.alpha_composite(reflected(under, line, depth, tint))
    rest.alpha_composite(still)
    leafy = np.asarray(under).copy()
    leafy[~sways] = 0
    fronds.alpha_composite(Image.fromarray(leafy))

    return layers


def far_off(house, share=0.2):
    """A house of this zone's own, with the same air before it as the middle ground's painted things."""
    return aired(house, MID_AIR, share, share + 0.08)


def middle():
    rest = blank(764)
    for x, y, across, tall, seed in ((0, 150, 210, 4, 1), (322, 151, 250, 4, 2), (190, 156, 130, 5, 3),
                                     (350, 157, 200, 5, 7), (430, 160, 210, 6, 4), (560, 153, 180, 4, 5)):
        rest = paddy(rest, x, y, across, tall, MID_RICE, seed)
    layers = rest, blank(764)

    groups = (
        ([('house', far_off(long_house('short'), 0.3), 424, 150), ('tree', hazy('tree', 30, 0.34), 476, 151),
          ('bank', bank(116, 4, 220, 18, 5), 430, 153)], 153, 40),
        # the rain tree behind the hamlet, so the watch stage and the hay rick keep the sky behind them
        ([('raintree', hazy('raintree', 104, 0.26), 26, 156), ('bank', bank(124, 6, 300, 22, 3), 16, 159)], 159, 48),
        ([('palms', hazy('palms', 58), 8, 153), ('barn', far_off(rice_barn()), 40, 153), ('house', far_off(long_house('long')), 82, 154),
          ('bamboo', hazy('bamboo', 44, 0.24), 156, 154), ('bank', bank(204, 8, 300, 30, 2), -4, 160)], 160, 48),
        ([('bank', bank(158, 8, 300, 26, 3), 186, 165)], 165, 48),
        ([('rick', hazy('rick', 30), 628, 158), ('bamboo', hazy('bamboo', 62), 686, 158),
          ('bank', bank(158, 8, 300, 28, 6), 604, 164)], 164, 48),
    )
    for things, line, depth in groups:
        stood_apart(layers, things, line, WATER, depth)
    rest = glints(layers[0], [(0, 170, 752, 40), (0, 182, 752, 24)], SKYLIGHT, 9, 120)

    return few_colours(rest, 64), few_colours(layers[1], 48)


# an areca's trunk from its lit side, the storm's own, to its shaded one, and the tones of
# a ring on it
BARK = tones('8b9f94', '5d7472', '38504f')
RING = tones('6f847b', '4a605e', '2c403f')


def smooth_trunks(picture):
    """The arecas with their grey trunks laid in light and shade: their painted rings, a row each, are
    a zipper from this far off, so only every sixth row keeps one."""
    pixels = np.asarray(picture).copy()
    red, green, blue = (pixels[..., channel].astype(int) for channel in range(3))
    grey = (pixels[..., 3] > 0) & (abs(red - blue) < 40) & (green - np.maximum(red, blue) < 16) & (green > 30)
    grey[: round(len(pixels) * 0.38)] = False
    for row in range(len(pixels)):
        columns = np.flatnonzero(grey[row])
        for run in np.split(columns, np.flatnonzero(np.diff(columns) > 1) + 1):
            if len(run) > 1:
                side = np.minimum(np.arange(len(run)) * 3 // len(run), 2)
                pixels[row, run, :3] = np.array(RING if row % 6 == 0 else BARK)[side]

    return Image.fromarray(pixels)


def set_back(name, across):
    """A dark made thing with the air between: no black left in it, or it stands on the road's own plane."""
    return aired(graded(close(name, across), (0.94, 0.98, 0.94), 0.9, 12), MID_AIR, 0.2, 0.26)


def near():
    rest = blank(1040)
    for x, y, across, tall, seed in ((120, 156, 170, 5, 1), (300, 163, 100, 6, 2), (456, 166, 80, 6, 6),
                                     (712, 164, 120, 6, 3), (330, 182, 110, 7, 5), (700, 182, 140, 7, 4)):
        rest = paddy(rest, x, y, across, tall, NEAR_RICE, seed)
    layers = rest, blank(1040)

    groups = (
        [('banana-c', close('banana-c', 68), -18, 163), ('arecas', smooth_trunks(close('arecas', 74)), 38, 164),
         ('cart', set_back('cart', 73), 126, 167), ('shrine-a', set_back('shrine-a', 29), 200, 164),
          ('shelf', aired(shelf(), MID_AIR, 0.06, 0.1), 214, 169),
         ('bank', close_bank(306, 11, 11), -20, 174)],
        [('banana-a', close('banana-a', 60), 398, 160), ('bank', close_bank(120, 13, 12), 374, 173)],
        # no tall palm behind the levee, so its camp stands against the sky; bamboo, not a fence
        # that reads as a ladder through the arches
        [('bamboo', close('bamboo', 50), 548, 158), ('bank', close_bank(196, 15, 13), 500, 172)],
        [('palms-a', close('palms-a', 82), 884, 160), ('banana-b', close('banana-b', 73), 948, 161),
         ('bank', close_bank(206, 16, 14), 834, 174)],
    )
    for things in groups:
        stood_apart(layers, things, things[-1][3], SILTED)

    return few_colours(layers[0], 64), few_colours(layers[1], 48)


def layer_pieces():
    paddies, groves = middle()
    banks, fronds = near()

    return {'fields-paddies': paddies, 'fields-groves': groves, 'fields-banks': banks, 'fields-fronds': fronds,
            'fields-reeds': front()}
