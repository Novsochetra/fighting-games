"""The half distance of the Deep: dark islets in the haze, crowds of sleepers over them, and the diggers' old
line on its thin legs across the water with its lamps, far off behind the island and the camp. Smaller stones
than the road's and one colour of air over all, so nothing here looks near enough to stand on.

    python pb_zone_deep_layers.py          # writes deep-haze.png, deep-dusk-far.png and -columns.png
"""
import numpy as np
from PIL import Image

from pb_art import BACKDROPS, save
from pb_fit import folded
from pb_layers_cave_kit import read
from pb_zone_deep_lay import blank, flipped, inside, lay
from pb_zone_deep_labels import labels_of
from pb_zone_deep_tones import luminance, pictured, rgb

WIDE, TALL = 864, 216
# the painting read smaller: what stands further off has smaller stones
DRAWN = 430
WATERLINE = 172
COLD = np.array([rgb(tone) for tone in ('143641', '1a424e', '224f5c', '2b5d6a', '376d79', '487f88')], np.uint8)
WARM = np.array([rgb(tone) for tone in ('1a3a44', '264850', '35545a', '475f60', '5c6e68', '737e70')], np.uint8)
LAMP = [rgb('ffd98a'), rgb('f0a24a')]
# what a far lamp lights of the haze about it: columns and rows from its glass, a drawn star and no disc
GLOW = {'8a7a4e': [(-1, 0), (4, 0), (1, -2), (1, 4), (2, 4)],
        '4e6a5c': [(-2, -1), (-2, 1), (5, -1), (5, 1), (0, -3), (2, -3), (0, 5), (3, 5), (-4, 0), (7, 0), (1, 7)]}
SHAPES = {
    'mount': [(342, 158), (376, 152), (386, 138), (404, 122), (412, 112), (430, 110), (430, 236), (340, 236),
              (344, 214), (356, 206), (362, 176)],
    'ledge': [(363, 76), (386, 70), (430, 66), (430, 118), (416, 110), (404, 100), (397, 118), (390, 108), (376, 94)],
    'isle': [(63, 204), (70, 180), (88, 176), (104, 170), (110, 160), (118, 170), (146, 176), (161, 182), (161, 204)],
    'reef': [(162, 224), (164, 214), (170, 192), (176, 204), (196, 198), (222, 212), (228, 224)],
    'shoal': [(306, 212), (312, 196), (336, 184), (346, 182), (352, 200), (386, 204), (386, 212)],
}
# a shape, its first column, the row of its foot, mirrored or not
STANDING = [
    ('reef', 18, 180, False), ('isle', 196, 186, True), ('shoal', 330, 180, False), ('reef', 404, 184, True),
    ('isle', 492, 182, False), ('reef', 606, 188, False), ('shoal', 672, 180, True), ('mount', 780, 204, False),
]
# the old line: its first and last column, the row of its deck, how far apart its legs stand
LINE = (470, 800, 112, 23)
LAMPS = [(502, 99), (585, 99), (668, 99), (751, 99)]


def hazed(values):
    """Few tones, all of them of this air: the stone's own drawing without its own colours."""
    red, blue = values[..., 0].astype(int), values[..., 2].astype(int)
    step = np.digitize(luminance(values), (34, 56, 84, 118, 160))
    out = values.copy()
    out[..., :3] = np.where((red > blue + 18)[..., None], WARM[step], COLD[step])
    out[values[..., 3] == 0] = 0

    return out


def shape(name):
    corners = SHAPES[name]
    values = np.asarray(read('cavern-deep', DRAWN)).copy()
    red, blue = values[..., 0].astype(int), values[..., 2].astype(int)
    values[~inside(values.shape, corners) | (red < 0.44 * blue)] = 0
    left, top = min(x for x, _ in corners), min(y for _, y in corners)
    right, bottom = max(x for x, _ in corners), max(y for _, y in corners)
    piece = values[top:bottom, left:right]
    labels, count = labels_of(piece[..., 3] > 0)
    sizes = np.bincount(labels.ravel(), minlength=count + 1)
    piece[(labels > 0) & (sizes[labels] < 60)] = 0

    return hazed(piece)


