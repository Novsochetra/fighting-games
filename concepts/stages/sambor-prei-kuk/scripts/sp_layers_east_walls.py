"""Walls for the scenery under the temple: brick, laterite, sandstone and earth laid by the course from
the paintings' own pixels, timber posts and beams, and lamplit side galleries that go back.
"""
from functools import lru_cache

import numpy as np
from PIL import Image

from sp_art import painting, snapped
from sp_layers_east import Strip, cut, flipped, numbers, picture


@lru_cache(maxsize=None)
def plain(name, box):
    # an opaque part of a painting at its own pixels, its box in raw pixels as everywhere
    values, columns, rows = snapped(f'sp-{name}')
    wide, high = painting(f'sp-{name}').size
    left, top, right, bottom = box
    height, width = values.shape[:2]
    part = values[round(top / high * height):round(bottom / high * height), round(left / wide * width):round(right / wide * width)]

    return Image.fromarray(part).convert('RGBA')


def umber(piece):
    # the painter's earth is plum: its red stays, its blue goes down under its green
    values = numbers(piece)
    values[..., 1] = values[..., 1] * 1.12 + 4
    values[..., 2] = np.minimum(values[..., 2], values[..., 1] * 0.86)

    return picture(values)


@lru_cache(maxsize=None)
def swatch(name, box, width, height):
    # the window of a wall whose sides meet best when it is laid again beside and under itself
    values = np.asarray(plain(name, box)).astype(float)[..., :3]
    best = min(
        (
            np.abs(values[y:y + height, x] - values[y:y + height, x + width]).mean()
            + np.abs(values[y, x:x + width] - values[y + height, x:x + width]).mean(),
            y, x,
        )
        for y in range(values.shape[0] - height)
        for x in range(values.shape[1] - width)
    )

    tile = plain(name, box).crop((best[2], best[1], best[2] + width, best[1] + height))

    return umber(tile) if name == 'tile-dig-blocks' else tile


WALLS = {
    'brick': ('tile-fig-blocks-b', (85, 75, 430, 435), 48, 37),
    'laterite': ('shaft-dig-r2b', (0, 660, 690, 975), 84, 37),
    'stone': ('shaft-dig-r2b', (0, 60, 690, 350), 86, 37),
    'earth': ('tile-dig-blocks', (60, 50, 420, 430), 48, 48),
}


def wall(kind, width, height, shift=0):
    tile = swatch(*WALLS[kind])
    out = Image.new('RGBA', (width, height))
    for row, y in enumerate(range(0, height, tile.height)):
        for x in range(-((shift + row * 23) % tile.width), width, tile.width):
            out.paste(tile, (x, y))

    return out


def shaded(piece, rows=5, side=4):
    # one block of it: lit along its top and left, in shade down its right and along its foot
    values = numbers(piece)
    height, width = values.shape[:2]
    values[:1, :, :3] *= 1.6
    values[1:2, :, :3] *= 1.25
    values[:, :1, :3] *= 1.35
    values[-rows:, :, :3] *= 0.62
    values[:, width - side:, :3] *= 0.6

    return picture(values)


def footing(width, height, kinds=('brick', 'laterite'), steps=3, rise=9, reach=5):
    # a pier the temple stands on: courses that step out toward its foot, each step a lit ledge
    out = Strip(width + 2 * steps * reach, height)
    for step in range(steps + 1):
        wide = width + 2 * step * reach
        top = 0 if step == 0 else height - (steps - step + 1) * rise
        kind = kinds[0] if step < 2 else kinds[1]
        out.hang(shaded(wall(kind, wide, height - top, step * 11)), (steps - step) * reach, top)

    return out.image


