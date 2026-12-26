"""Painted water put onto the game's pixels, for every splash, wave and fall of the lake: the painter's
own few inks, nothing half clear, no rim of the magenta it was painted on.

    from np_spray import cells, rows, strip, water
    column = water(REWORK / 'w-column.png', width=256)
    frames = cells(column, rows([0, 256, 512], 256, (0, 420), (460, 906)), of=1536)

The painter's anti-aliased edges are a mix of an ink and the magenta behind it. Each such pixel is taken
apart again into the ink and how much of it there was: more than half of it stays, whole; the rest is clear.
"""
import hashlib

import numpy as np
from PIL import Image

from np_art import CACHE, MISSION, painting

REWORK = MISSION / 'chatgpt/rework'
MAGENTA = np.array([255, 0, 255.])
BLACK = np.zeros(3)


def key_of(rgb):
    border = np.concatenate([rgb[:4].reshape(-1, 3), rgb[-4:].reshape(-1, 3), rgb[:, :4].reshape(-1, 3)])

    return MAGENTA if np.median(border[:, 0]) > 128 else BLACK


def inks_of(rgb, key, count, seed=3):
    """The painter's main colours: what lies clear of the backdrop's hue, drawn together to `count`."""
    flat = rgb.reshape(-1, 3)
    red, green, blue = flat.T
    pure = np.abs(flat - key).sum(-1) > 150
    pure &= ~((red > green + 6) & (blue > green + 6)) if key[0] else True
    pure &= ~(blue > green + 34)
    seen = flat[pure][:: max(1, pure.sum() // 60000)]
    chance = np.random.default_rng(seed)
    middles = seen[chance.integers(0, len(seen), 1)]
    while len(middles) < count:
        away = np.min(((seen[:, None] - middles[None]) ** 2).sum(-1), 1)
        middles = np.vstack([middles, seen[np.argmax(away * (0.5 + 0.5 * chance.random(len(seen))))]])

    for _ in range(14):
        near = np.argmin(((seen[:, None] - middles[None]) ** 2).sum(-1), 1)
        middles = np.array([np.median(seen[near == i], 0) if (near == i).any() else middles[i]
                            for i in range(len(middles))])

    return middles


def unmixed(rgb, inks, key, least=0.5):
    """Each pixel's ink, and whether there was enough of it: pixel = share * ink + (1 - share) * key."""
    flat = rgb.reshape(-1, 3)
    best, ink_of, share_of = np.full(len(flat), np.inf), np.zeros(len(flat), int), np.zeros(len(flat))
    for i, ink in enumerate(inks):
        way = ink - key
        share = np.clip(((flat - key) @ way) / (way @ way), 0, 1)
        off = ((flat - key - share[:, None] * way) ** 2).sum(-1) + 900 * (1 - share) * (share > 0.1)
        better = off < best
        best[better], ink_of[better], share_of[better] = off[better], i, share[better]

    solid = share_of >= least

    return ink_of.reshape(rgb.shape[:2]), solid.reshape(rgb.shape[:2])


def lone_out(pixels, bright=200):
    """Single dark specks go; a single light one is a drop."""
    solid = pixels[..., 3] > 0
    near = np.zeros(solid.shape, int)
    padded = np.pad(solid, 1)
    for down in (0, 1, 2):
        for along in (0, 1, 2):
            if (down, along) != (1, 1):
                near += padded[down:down + solid.shape[0], along:along + solid.shape[1]]

    pixels[solid & (near == 0) & (pixels[..., 1] < bright)] = 0

    return pixels


def water(path, width=None, count=11, least=0.5, on_stone=True):
    """The painting in the painter's `count` inks, `width` pixels across, clear between. What it was
    painted standing on (`on_stone`), brown stone, goes with the backdrop."""
    rgb = np.asarray(Image.open(path).convert('RGB')).astype(float)
    key = key_of(rgb)
    inks = inks_of(rgb, key, count)
    which, solid = unmixed(rgb, inks, key, least)
    flat = np.where(solid[..., None], inks[which], MAGENTA).round().astype(np.uint8)

    # its own name for each state of the painting, as the cache goes by names
    mark = hashlib.sha1(flat.tobytes()).hexdigest()[:8]
    CACHE.mkdir(parents=True, exist_ok=True)
    ready = CACHE / f'water-{path.stem}-{mark}.png'
    if not ready.exists():
        Image.fromarray(flat).save(ready)

    pixels = np.asarray(painting(ready, width=width, colours=count + 6)).copy()
    solid = pixels[..., 3] > 0
    away = ((pixels[..., None, :3].astype(float) - inks[None, None]) ** 2).sum(-1)
    pixels[solid, :3] = inks[np.argmin(away, -1)][solid].round()
    pixels[solid, 3] = 255
    if on_stone:
        red, green, blue = np.moveaxis(pixels[..., :3].astype(int), -1, 0)
        pixels[(red > green + 12) | ((green < 190) & (red + 20 > blue))] = 0

    return Image.fromarray(lone_out(pixels))


def cells(picture, boxes, of):
    """The frames, by their boxes in the painting's own pixels, `of` of which lie across it."""
    grain = picture.width / of

    return [picture.crop(tuple(round(edge * grain) for edge in box)) for box in boxes]


def rows(lefts, wide, *spans):
    """Boxes `wide` across at each of `lefts`, one row of them to each (top, foot) of `spans`."""
    return [(left, top, left + wide, foot) for top, foot in spans for left in lefts]


def strip(frames, size, anchor, spots, grown=1):
    """The frames side by side in cells of `size`, the spot of each that has to lie on `anchor`."""
    wide, tall = size
    out = Image.new('RGBA', (wide * len(frames), tall))
    for i, (frame, spot) in enumerate(zip(frames, spots)):
        cell = Image.new('RGBA', size)
        cell.alpha_composite(frame, (max(0, anchor[0] - spot[0]), max(0, anchor[1] - spot[1])),
                             (max(0, spot[0] - anchor[0]), max(0, spot[1] - anchor[1])))
        out.paste(cell, (i * wide, 0))

    return out.resize((out.width * grown, out.height * grown), Image.NEAREST)


def tinted(picture, multiply=(1, 1, 1), alpha=1.0, quiet=0.0):
    """One gentle multiply and a little less colour, so that the painted water sits in its zone's light."""
    pixels = np.asarray(picture).astype(float).copy()
    pixels[..., :3] += quiet * (pixels[..., :3].mean(-1, keepdims=True) - pixels[..., :3])
    pixels[..., :3] = np.clip(pixels[..., :3] * np.array(multiply), 0, 255)
    pixels[..., 3] = pixels[..., 3] * alpha

    return Image.fromarray(pixels.round().astype(np.uint8))