def crowd(box, up):
    """Sleepers so far off that only their crowd is seen."""
    piece = np.asarray(read('bat-roost', 270, True).crop(box)).copy()

    return hazed(piece)[up:]


def filled(out, box, tone):
    left, top, right, bottom = box
    out[max(0, top):bottom, left:right] = [*tone, 255]


def old_line(out):
    first, last, deck, apart = LINE
    for number, x in enumerate(range(first + 6, last, apart)):
        foot = WATERLINE + 2 + (number * 5) % 7
        filled(out, (x, deck, x + 2, foot), COLD[1])
        filled(out, (x + 2, deck, x + 3, foot), COLD[0])
        for step in range(apart - 3):
            row = deck + 8 + (step if number % 2 else apart - step)
            filled(out, (x + 3 + step, row, x + 4 + step, row + 2), COLD[1])

    filled(out, (first, deck, last, deck + 3), COLD[1])
    filled(out, (first, deck, last, deck + 1), COLD[3])
    for x in range(first, last, 9):
        filled(out, (x, deck + 1, x + 1, deck + 3), COLD[0])

    for x, row in LAMPS:
        filled(out, (x - 1, row - 6, x, deck), COLD[0])
        filled(out, (x, row - 6, x + 5, row - 5), COLD[0])
        for tone, spots in GLOW.items():
            for across, down in spots:
                filled(out, (x + 3 + across, row - 3 + down, x + 4 + across, row - 2 + down), rgb(tone))
        filled(out, (x + 3, row - 3, x + 6, row + 1), LAMP[1])
        filled(out, (x + 4, row - 2, x + 5, row), LAMP[0])


def far_cart(out, x, deck):
    piece = np.asarray(read('mine-rail', 130, True).crop((96, 4, 126, 27))).copy()
    lay(out, hazed(piece), x, deck - piece.shape[0])


def mirrored_in_water(out):
    """What stands in the water shows under it, broken into lines and darker."""
    for row in range(1, 26):
        source = out[WATERLINE + 8 - row].copy()
        shown = (source[:, 3] > 0) & (out[WATERLINE + 8 + row, :, 3] == 0) & (row % 3 != 0)
        aside = np.roll(shown, (row * 5) % 3 - 1)
        out[WATERLINE + 8 + row, aside] = [*COLD[1 if row % 2 else 0], 255]


def dusk(name, lit=None):
    """A far layer in a lower light: full only round the fall (`lit`: its middle and reach), slate past it."""
    values = np.asarray(Image.open(BACKDROPS / f'{name}.png').convert('RGBA')).copy()
    columns = np.arange(values.shape[1])
    near = np.exp(-((columns - lit[0]) / lit[1]) ** 2) if lit else np.zeros(values.shape[1])
    share = np.round((0.76 + 0.24 * near) * 25) / 25
    # past the fall the air is teal, not the blue of the open day
    tint = np.stack([share * (0.8 + 0.2 * near), share * (0.97 + 0.03 * near), share * (0.93 + 0.07 * near)], axis=-1)
    values[..., :3] = np.round(values[..., :3] * tint[None])

    return folded(Image.fromarray(values, 'RGBA'), 64)


def main():
    save(dusk('deep-far'), 'deep-dusk-far.png')
    save(dusk('deep-columns', (283, 150)), 'deep-dusk-columns.png')
    out = blank(WIDE)
    old_line(out)
    far_cart(out, 616, LINE[2])
    for name, x, foot, flip in STANDING:
        piece = flipped(shape(name)) if flip else shape(name)
        lay(out, piece, x, foot - piece.shape[0])
    lay(out, flipped(shape('ledge')), -6, 30)
    lay(out, shape('ledge'), 812, 34)
    for box, x, up in (((206, 17, 266, 54), 92, 2), ((152, 17, 206, 48), 268, 3), ((206, 17, 266, 54), 420, 6),
                       ((107, 17, 151, 44), 560, 1), ((152, 17, 206, 48), 716, 2)):
        lay(out, crowd(box, up), x, 0)
    mirrored_in_water(out)
    save(pictured(out), 'deep-haze.png')


if __name__ == '__main__':
    main()
