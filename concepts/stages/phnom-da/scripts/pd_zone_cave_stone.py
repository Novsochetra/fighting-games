"""Flowstone that stands and hangs on the Cave's road: spires, drapery under the roof's edges, and the
pillars that join floor and roof."""
import numpy as np

from pd_hill_kit import fewer_colours, flipped, picture_of, rgba, without_specks
from pd_hill_pieces import piece
from pd_kit_cave import CREAM, ROCK
from pd_kit_matter import noise, paint, ramp

SHADE = (32, 27, 29)


def spire(tones, spot, random):
    """One stalagmite: a blunt tip, bands where the drips ran down it, a broad foot."""
    height, width = tones.shape
    x, tall, half = spot
    for up in range(int(tall)):
        share = up / tall
        wide = half * (1.05 - share) ** 0.62 * (1 + 0.1 * np.sin(up * 0.9 + x)) + 0.4
        foot = half * 0.7 * max(0, 1 - up / 4) ** 2
        row = height - 1 - up
        for column in range(int(np.floor(x - wide - foot)), int(np.ceil(x + wide + foot)) + 1):
            across = (column + 0.5 - x) / (wide + foot)
            if abs(across) > 1 or not 0 <= column < width:
                continue

            band = 0.8 * (np.sin(up * 0.95 + across * across * 1.8 + x) > 0.66)
            tone = 3.3 - across * 1.9 + share * 1.0 - band - 0.8 * max(0, 1 - up / 5) + random.normal(0, 0.12)
            tones[row, column] = 0.4 if across > 1 - 1.2 / (wide + foot) else tone


def spires(width, height, spots, seed, look=CREAM):
    """A cluster, the ones behind first: (x, tall, half its width)."""
    random = np.random.default_rng(seed)
    tones = np.full((height, width), np.nan)
    for spot in spots:
        spire(tones, spot, random)

    return shadowed(paint(tones, look))


def shadowed(pixels, rows=2):
    """Two rows of contact shade under what stands, which sink into the ground."""
    under = pixels[-1, :, 3] > 0
    foot = np.zeros((rows, pixels.shape[1], 4), np.uint8)
    foot[:, under] = (*SHADE, 150)
    foot[-1, under, 3] = 70

    return picture_of(np.vstack([pixels, foot]).astype(float))


def veil(width, height, seed):
    """Flowstone let down from a roof's edge: thin folds side by side, a few drawn out to a drip, its
    root lost in the rock's own shade."""
    random = np.random.default_rng(seed)
    x, folds = 1.0, []
    while x < width - 1:
        half = random.uniform(1.4, 3.1)
        side = abs((x + half) / width * 2 - 1)
        long = height * (1 - side ** 1.6 * 0.6) * random.choice((0.36, 0.5, 0.66, 1.0), p=(0.34, 0.3, 0.22, 0.14))
        folds.append((x + half * 0.8, half, max(long, 7)))
        x += half * random.uniform(1.2, 1.9)

    tones = np.full((height, width), np.nan)
    for middle, half, long in sorted(folds, key=lambda fold: fold[2]):
        for y in range(int(long)):
            share = y / long
            wide = half * (min(1, (1 - share) * 1.6) ** 0.6 * 0.8 + 0.2) + 1.8 * max(0, 1 - y / 5) ** 2
            wobble = 0.5 * np.sin(y * 0.35 + middle)
            for column in range(int(np.floor(middle - wide)), int(np.ceil(middle + wide)) + 1):
                across = (column + 0.5 - middle - wobble) / wide
                if abs(across) <= 1 and 0 <= column < width:
                    root = 2.4 * max(0, 1 - y / 7)
                    tone = 3.5 - across * 1.8 - share * 0.9 - root + random.normal(0, 0.15)
                    tones[y, column] = 0.5 if across > 1 - 1.1 / wide else max(tone, 0)

    return picture_of(paint(tones, CREAM).astype(float))


def cascade(width, height, seed):
    """A fall of stone down a face: out of a crack at its top, over three brows, each let down in
    folds over the next."""
    scene = np.zeros((height, width, 4))
    # how wide each brow is, where its top and its left end are, how far it is let down
    brows = ((0.3, 0.0, 0.5, 0.2), (0.5, 0.2, 0.42, 0.24), (0.42, 0.42, 0.46, 0.0), (0.56, 0.54, 0.46, 0.44))
    for i, (share, top, tall, along) in reversed(list(enumerate(brows))):
        wide, rows = round(width * share), round(height * tall)
        folds = rgba(veil(wide, rows, seed + i))
        brow = 1 - np.sqrt(np.maximum(0, 1 - (np.arange(wide) / (wide - 1) * 2 - 1) ** 2))
        left = round(width * along)
        for x in range(wide):
            y = round(top * height + brow[x] * 9)
            column = folds[: height - y, x]
            there = column[:, 3] > 0
            scene[y:y + len(column), left + x][there] = column[there]

    return picture_of(scene)


def shortened(pixels, rows):
    """Rows taken out of (or put into) the smooth middle of the shafts, spread evenly over it."""
    height = pixels.shape[0]
    first, last = round(height * 0.34), round(height * 0.62)
    middle = np.linspace(first, last - 1, last - first + rows - height).round().astype(int)

    return np.vstack([pixels[:first], pixels[middle], pixels[last:]])


def pillar(across, rows, flip=False):
    """The painted flowstone pillar without the dark roof it hung from, `rows` tall."""
    pixels = rgba(piece('flow-column', across))
    scale = across / 1568
    pixels = pixels[round(86 * scale):, : round(262 * scale)]
    brow = noise((pixels.shape[1], 8), (7, 8), 5)[0]
    for x in range(pixels.shape[1]):
        pixels[: int(5 + brow[x] * 4), x] = 0
    pixels = shortened(pixels, rows)
    solid = pixels[..., 3] > 0
    light = pixels[..., :3] @ np.array([0.3, 0.59, 0.11])
    dark = np.clip((60 - light) / 60, 0, 1)[..., None]
    pixels[..., :3] = np.where(solid[..., None], pixels[..., :3] + (ROCK[1] - pixels[..., :3]) * dark * 0.7, 0)
    out = without_specks(fewer_colours(picture_of(pixels), 24), 60)

    return flipped(out) if flip else out


RUST = ramp('#4a2a1c', '#6e3d22', '#94552b', '#b8713a')


def rust(width, height, seed):
    """Iron run down a face: a stain the stone shows through, thin streaks from a ragged crack, paler
    as they go."""
    random = np.random.default_rng(seed)
    out = np.zeros((height, width, 4))
    veins = noise((max(width, 24), height), (3, 18), seed)
    soft = noise((max(width, 24), height), (9, 7), seed + 1)
    for x in range(width):
        side = 1 - abs((x + 0.5) / width * 2 - 1)
        top = int(2 + (1 - side) * 7 + abs(veins[0, x]) * 5)
        long = height * (0.2 + 0.8 * side) * random.uniform(0.5, 1.0)
        for y in range(top, max(top, int(long))):
            share = y / long
            strong = veins[y, x] + 0.5 * side - share * 0.55
            if strong > 0.02:
                tone = int(np.clip(1.4 + soft[y, x] * 1.6 - share, 0, 3))
                out[y, x] = (*RUST[tone], 150 if strong > 0.3 else 96)

    return picture_of(out)
