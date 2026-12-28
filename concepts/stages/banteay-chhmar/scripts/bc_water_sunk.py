"""What lies and grows in Banteay Chhmar's clear water, as pieces of dressing a zone sets out by name
(src/data/backdrops/banteay-chhmar-drowned.js): plain fallen stones of our own paintings seen through
water, a boat's old ribs in the baray, lotus stems with their roots, weed that sways and bubbles.
Nothing carved with a figure lies broken down there.

    dress/bc-sunk-<name>           a thing, its foot in a drift of silt with stones against it
    dress/bc-weed-<a..c>-0..3      weed, swaying
    dress/bc-stems-<low..deep>-0..3  lotus stems from their roots to the line, leaves seen from below
    dress/bc-bubbles-0..7          a string of bubbles rising from the floor to the line

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python bc_water_sunk.py
"""
import numpy as np
from PIL import Image

from bc_art import painting, pieces, save, trimmed
from bc_fit import folded
from bc_water_stones import LIT, LOW, PALE, SHADE, blank, boulder, laid, sunk

FRAMES = 4
LEAF = [(40, 90, 76), (70, 122, 84), (122, 164, 98), (186, 204, 134)]
STEM = [(42, 92, 80), (92, 140, 98), (160, 190, 124)]
ROOT = (66, 98, 84)
AIR = [(232, 248, 232), (168, 214, 196), (104, 162, 152)]


def cut(name, index, colours=10, turn=0):
    picture = folded(pieces(painting(name))[index], colours)
    if turn:
        picture = picture.rotate(turn, Image.Resampling.NEAREST, expand=True)

    return trimmed(picture)


