"""The raiders' cargo hoist and what hangs, stands and passes round it: the hoist with its lamp low
and lit, its rope, the weight that balances it, the guide timbers either side,
its stage in the cave and its head frame on the terrace."""
import numpy as np
from PIL import Image

from pd_art import painting, trimmed
from pd_dress_hill_lift import lift, without_blush, without_strays
from pd_dress_hill_tone import toned
from pd_rides_rope import HEMP, TIMBER, coloured, dim_rope, guides, on, twisted

FLAME = [(255, 246, 206), (255, 214, 118), (246, 160, 58), (196, 98, 34)]
# turned low while the raiders still hold the chamber
LOW = [(255, 206, 112), (232, 146, 58), (150, 84, 38), (74, 52, 38)]
DECK_ROW = 76
LAMP = (103, 38)


def clean(picture):
    return toned(without_strays(without_blush(picture)), 'raid')


def glazed(pixels, colours):
    """The lantern's glass in four tones, brightest in its middle."""
    x, y = LAMP
    for row in range(y - 4, y + 5):
        for column in range(x - 4, x + 5):
            red, green, blue = pixels[row, column, :3].astype(int)
            far = np.hypot(column - x, (row - y) * 0.9)
            if far < 4 and red > 110 and red >= blue:
                pixels[row, column, :3] = colours[min(int(far), 3)]

    return pixels


def flat_deck(pixels):
    """The painting shows a sliver of the planks' tops: seen from the side there is only their edge,
    lit along its upper row."""
    row = DECK_ROW
    posts = np.zeros(pixels.shape[1], bool)
    for left, right in ((12, 23), (98, 109), (25, 32), (45, 52), (70, 76), (89, 95)):
        posts[left:right] = True
    pixels[row - 2 : row, ~posts] = 0
    edge = pixels[row, :, :3].astype(int)
    solid = pixels[row, :, 3] > 0
    light = np.minimum(edge + (54, 50, 38), 255)
    pixels[row, solid & ~posts, :3] = light[solid & ~posts]

    return pixels


# the spare rope on its peg: a coil of three turns drawn long by its weight, bound where it hangs;
# 0 to 4 are the hemp's tones, w and d the peg's
COIL = ['......wwwww', '...034ddddd', '..04321wdww', '..0344310..', '..0222110..', '.034434310.', '.04130.2310', '0342130.241',
        '0413.20.132', '0431.30.241', '0342.20.132', '0413.30.241', '0431.20.132', '0342.30.241', '0413.20.132', '0431.30.241',
        '0342.20.132', '.0413020241', '.0431302310', '..034123210', '..004431100', '....02210..', '.....000...']


def coiled(pixels):
    """The painting's ring on the left post had no strands: a coil of rope hangs there."""
    pixels[19:46, 0:11] = 0
    inks = {'w': TIMBER[4], 'd': TIMBER[1], **{str(tone): colour for tone, colour in enumerate(HEMP)}}
    for row, line in enumerate(COIL):
        for column, mark in enumerate(line):
            if mark != '.':
                pixels[20 + row, column] = (*inks[mark].astype(int), 255)

    return pixels


# the wheel of the other painting, by its middle there and here, and how far it reaches
WHEEL = ((57, 10), (59, 14), 9)
# its pin: a square of dull iron, no hole in it and nothing white, or it looks back
PIN = ['.232.', '23321', '33221', '32210', '.110.']
IRON = [(24, 22, 26), (52, 54, 58), (78, 82, 84), (104, 110, 110), (138, 146, 142)]


def sheaved(pixels, other):
    """The painting's rope ran down over the wheel's axle and left a dark hole either side of it, a pair of eyes:
    the wheel of its sister, on one iron pin, goes over them, inside the old one's rim."""
    (from_x, from_y), (x, y), reach = WHEEL
    down, across = np.mgrid[-reach : reach + 1, -reach : reach + 1]
    wheel = other[from_y - reach : from_y + reach + 1, from_x - reach : from_x + reach + 1].copy()
    wheel[5:14, 5:14] = wheel[[2] * 9, 5:14]
    spot = pixels[y - reach : y + reach + 1, x - reach : x + reach + 1]
    here = (np.hypot(across, down) < reach + 0.3) & (wheel[..., 3] > 0)
    spot[here] = wheel[here]
    spot[here & (np.abs(np.hypot(across, down) - reach + 1.5) < 0.6), :3] //= 2
    for row, line in enumerate(PIN):
        for column, tone in enumerate(line):
            if tone != '.':
                spot[reach - 2 + row, reach - 2 + column] = (*IRON[int(tone)], 255)

    return pixels


def hoist():
    body, sister = (np.asarray(clean(trimmed(painting(name, None, 24)))).copy() for name in ('hoist-r2', 'hoist-b'))
    body = sheaved(coiled(flat_deck(body)), sister)

    return glazed(body.copy(), LOW), glazed(body.copy(), FLAME)


def weight():
    """The balance: a crate of rubble on its rope, which passes going down as the hoist goes up."""
    crate = np.asarray(clean(lift('hoist-gear', 3, 27, gap=0)))
    tall = 236
    canvas = np.zeros((tall, 27, 4), np.uint8)
    on(canvas, dim_rope(tall - crate.shape[0] + 4), 11, 0)
    for side in (-1, 1):
        for step in range(11):
            canvas[tall - crate.shape[0] - 12 + step, 13 + side * step, :] = (*HEMP[3 if side < 0 else 2].astype(int), 255)
            canvas[tall - crate.shape[0] - 11 + step, 13 + side * step, :] = (*HEMP[0].astype(int), 255)

    return on(canvas, crate, 0, tall - crate.shape[0])


def pictures():
    out, lit = hoist()

    return {name: Image.fromarray(pixels) for name, pixels in {
        'ride/hoist': out,
        'ride/hoist-lit': lit,
        'ride/hoist-rope': coloured(twisted(), HEMP),
        'ride/hoist-line': dim_rope(1584),
        'ride/hoist-weight': weight(),
        'ride/hoist-guide': guides(),
    }.items()}
