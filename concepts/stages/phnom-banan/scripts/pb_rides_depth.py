"""The light at the bottom of the fall, the hole he goes in by and the mouth he comes out of."""
import numpy as np

from pb_kit_cave_matter import line, noise, on_ramps
from pb_rides_draw import coloured
from pb_rides_fall_wall import DEEP_LEFT, HERO
from pb_rides_matter import CREAM, RAMPS
from pb_rides_shaft import shifted

RING, STEPS = (184, 72), 16
COLD = np.array([(63, 122, 130), (120, 178, 176), (190, 226, 212), (236, 250, 236)])
HALF = 66


def stepped(share, size, colour, levels=5):
    """Light or dark that comes in plain steps, not in a weave: each step one strength, its edge as uneven
    as breath on glass."""
    uneven = noise(size, (30, 22), 7) * 0.5 + noise(size, (7, 6), 8) * 0.3
    step = np.clip(np.floor(share * levels + uneven * np.clip(share * 6, 0, 1)), 0, levels)
    out = np.zeros((size[1], size[0], 4), np.uint8)
    out[..., :3] = colour
    out[..., 3] = step / levels * 255
    out[step == 0] = 0

    return out


def rings():
    """The hole at the bottom of the way with the Deep's light in it, from a spark to as wide as the way
    down: its broken rim caught by the light, brightest mist in its middle, a little of it on the air."""
    wide, tall = RING
    out = np.zeros((tall * STEPS, wide, 4), np.uint8)
    y, x = np.mgrid[0:tall, 0:wide]
    turn = np.arctan2((y - (tall - 1) / 2) * 2.7, x - (wide - 1) / 2) / (2 * np.pi) % 1
    broken = np.interp(turn, np.arange(97) / 96, np.append(line(96, 7, 3), line(96, 7, 3)[0]))

    for step in range(STEPS):
        half = 4 + (step / (STEPS - 1)) ** 1.35 * 66
        far = np.hypot(x - (wide - 1) / 2, (y - (tall - 1) / 2) * 2.7) / half
        rim = 1 + broken * min(0.16, half * 0.004)
        spot = out[step * tall:(step + 1) * tall]
        for reach, strength in ((1.34, 60), (1.18, 120)):
            spot[far < rim * reach] = (*COLD[0], strength)

        # its middle is the lit mist far under it, paler the further in
        spot[far < rim] = (*COLD[1], 255)
        spot[far < rim * 0.8 - 0.06 * (y < tall / 2)] = (*COLD[2], 255)
        spot[far < rim * 0.52] = (*COLD[3], 255)

        # the near side of the stone it opens in stands dark against it, the far side is lit
        thick = 0.1 + 1.3 / half
        lip = (far > rim * (1 - thick)) & (far < rim)
        spot[lip & (y < tall / 2)] = (*COLD[3], 255)
        spot[lip & (y >= tall / 2)] = (*COLD[0], 255)

    return out


def glow(size=(384, 150)):
    """What of it climbs the walls."""
    y, x = np.mgrid[0:size[1], 0:size[0]]
    share = (y / size[1]) ** 1.5 * np.clip(1.2 - np.abs(x - size[0] / 2) / (size[0] / 2) * 0.7, 0, 1)

    return stepped(share, size, COLD[0], 6)


def hole(picture, open_):
    """What shows where the planks were: the way down's first rows, the ends of the stone it was cut
    through, and pale crust hanging over both its edges."""
    rows = 48
    wide = slice(HERO - HALF, HERO + HALF)
    mask = open_[:rows]
    rim = mask | shifted(mask, 1, 3) | shifted(mask, 1, -3)
    out = picture[:rows, wide].copy()
    out[~rim[:, wide]] = 0
    # the lantern over it lights only this, so it goes dark by its last row to meet the wall under it
    out[..., :3] = (out[..., :3] * np.interp(np.arange(rows), (14, rows - 1), (1, 0.52))[:, None, None]).astype(np.uint8)
    left, right = int(np.argmax(mask[2])) - HERO + HALF, int(mask.shape[1] - np.argmax(mask[2][::-1])) - HERO + HALF
    for column in range(-9, 11):
        for edge, way in ((left, 1), (right - 1, -1)):
            deep = int(5 + 3 * np.sin(column * 0.7 + edge) - max(0, column) * 0.35 + 2 * (column % 5 == 0))
            tones = np.interp(np.arange(max(deep, 2)), (0, 1, 3, 9), (7.6, 6.4, 4.8, 2.2)) - (way < 0) * 0.4
            tones[-1] = 1.4
            out[: len(tones), edge + way * column] = coloured(tones[:, None], CREAM)[:, 0]

    return out


def mouth(picture, open_):
    """The shaft's last rows hanging into the Deep behind its roof, broken off in points."""
    first, wide, rows = DEEP_LEFT - 20, 156, 58
    piece = picture[-rows:, first:first + wide][::-1].copy()
    piece[open_[-rows:, first:first + wide][::-1]] = 0
    down = 24 + 13 * np.sin(np.arange(wide) / 15 + 1) + line(wide, 5, 8) * 9 + line(wide, 2, 9) * 4
    piece[np.arange(rows)[:, None] >= down[None]] = 0
    share = np.clip(np.arange(rows)[:, None] / np.maximum(down[None], 1), 0, 1)
    solid = piece[..., 3] > 0
    piece[..., :3] = (piece[..., :3] * (0.95 - 0.3 * share)[..., None]).astype(np.uint8)
    piece[solid] = on_ramps(piece, RAMPS)[solid]

    return piece
