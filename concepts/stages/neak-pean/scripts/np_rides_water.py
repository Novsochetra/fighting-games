"""The rides' small moving things: a candle going out under the water, and the lake's carp that leap
beside the raft (`dress/cw-carp-0`). The candles' flames are np_rides_flames.py's, the water itself
is painted: np_water_rides.py."""
import numpy as np
from PIL import Image

from np_art import BACKDROPS
from np_rides_matter import saved
from np_water_pieces import crowns

CREST, BODY, DEEP = (196, 240, 224), (42, 138, 136), (18, 84, 96)
SMOKE = (188, 184, 168)


def hiss(frame):
    """A candle going out as the water closes over it: the thread of smoke its wick lets go of, which climbs,
    bends and breaks up, and a few bubbles under it."""
    wide, tall, line = 22, 58, 34
    out = np.zeros((tall, wide, 4), np.uint8)
    foot, long = ((0, 4), (2, 9), (6, 12), (12, 12), (18, 10), (24, 6))[frame]
    for step in range(foot, foot + long):
        gone = frame > 2 and step % (7 - frame) == 0
        column = 11 + round(1.6 * np.sin(step / 3.6 + frame * 0.5) * min(1, step / 8))
        if not gone:
            out[line - 1 - step, column] = (*SMOKE, 170 - frame * 22)

    for i in range(6):
        row = line + 3 + (i * 7 - frame * 4) % 21
        if row < tall and i + frame < 9:
            out[row, 11 + (i * 2 + frame) % 3 - 1] = (*CREST, 150)

    return Image.fromarray(out)


def same(one, other):
    return (one == other).all(-1)[..., None]


def doubled(pixels):
    """Twice as large with its slopes kept (Scale2x), so that a turn leaves no broken steps."""
    edged = np.pad(pixels, ((1, 1), (1, 1), (0, 0)), mode='edge')
    up, down, left, right = edged[:-2, 1:-1], edged[2:, 1:-1], edged[1:-1, :-2], edged[1:-1, 2:]
    open_ = ~same(up, down) & ~same(left, right)
    out = np.empty((pixels.shape[0] * 2, pixels.shape[1] * 2, 4), np.uint8)
    out[::2, ::2] = np.where(open_ & same(left, up), left, pixels)
    out[::2, 1::2] = np.where(open_ & same(up, right), right, pixels)
    out[1::2, ::2] = np.where(open_ & same(left, down), left, pixels)
    out[1::2, 1::2] = np.where(open_ & same(down, right), right, pixels)

    return out


def turned(picture, angle):
    """A sprite turned without soft pixels: grown eight times, turned, read back pixel by pixel."""
    big = Image.fromarray(doubled(doubled(doubled(np.asarray(picture)))))
    big = big.rotate(angle, Image.Resampling.NEAREST, expand=True)
    pixels = np.asarray(big)

    return Image.fromarray(pixels[4::8, 4::8].copy())


def splash(sheet, x, row, look):
    crown = crowns()[look]
    sheet.alpha_composite(crown, (max(0, x - crown.width // 2), row + 1 - crown.height))


def carp():
    """Eight frames of one leap, out of the water at the left and into it at the right, then calm. It is the
    causeway's olive carp, mended by hand, that leaps."""
    fish = Image.open(BACKDROPS / 'dress/cw-carp-0.png').convert('RGBA')
    surface = 38
    path = ((14, 36, 55), (20, 24, 40), (28, 14, 15), (38, 16, -20), (46, 27, -45), (51, 38, -60))
    frames = []
    for i in range(8):
        sheet = Image.new('RGBA', (64, 46))
        if i < len(path):
            x, y, angle = path[i]
            body = turned(fish, angle)
            sheet.alpha_composite(body, (x - body.width // 2, y - body.height // 2))
            below = np.asarray(sheet).copy()
            below[surface + 1:] = 0
            sheet = Image.fromarray(below)

        if i in (0, 1):
            splash(sheet, 13, surface, 3 - i)

        if i in (5, 6):
            splash(sheet, 50, surface, 3 - (i - 5) * 2)

        frames.append(sheet)

    return frames


def build():
    for i in range(6):
        saved(hiss(i), f'np-hiss-{i}', 12)

    for i, picture in enumerate(carp()):
        saved(picture, f'np-carp-{i}', 24)
        saved(picture.transpose(Image.Transpose.FLIP_LEFT_RIGHT), f'np-carp-back-{i}', 24)
