"""The Dry Baray behind the road: a wide dry lake under a deep blue morning, the grey wall with its five
towers small across it, herds of sugar palms, a line of roofs, an old red tower on its mound.

A picture's column is on the screen at `column - (camera - (zone.left - 300)) * parallax`; the camera goes
1410 along, so a picture is 384 + 1410 * parallax wide.
"""
import numpy as np

from bc_fit import folded
from bc_layers_cuts import houses, leaves, mound, palms, parts, rick, temple
from bc_layers_kit import aired, blank, few, mirrored, relit, shade, solid, stand
from bc_layers_plain import HORIZON, bed, pool, straw
from bc_layers_sky import air, cloud, clouded
from bc_layers_woods import woods

HAZE = '#e9e2c8'
WARM = '#dcd6bc'
SKY = {'sun': 128, 'reach': 170, 'glow': 0.5, 'count': 18, 'seed': 5, 'bend': 1.25,
       'stops': ['#2c6ea8', '#3f88ba', '#5fa5c6', '#8cc0cc', '#bcd6c8', '#e6e2c4', '#f9ecc9']}
CLAY = ['#f3e3bf', '#ecd2ab', '#e2c09b', '#d6ab88', '#c49274', '#ad7a63', '#9c6b58']
CLOUD = ['#7fb0c4', '#a3c6cc', '#cfdccd', '#f3e6cb', '#fdf6e2']
GREY = ['#5f7d8f', '#7c95a0', '#9caaa8', '#c0c1ae', '#e8dcba']
JADE = ('#a27a64', '#86c0b2', '#d8ead0')
PALM = ['#3f7376', '#5f9087', '#92ad84', '#d6d2a0']
CAST = '#b98d73'
DARK = ['#2c3532', '#4b4a38', '#776340', '#a58a4e', '#cfb36a']


def plate():
    width = 448
    sky = clouded(air(width, HORIZON, SKY), HORIZON, clouds())
    whole = np.concatenate([np.asarray(sky)[..., :3].astype(float), bed(width, CLAY, 250)])

    for left, right, row, tall in [(0, 150, 99, 2), (210, 448, 100, 2), (60, 300, 105, 3), (330, 448, 108, 4)]:
        straw(whole, (left, right, row, tall), ('#b99f6c', '#dcc487', '#f3e2a8'), left + row)

    # the last of the lake: two far pools, and a long one between the plain and the road
    for at, size, seed in [((214, 113), (46, 2), 3), ((96, 121), (30, 2), 4), ((404, 128), (60, 3), 5), ((196, 151), (128, 6), 6)]:
        pool(whole, at, size, JADE, seed)

    for left, right, row, tall in [(66, 140, 160, 5), (262, 330, 145, 4), (120, 176, 146, 3)]:
        straw(whole, (left, right, row, tall), ('#8d7a4c', '#c4a662', '#ecd48e'), left)

    return folded(solid(whole), 32)


def clouds():
    small, wide = cloud('sky-morning', (300, 60, 390, 96), 16), cloud('sky-morning', (390, 60, 502, 104), 9)

    return [(mirrored(small), 336, 93, CLOUD), (wide, 392, 92, CLOUD), (mirrored(wide), -52, 91, CLOUD),
            (wide, 300, 60, CLOUD), (small, 196, 40, CLOUD)]


def far():
    out = woods(526, [(-6, 176, 97, 12, 11), (166, 372, 97, 15, 12), (350, 534, 97, 12, 10)], ('#a3bab6', '#b8c8bc', '#d0d6c1'), 9)
    stand(out, relit(temple(188), GREY, 11), 170, 98)

    return few(out, 24)


def herd(out, places, tones, foot):
    for i, (x, size, row) in enumerate(places):
        kinds = palms(size) + [mirrored(palm) for palm in palms(size)]
        stand(out, relit(kinds[(i * 5) % len(kinds)], tones, 6), x, foot + row)


def palm_line():
    """Herds of palms, a belt of woods that hides the wall for a while, and the red tower."""
    belt = [(-6, 104, 103, 9, 9), (412, 530, 103, 16, 13), (516, 676, 103, 24, 17)]
    out = woods(668, belt, ('#7fa39a', '#97b3a0', '#b9c6a4'), 14)
    herd(out, [(4, 330, 0), (20, 420, 1), (46, 360, 0), (80, 330, 0), (416, 360, 0), (434, 450, 2), (456, 330, 0),
               (482, 420, 1), (640, 360, 0)], PALM, 104)
    stand(out, aired(mound(420), HAZE, 0.36, 12), 500, 107)

    return few(out, 28)


def middle():
    """Ricks, a stranded boat, a shelter and palms on the bed itself, before the wall."""
    out = blank(894)
    for x, row, long in [(40, 113, 26), (432, 117, 60), (506, 116, 40), (640, 114, 60), (836, 116, 30)]:
        out = shade(out, x, row, (long, 3), CAST)

    boat, cluster = parts('baray-mid', 210)[:2]
    tall = parts('cause-mid', 400)[2]
    for piece, x, foot in [(rick(230), 14, 113), (mirrored(rick(190)), 44, 114), (boat, 404, 118), (parts('bed-near', 210)[1], 488, 117),
                           (tall, 610, 115), (mirrored(cluster), 812, 117), (rick(230), 780, 116)]:
        stand(out, aired(piece, WARM, 0.32, 16), x, foot)

    for piece, x in zip(houses(280)[:3], (672, 714, 754)):
        stand(out, aired(piece, WARM, 0.36, 14), x, 114)

    return few(out, 32)


def near():
    """A nest in a dead tree, a fisher's shelter that waits for the lake, great palms, roofs of the village."""
    out = blank(1260)
    for x, row, long in [(520, 149, 44), (644, 152, 80), (752, 150, 110), (1096, 150, 90)]:
        out = shade(out, x, row, (long, 5), CAST)

    nest, shelter, stalks, dugout = parts('bed-near')[:4]
    cluster, tall, double = parts('baray-mid')[1], parts('cause-mid', 600)[2], houses(480)[5]
    house, _, barn = parts('village-near', 270)[:3]
    for piece, x, foot, share in [(dugout, 286, 152, 0.08), (nest, 502, 150, 0.08), (stalks, 594, 156, 0.05), (shelter, 640, 153, 0.08),
                                  (cluster, 754, 151, 0.12), (house, 862, 134, 0.26), (barn, 944, 134, 0.26), (double, 992, 140, 0.18),
                                  (tall, 1084, 150, 0.12)]:
        stand(out, aired(piece, WARM, share, 20), x, foot)

    return few(out, 32)


def front():
    """Dark dry grass, a lotus pod or two and stones in the lower corners, low enough to hide no fight."""
    out = blank(2148)
    reeds, lotus, fern, taro, straw_tuft, root, stones, creeper = leaves()
    for piece, x, sunken in [(straw_tuft, 30, 8), (stones, 300, 10), (straw_tuft, 344, 14), (mirrored(straw_tuft), 660, 8), (reeds, 1010, 14),
                             (stones, 1300, 14), (straw_tuft, 1356, 10), (fern, 1650, 12), (mirrored(reeds), 1990, 10), (lotus, 2070, 16)]:
        stand(out, relit(piece, DARK, 6), x, 215 + sunken)

    return few(out, 16)


LAYERS = {'plate': plate, 'far': far, 'palms': palm_line, 'mid': middle, 'near': near, 'front': front}
