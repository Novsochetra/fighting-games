"""What grows on the old stones out on the water: moss over their lips and grass on the moss."""
import numpy as np
from PIL import Image

from bm_kit_matter import noise
from bm_scene_crossing_parts import RAMPS


def mossy(image, seed, share=0.2):
    """Moss that has crept over the lip in patches and hangs in single strands."""
    pixels = np.asarray(image).copy()
    solid = pixels[..., 3] > 0
    moss, random = RAMPS['moss'], np.random.default_rng(seed)
    grow = noise((image.width, 2), (17, 2), seed)[0] + noise((image.width, 2), (6, 2), seed + 1)[0] * 0.5
    for x in np.flatnonzero(solid.any(0)):
        top = solid[:, x].argmax()
        thick = int(np.clip(round((grow[x] + share) * 3.2), 0, 3))
        long = thick + (int(random.integers(1, 4)) if thick and random.uniform() < 0.3 else 0)
        for y in range(top, min(image.height, top + long)):
            if solid[y, x]:
                pixels[y, x, :3] = moss[5 if y == top else 4 if y < top + 2 else 3 if y < top + long - 1 else 2]

    return Image.fromarray(pixels)


def grassed(image, seed, every=7):
    """Blades of grass on whatever moss lies along the top."""
    pixels = np.asarray(image).copy()
    solid, random = pixels[..., 3] > 0, np.random.default_rng(seed)
    for x in range(int(random.integers(2, every)), image.width - 4, 1):
        top = solid[:, x].argmax()
        if not solid[top, x] or top < 7 or random.uniform() > 1 / every:
            continue

        lean = random.choice((-1, 1))
        for up in range(1, int(random.integers(3, 7))):
            pixels[top - up, x + lean * (up // 3)] = (*RAMPS['moss'][min(5, 2 + up)], 255)

    return Image.fromarray(pixels)


def tongues(random, left, right, thick):
    """How far the moss of one patch lets itself down at each column: three or four tongues of their own
    lengths, the bare lip showing where two of them part."""
    deep = np.zeros(right - left)
    middle = random.uniform(0.3, 0.6) * (right - left)
    count = max(2, round((right - left) / 6))
    for number in range(count):
        at = (number + random.uniform(0.2, 0.8)) / count * (right - left)
        long = thick * random.uniform(0.6, 1.5) * (1.15 - abs(at - middle) / (right - left))
        own = random.uniform(1.6, 3.2)
        deep = np.maximum(deep, long * np.clip(1 - (np.abs(np.arange(right - left) + 0.5 - at) / own) ** 2, 0, 1))

    return deep


def cushions(stones, spans, seed):
    """Moss on the top of a drawing in tones (bm_scene_crossing_pillars.py), only where `spans` say it has
    settled: a bright pile over the lip, tongues of it down the face with their own shade under them."""
    random = np.random.default_rng(seed)
    solid = ~np.isnan(stones.tones)
    for left, right, thick in spans:
        deep = tongues(random, left, right, thick)
        for x, long in zip(range(left, right), deep):
            if not (0 <= x < solid.shape[1]) or not solid[:, x].any():
                continue

            top, long = solid[:, x].argmax(), max(1, round(long))
            for down in range(long):
                share = down / max(1, long - 1)
                tone = 5 if down == 0 else 4 if share < 0.4 else 3 if share < 0.75 else 2
                if top + down < solid.shape[0] and solid[top + down, x]:
                    stones.put(top + down, x, (tone - (x % 5 == 3 and down > 0),), 'moss')

            if long > 2:
                stones.add(slice(top + long, top + long + 2), slice(x, x + 2), -0.8)

    return stones


def tufts(image, places, seed):
    """Grass in tufts, (column, how tall): five blades that part at the root and bend over at their tips,
    air between them, the sun on the ones that lean into it."""
    pixels = np.asarray(image).copy()
    solid, random = pixels[..., 3] > 0, np.random.default_rng(seed)
    leaf = RAMPS['leaf']
    for column, tall in places:
        top = solid[:, column].argmax()
        for lean, share_of in ((1.0, 0.8), (-1.0, 0.75), (0.5, 1.05), (-0.45, 1.25), (0.08, 1.45)):
            long = round(tall * share_of * random.uniform(0.85, 1.2))
            for up in range(1, long + 1):
                share = up / long
                x, y = round(column + lean * (1 + long * 0.75 * share ** 1.5)), top - round(up * (1 - 0.3 * abs(lean) * share))
                if 0 <= x < image.width and y >= 0:
                    pixels[y, x] = (*leaf[2 if share < 0.35 else (3 if lean > 0.3 else 4) + (share > 0.85)], 255)

    return Image.fromarray(pixels)


def creepers(image, places, top, seed):
    """Creepers that hang from the under side of a deck, (column, how long): a thin stem, a leaf now on its
    one side and now on its other, smaller toward the tip, those in the deck's own shade dark."""
    pixels, random = np.asarray(image).copy(), np.random.default_rng(seed)
    leaf = RAMPS['leaf']
    for column, long in places:
        x = float(column)
        for down in range(long):
            x += random.uniform(-0.3, 0.3)
            row, across = top + down, round(x)
            shade = 1 if down < 4 else 0
            pixels[row, across] = (*leaf[1], 255)
            if down % 3 == 1:
                side = -1 if down % 2 else 1
                wide = 2 if down < long * 0.7 else 1
                for step in range(1, wide + 1):
                    pixels[row, across + side * step] = (*leaf[4 - shade - (side > 0)], 255)

                pixels[row + 1, across + side] = (*leaf[2 - (side > 0)], 255)

    return Image.fromarray(pixels)