def ragged(piece, seed, deep=10, above=False):
    # a broken edge: the last rows (or the first) end at different places, brick by brick
    dice = np.random.default_rng(seed)
    values = np.asarray(piece).copy()
    height, width = values.shape[:2]
    for x in range(0, width, 8):
        lost = int(dice.integers(0, deep // 4 + 1)) * 4
        if lost:
            values[slice(0, lost) if above else slice(height - lost, height), x:x + 8] = 0

    return Image.fromarray(values, 'RGBA')


BEAM = ('dig-back', (560, 98, 1010, 142))


def post(height):
    timber = plain('dig-back', (0, 60, 92, 516))
    out = Image.new('RGBA', (timber.width, height))
    for y in range(0, height, timber.height):
        out.paste(timber if y // timber.height % 2 == 0 else timber.transpose(Image.Transpose.FLIP_TOP_BOTTOM), (0, y))

    return shaded(out, 1, 3)


def beam(width):
    timber = plain(*BEAM)
    out = Image.new('RGBA', (width, timber.height))
    for at, x in enumerate(range(0, width, timber.width)):
        out.paste(timber if at % 2 == 0 else flipped(timber), (x, 0))

    return shaded(out, 2, 1)


def brace(run, rise, colours, thick=5):
    # a slanted prop, stepped pixel by pixel, lit along its upper side
    dark, plain_tone, lit = colours
    out = np.zeros((rise + thick, run, 4), np.uint8)
    for x in range(run):
        top = round(rise * (1 - x / max(1, run - 1)))
        for i in range(thick):
            out[top + i, x] = (*(lit if i == 0 else dark if i >= thick - 1 else plain_tone), 255)

    return Image.fromarray(out, 'RGBA')


def bank(width, height, seed, kind='earth', humps=5):
    # a heap of spoil along a foot: low round humps in whole 2 px steps, its rim catching the light
    dice = np.random.default_rng(seed)
    x = np.arange(width)
    line = np.zeros(width)
    for _ in range(humps):
        at, reach, tall = dice.uniform(0, width), dice.uniform(30, 90), dice.uniform(0.35, 1) * height * 0.6
        line = np.maximum(line, tall * np.clip(1 - ((x - at) / reach) ** 2, 0, 1))

    tops = (height - np.round((line + height * 0.35) / 2) * 2).astype(int)
    values = np.asarray(wall(kind, width, height)).astype(float)
    y = np.arange(height)[:, None]
    values[y < tops[None]] = 0
    values[y == tops[None], :3] = values[y == tops[None], :3] * 1.2 + 34
    values[y == tops[None] + 1, :3] *= 1.3

    return picture(values)


@lru_cache(maxsize=None)
def strata(flip=False):
    # the hillside's own rock: courses of stone, two hollows and the roots that come down it
    rock = plain('ravine-back', (0, 40, 1568, 560))

    return flipped(rock) if flip else rock


def roof(width, height, seed, kind='earth'):
    # rock overhead whose underside is broken: lumps of unlike width, each with a chewed lower edge
    dice = np.random.default_rng(seed)
    line = np.zeros(width)
    x = 0
    while x < width:
        lump, deep = int(dice.integers(9, 34)), dice.uniform(0.45, 1)
        at = np.arange(lump)
        line[x:x + lump] = (deep - 0.12 * (np.abs(at / lump * 2 - 1) ** 3))[: width - x]
        x += lump

    ends = (np.round((line * height + dice.integers(-1, 2, width)) / 2) * 2).astype(int)
    values = np.asarray(wall(kind, width, height)).astype(float)
    y = np.arange(height)[:, None]
    values[y >= ends[None]] = 0
    values[(y >= ends[None] - 3) & (y < ends[None]), :3] *= 0.6

    return picture(values)


def seam(over, under, rows):
    # two lengths of bark, one over the other: the cut runs from side to side where they differ least
    first, last = rows
    cost = np.abs(over[first:last] - under[first:last]).sum(axis=2)
    for x in range(1, cost.shape[1]):
        before = np.pad(cost[:, x - 1], 1, constant_values=np.inf)
        cost[:, x] += np.min([before[i:i + len(cost)] for i in range(3)], axis=0)

    out, y = over.copy(), int(np.argmin(cost[:, -1]))
    for x in range(cost.shape[1] - 1, -1, -1):
        out[first + y:, x] = under[first + y:, x]
        low = max(0, y - 1)
        y = low + int(np.argmin(cost[low:y + 2, x - 1])) if x else y

    return out


def column(height):
    # one great root come down through the roof: its foot spread, its body laid on above it length by length,
    # each let into the next along a crack of the bark
    root = cut('dig-near-r2b', (1354, 138, 1530, 565))
    body = root.crop((6, 4, root.width - 6, 100))
    foot = root.crop((0, 4, root.width, root.height))
    laid = numbers(Strip(root.width, height).lay(foot, 0, height - 1).image)
    top, deep = height - foot.height, 27
    for up in range(height // 80 + 2):
        # the first lies further down over the foot than each does over the next
        at = top + deep - body.height - 80 * up
        piece = numbers(Strip(root.width, height).hang(body, 6, at).image)
        reach = (max(0, at + body.height - (deep if up == 0 else 16)), max(0, at + body.height))
        laid = seam(piece, laid, reach) if reach[1] > reach[0] else laid

    return picture(laid)
