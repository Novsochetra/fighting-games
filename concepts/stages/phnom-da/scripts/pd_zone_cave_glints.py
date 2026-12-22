"""What the flood throws back in the Cave: `cave-ripple`, the net of light it plays on the undersides and the
far wall over it, broken fine lines and never a patch, let through only under the floors; `cave-lull`, the
cold of the wall lying on its brown in long level streaks; and `cave-wet`, water shining along a lip."""
import numpy as np

from pd_fx_tools import looped, picture
from pd_hill_kit import rgba
from pd_zone_cave_brow import BROWS, brow

LINE = 196
FRAMES = 6
# the net's sheet over the zone: its first row, how many
TOP, TALL = 112, 82
WIDTH = 1152
# where it may fall, in offsets: from, to, the floor's underside there, how strong; between two of them it is masked off
OPEN = [(-8, 20, 160, 0.6), (20, 52, 152, 0.7), (52, 66, 168, 0.6), (134, 148, 184, 0.7), (148, 180, 168, 0.9), (180, 194, 176, 0.8),
        (262, 284, 142, 0.5), (309, 361, 134, 1.0), (422, 436, 160, 1.0), (436, 482, 152, 1.0), (518, 532, 160, 0.9), (532, 562, 152, 0.9),
        (758, 772, 152, 0.8), (772, 804, 136, 0.9), (804, 820, 128, 0.9), (820, 868, 122, 1.0), (900, 932, 152, 0.9), (932, 964, 160, 0.8),
        (964, 978, 176, 0.7), (1014, 1028, 152, 0.8), (1028, 1076, 144, 0.9), (1076, 1106, 160, 0.8)]
PALE, BRIGHT = np.array([64, 88, 80], float), np.array([128, 146, 104], float)


def ripple(frame):
    """Where two slow waves cross their own middle lies a line one pixel thick; the higher over the water, the
    fewer of them are left."""
    size = (TALL, WIDTH)
    first = looped(size, 30, 6, 451, frame, FRAMES)
    second = looped(size, 19, 5, 453, frame, FRAMES)
    y = np.arange(TALL)[:, None] + TOP
    over = np.clip((LINE - y) / 62, 0, 1)
    line = lambda wave: (wave[:-1] > 0) != (wave[1:] > 0)
    net = np.zeros(size, bool)
    net[:-1] |= line(first) & (second[:-1] > over[:-1] * 1.5 - 0.55)
    node = np.zeros(size, bool)
    node[:-1] = net[:-1] & (np.abs(second[:-1] - over[:-1] * 1.5 + 0.1) < 0.22)

    share = np.zeros(size)
    for left, right, foot, strong in OPEN:
        rows = (y[:, 0] >= foot + 2) & (y[:, 0] < LINE - 2)
        share[np.ix_(rows, np.arange(max(left, 0), right))] = strong
    # the lines come and go along themselves, and are never longer than a hand
    held = looped(size, 10, 5, 455, frame, FRAMES) > -0.05
    shown = net & held & (share > 0)
    strength = (share * (1 - over * 0.55))[..., None]
    colours = np.where(node[..., None], BRIGHT, PALE) * strength

    return picture(np.dstack([colours, np.where(shown, 255, 0)]))


# the squeeze's roof, low over its water: the lobe's own rock only, brightest along its underside
LOBE = (596, 80, 108, 46)


def lobe(frame):
    """The net again, but on stone over the water: short bright bands that slide along the roof's lowest rows."""
    left, top, width, height = LOBE
    first, last = BROWS['cave-brow-2'][0][0][0], left + width
    rock = rgba(brow('cave-brow-2'))[top:top + height, left - first:last - first, 3] > 0
    rock = np.pad(rock, ((0, height - rock.shape[0]), (0, width - rock.shape[1])))
    under = height - 1 - np.argmax(rock[::-1], axis=0)
    y = np.arange(height)[:, None]
    near = np.clip(1 - (under[None] - y) / 24, 0, 1) * (under[None] >= y) * rock
    wave = looped((height, width), 17, 5, 463, frame, FRAMES) + looped((height, width), 9, 3.4, 465, frame, FRAMES) * 0.5
    band = np.abs(wave - 0.25)
    share = np.where(band < 0.1, 1, np.where(band < 0.24, 0.45, 0)) * np.floor(near * 5) / 5
    colours = np.array([62, 96, 98], float) * share[..., None]

    return picture(np.dstack([colours, np.where(share > 0, 255, 0)]))


LULL = (104, 18)


def lull(frame):
    """Long thin dashes of slate blue, each row slid a little against the next, gone at both ends."""
    width, height = LULL
    wave = looped((height, width), 22, 1.6, 461, frame, 4)
    x, y = np.arange(width)[None], np.arange(height)[:, None]
    end = np.clip((1 - np.abs(x / width * 2 - 1)) * 2.4, 0, 1) * (1 - y / height * 0.7)
    shown = (wave > 0.75 - end * 0.62) & (y % 2 == 0) & (end > 0.08)
    colours = np.array([58, 84, 118], float) * (0.45 + 0.55 * end)[..., None]

    return picture(np.dstack([colours, np.where(shown, 255, 0)]))


def wet(frame, width=66):
    """Short pale dashes on a lip where water runs over it, some here, some there."""
    wave = looped((8, width), 6, 2, 471, frame, 4)[3:6]
    shown = wave > np.array([0.15, 0.55, 0.95])[:, None]
    colours = np.broadcast_to(np.array([[[150, 172, 182]], [[92, 112, 126]], [[60, 76, 90]]], float), (3, width, 3))

    return picture(np.dstack([colours, np.where(shown, 255, 0)]))
