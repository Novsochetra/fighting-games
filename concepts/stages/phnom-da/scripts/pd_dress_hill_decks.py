"""The hill's one deck that is a picture, the fallen tree; its feet end in two rows of shade that sink
into the ground."""
import numpy as np
from PIL import Image

from pd_dress_hill_lift import lift
from pd_dress_hill_tone import BARK, ZONES, ramped, toned

BAMBOO = [(48, 40, 34), (112, 78, 46), (186, 136, 74), (240, 206, 128)]


def pasted(width, height, *layers):
    canvas = Image.new('RGBA', (width, height))
    for picture, left, top in layers:
        spot = (max(left, 0), max(top, 0))
        canvas.alpha_composite(picture, spot, (max(-left, 0), max(-top, 0)))

    return canvas


def footed(picture, zone):
    """Shade under whatever touches the ground: under each leg, not from leg to leg."""
    pixels = np.asarray(picture)
    out = np.pad(pixels, ((0, 2), (0, 0), (0, 0))).copy()
    under = pixels[-1, :, 3] > 0
    wide = under | np.roll(under, 1) | np.roll(under, -1)
    out[-2, wide] = (*ZONES[zone]['dark'], 150)
    out[-1, under] = (*ZONES[zone]['dark'], 90)

    return Image.fromarray(out)


def levelled(picture, row, left, right):
    """Nothing stands over the walk row between two columns: stubs of branches are sawn off."""
    pixels = np.asarray(picture).copy()
    pixels[:row, left:right] = 0
    for x in range(left, right):
        if pixels[row, x, 3] == 0:
            pixels[row, x] = pixels[row + 1, x]

    return Image.fromarray(pixels)


def earth(picture, right):
    """The root plate came black: it gets the earth it tore out, streaked the way its roots run."""
    pixels = np.asarray(picture).copy()
    rng = np.random.default_rng(8)
    tones = [(46, 30, 24), (70, 44, 32), (98, 62, 42), (128, 84, 56)]
    middle = pixels.shape[0] / 2
    for y, x in zip(*np.nonzero((pixels[..., 3] > 0) & (pixels[..., :3].max(-1) < 46))):
        if x >= right:
            continue

        turn = np.arctan2(y - middle, right + 6 - x)
        shade = 1.2 + 1.3 * np.sin(turn * 15) + rng.normal(0, 0.35) - (y > middle) * 0.6
        pixels[y, x] = (*tones[int(np.clip(round(shade), 0, 3))], 255)

    return Image.fromarray(pixels)


def is_bark(pixels):
    red, green, blue = (pixels[..., i].astype(int) for i in range(3))

    return (blue > green - 22) & (red < 175) | (pixels[..., :3].max(-1) < 60)


# the trunk's torn end lies on the knoll's shoulder: this much of its bole is left out, so the stone beside the
# forge stays whole, and from this column its shade falls on that stone
CUT_OUT, KNOLL = 9, 112


def shortened(pixels):
    """The bole parted where two of its columns are most alike, its end moved up to the other half."""
    grey = pixels[..., :3].astype(int).sum(-1)
    at = min(range(80, 104), key=lambda column: np.abs(grey[:, column] - grey[:, column + CUT_OUT]).sum())
    out = np.zeros_like(pixels)
    out[:, :at], out[:, at:-CUT_OUT] = pixels[:, :at], pixels[:, at + CUT_OUT:]

    return out


def resting(picture):
    """One line of shade where its end touches the stone."""
    pixels = np.asarray(picture).copy()
    solid = pixels[..., 3] > 0
    near = np.pad(solid, ((1, 0), (0, 0)))[:-1] | np.pad(solid, ((0, 0), (1, 0)))[:, :-1]
    near[:, :KNOLL] = False
    pixels[near & ~solid] = (26, 10, 14, 170)

    return Image.fromarray(pixels)


def long_trunk():
    tree = lift('trunk-bridge-r2b', 0, 128, 24)
    bark = ramped(tree, BARK, is_bark)
    body = levelled(earth(tree, 20), 19, 21, 126)
    wood = levelled(bark, 19, 21, 126)
    pixels = np.asarray(wood).copy()
    pixels[:, :21] = np.asarray(body)[:, :21]
    pixels[38:, :24] = 0

    return resting(toned(Image.fromarray(shortened(pixels)), 'cut'))


def pole(canvas, start, end):
    """A bamboo pole between two points: three pixels thick, lit on its upper side, with its nodes."""
    pixels = np.asarray(canvas).copy()
    (left, top), (right, foot) = start, end
    steps = max(abs(right - left), abs(foot - top))
    for step in range(steps + 1):
        x = int(round(left + (right - left) * step / steps))
        y = int(round(top + (foot - top) * step / steps))
        node = step % 9 == 4
        for across, tone in ((-1, 3), (0, 2), (1, 1), (2, 0)):
            if 0 <= y + across < pixels.shape[0] and 0 <= x < pixels.shape[1]:
                pixels[y + across, x] = (*BAMBOO[max(tone - node, 0)], 255)

    return Image.fromarray(pixels)


def scaffold(width, height):
    """A stage of the raiders' scaffold: boards on two bamboo legs, crossed by two braces, never by
    even bars, so it cannot be taken for something to climb."""
    frame = np.asarray(lift('scaffold', 0, 52)).copy()
    near = np.zeros(frame.shape[1], bool)
    near[8:15] = near[39:47] = True
    frame[10:, ~near] = 0

    canvas = Image.new('RGBA', (width, height))
    canvas = pole(canvas, (9, 13), (width - 7, height - 4))
    canvas = pole(canvas, (width - 7, 13), (9, height - 4))
    stretch = width - 51
    right = 28 + stretch
    frame = Image.fromarray(frame)
    head, leg = frame.crop((0, 0, 51, 11)), frame.crop((0, 11, 51, 22))
    legs = pasted(width, 11, (leg.crop((0, 0, 28, 11)), 0, 0), (leg.crop((28, 0, 51, 11)), right, 0))
    lengths = [(legs.crop((0, 0, width, min(11, height - top))), 0, top) for top in range(11, height, 11)]
    boards = [(head.crop((20, 0, 28, 11)), 28 + 8 * i, 0) for i in range((stretch + 7) // 8)]
    head = pasted(width, 11, (head.crop((0, 0, 28, 11)), 0, 0), *boards, (head.crop((28, 0, 51, 11)), right, 0))
    canvas.alpha_composite(pasted(width, height, *lengths, (head, 0, 0)))

    return toned(canvas, 'terrace')


def decks():
    """name: (picture, walk row)."""
    return {'pdTrunk96': (footed(long_trunk(), 'cut'), 19)}