def in_silt(piece, buried, seed, drown=True):
    """Its foot goes down into a drift that thins out to both sides, small stones against it."""
    thing = sunk(piece) if drown else piece
    width, height = piece.width + 18, piece.height + 3
    canvas = blank(width, height)
    canvas[: piece.height, 9 : 9 + piece.width] = np.asarray(thing)

    rng = np.random.default_rng(seed)
    away = np.abs(np.arange(width) - (width - 1) / 2) / (width / 2)
    drift = np.round((buried + 3) * (1 - away**2) + rng.uniform(-0.6, 0.6, width)).clip(0).astype(int)
    for x, tall in enumerate(drift):
        if tall > 0:
            canvas[height - tall :, x] = (*SHADE, 255)
            canvas[height - tall, x] = (*LOW, 255)

    for x, wide in ((6, 9), (width - 16, 11), (width // 2 - 6, 7)):
        laid(canvas, boulder(wide, wide * 5 // 9 + 1, seed + x), x, height)

    return Image.fromarray(canvas)


def ribs():
    """The keel and ribs of a boat that never rose again, half under the silt."""
    canvas = blank(62, 22)
    for x in range(2, 60):
        row = 18 - int(3 * ((x - 31) / 29) ** 2)
        canvas[row - int(9 * max(0, (x - 46) / 14) ** 2) : 20, x] = (*SHADE, 255)
        canvas[row - int(9 * max(0, (x - 46) / 14) ** 2), x] = (*PALE, 255)

    for x, tall in ((9, 9), (17, 13), (25, 11), (33, 14), (41, 8)):
        for up in range(tall):
            lean = (up * up) // 40
            canvas[17 - up, x + lean] = (*(LIT if up == tall - 1 else PALE), 255)
            canvas[17 - up, x + lean + 1] = (*LOW, 255)

    return Image.fromarray(canvas)


def swaying(draw, width, height):
    frames = []
    for frame in range(FRAMES):
        canvas = blank(width, height)
        draw(canvas, 2 * np.pi * frame / FRAMES)
        frames.append(Image.fromarray(canvas))

    return frames


def dot(canvas, x, y, tone):
    if 0 <= y < canvas.shape[0] and 0 <= x < canvas.shape[1]:
        canvas[int(y), int(x)] = (*tone, 255)


def weed(canvas, turn, blades):
    """Ribbons out of one tuft that lean with the drift and ripple upward, pale at their tips."""
    height, width = canvas.shape[:2]
    middle = width * 0.36
    for x, tall, lean, beat in blades:
        root = round(middle + (x - middle) * 0.5)
        for up in range(tall):
            share = up / tall
            sway = np.sin(turn + beat - share * 3.4) * 2.1 * share
            at = round(root + (x - root) * min(1, share * 2.4) + lean * share**1.7 + sway)
            tone = LEAF[0] if share < 0.35 else LEAF[1] if share < 0.78 else LEAF[2]
            dot(canvas, at + 1, height - 1 - up, LEAF[0] if share < 0.7 else LEAF[1])
            dot(canvas, at, height - 1 - up, tone)
            if up % 6 == 4 and share < 0.8:
                side = 2 if (up // 6 + x) % 2 else -1
                dot(canvas, at + side, height - 2 - up, LEAF[1])
                dot(canvas, at + side + np.sign(side), height - 3 - up, LEAF[2])


WEEDS = {
    'a': (24, 13, [(5, 8, 2, 0), (8, 12, 4, 0.8), (11, 10, 5, 1.7), (14, 7, 5, 2.4), (9, 6, 0, 3)]),
    'b': (32, 20, [(5, 12, 2, 0.4), (9, 19, 4, 0), (12, 15, 6, 1.2), (16, 18, 7, 2), (20, 10, 5, 2.9)]),
    'c': (38, 32, [(5, 18, 2, 0.3), (9, 31, 5, 0), (13, 24, 7, 1.1), (18, 29, 8, 1.9), (23, 17, 7, 2.7)]),
}


def leaf_below(canvas, x, half, top):
    """A lotus leaf on the line, seen from under it: a shallow dish, lit through, its veins darker."""
    for step in range(-half, half + 1):
        away = abs(step) / half
        droop = 1 if away > 0.8 else 0
        for down in range(droop, 1 + (away < 0.86) + (away < 0.5)):
            tone = LEAF[3] if down == droop else LEAF[1] if (abs(step) + 1) % 4 else LEAF[0]
            dot(canvas, x + step, top + down, tone)


def bud(canvas, x, top, tones):
    for row, (left, right) in enumerate([(0, 0), (-1, 0), (-1, 1), (-2, 1), (-2, 2), (-1, 1)]):
        for across in range(left, right + 1):
            dot(canvas, x + across, top + row, LEAF[1] if row > 4 else tones[0] if across < 1 else tones[1])


def stems(canvas, turn, plants):
    """Lotus stems rise out of a knot of roots, straight and then over to their leaves on the line;
    they give by a pixel as the water goes by."""
    height, width = canvas.shape[:2]
    middle = width // 2
    for reach in (-11, -7, -4, 4, 8, 12):
        for step in range(abs(reach)):
            low = step > abs(reach) * 0.55
            dot(canvas, middle + step * np.sign(reach), height - 2 + low, ROOT if step % 5 else LOW)

    for i, (x, top, half) in enumerate(plants):
        root = middle + (i - len(plants) / 2) * 3
        for row in range(height - 2, top, -1):
            share = (height - 2 - row) / max(1, height - 2 - top)
            give = np.sin(turn + i * 1.3) * 1.2 * np.sin(share * np.pi)
            at = round(root + (x - root) * share**2.1 + give)
            dot(canvas, at + 1, row, STEM[0])
            dot(canvas, at, row, STEM[2] if share > 0.75 else STEM[1])
        if half:
            leaf_below(canvas, x, half, top)
        else:
            bud(canvas, x, top, (LIT, PALE))


STEMS = {
    'low': (52, 21, [(8, 0, 7), (20, 5, 0), (29, 0, 5), (43, 0, 6)]),
    'mid': (56, 32, [(9, 0, 8), (21, 10, 0), (31, 0, 5), (39, 15, 0), (47, 0, 7)]),
    'deep': (64, 44, [(10, 0, 9), (22, 17, 0), (34, 0, 6), (43, 9, 0), (54, 0, 8)]),
}


def bubbles(frame, height=36, count=5):
    canvas = blank(9, height)
    for i in range(count):
        share = ((i + frame / 8) / count) % 1
        x, y = round(4 + 2.2 * np.sin(share * 9 + i)), round((height - 1) * (1 - share))
        dot(canvas, x, y, AIR[0])
        if share > 0.45:
            for across, down, tone in ((1, 0, AIR[1]), (0, 1, AIR[1]), (1, 1, AIR[2])):
                dot(canvas, x + across, y + down, tone)

    return Image.fromarray(canvas)


def things():
    return {
        'blocks': in_silt(cut('gallery-front', 2), 2, 1),
        'plinth': in_silt(cut('gallery-front', 0), 4, 2),
        'frieze': in_silt(cut('gallery-front', 1), 3, 3),
        'stack': in_silt(cut('yard-near-r2b', 0), 3, 4),
        'slab': in_silt(cut('yard-near-r2b', 1, turn=14), 4, 5),
        'jar': in_silt(cut('bed-near', 4, turn=-70), 4, 6),
        'ribs': in_silt(ribs(), 3, 7, drown=False),
    }


def build():
    out = {f'bc-sunk-{name}': picture for name, picture in things().items()}
    for name, (width, height, blades) in WEEDS.items():
        frames = swaying(lambda canvas, turn, own=blades: weed(canvas, turn, own), width, height)
        out.update({f'bc-weed-{name}-{i}': frame for i, frame in enumerate(frames)})

    for name, (width, height, plants) in STEMS.items():
        frames = swaying(lambda canvas, turn, own=plants: stems(canvas, turn, own), width, height)
        out.update({f'bc-stems-{name}-{i}': frame for i, frame in enumerate(frames)})

    out.update({f'bc-bubbles-{frame}': bubbles(frame) for frame in range(8)})

    return out


if __name__ == '__main__':
    for name, picture in build().items():
        save(picture, f'dress/{name}.png')
    print('sunk written')
