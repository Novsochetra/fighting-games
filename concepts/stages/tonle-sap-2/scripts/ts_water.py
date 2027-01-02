"""Near water for any zone: what stands in it is seen in it upside down, dark and pressed flat, under the painted light strips.

    from ts_water import Water, water
    water(Water('village/far-a', {'water-back': Strip((640, 930), 183, 216, (0.7, 0.83, 0.8))}, deep=(48, 80, 74)), paths)
"""
from dataclasses import dataclass
from typing import NamedTuple

import numpy as np
from PIL import Image

from ts_art import graded, raw_path
from ts_one_sheet import SPOTS, pixelized


class Strip(NamedTuple):
    # painted rows, then the rows of the screen it fills, then its light
    band: tuple
    line: int
    foot: int
    multiply: tuple
    # rows at its upper edge that thin out
    edge: int = 7


@dataclass(frozen=True)
class Water:
    painting: str
    strips: dict
    deep: tuple
    # how far up the mirror sees, and how much of the water's own colour lies over what it shows
    seen: float = 2.5
    sunk: float = 0.62
    # a painted pixel this much redder than green is a glint, and lies over the mirror
    glint: int = 8
    colours: int = 18


def mirrored(things, strip, seen):
    """each row a little to one side, as still water does"""
    line, tall = strip.line, strip.foot - strip.line
    above = things.crop((0, round(line + 3 - tall * seen), things.width, line + 3))
    flat = above.transpose(Image.Transpose.FLIP_TOP_BOTTOM).resize((things.width * SPOTS, tall * SPOTS), Image.NEAREST)
    small = np.asarray(flat).astype(float)
    for row in range(len(small)):
        small[row] = np.roll(small[row], round(np.sin(row // SPOTS * 1.7) * 1.4) * SPOTS, 0)

    return small


def painted_row(kind, strip, width):
    """turned every other time, so its light does not come again in step"""
    size = 384 * SPOTS, (strip.foot - strip.line) * SPOTS
    painted = Image.open(raw_path(kind.painting)).crop((0, strip.band[0], 1536, strip.band[1]))
    tile = graded(painted, multiply=strip.multiply, saturation=0.95).resize(size, Image.BOX)
    out = Image.new('RGBA', (width * SPOTS, size[1]))
    for i in range(width // 384 + 1):
        out.paste(tile.transpose(Image.Transpose.FLIP_LEFT_RIGHT) if i % 2 else tile, (i * size[0], 0))

    return np.asarray(out).astype(float)


def made(kind, strip, things):
    pixels, mirror = painted_row(kind, strip, things.width), mirrored(things, strip, kind.seen)
    glint = pixels[..., 0] > pixels[..., 1] + kind.glint
    seen = (mirror[..., 3] > 0) & ~glint
    pixels[seen, :3] = mirror[seen, :3] * (1 - kind.sunk) * 0.8 + np.array(kind.deep) * kind.sunk

    return Image.fromarray(pixels.round().clip(0, 255).astype(np.uint8)), (things.width, strip.foot - strip.line)


def thinned(picture, edge):
    """the edge of the water is no ruled line: its first rows stay only in long runs, more of them further down"""
    pixels = np.asarray(picture).copy()
    across = np.arange(pixels.shape[1])
    for row in range(edge):
        wave = np.sin(across / 23 + row * 1.9) + np.sin(across / 9.5 + row * 0.7) * 0.6
        pixels[row, wave > (row + 1) / edge * 2.2 - 1.1] = 0

    return Image.fromarray(pixels)


def water(kind, paths):
    parts = [made(kind, strip, Image.open(path).convert('RGBA')) for path, strip in zip(paths, kind.strips.values())]
    name = kind.painting.replace('/', '-') + '-water'

    made_strips = pixelized(name, parts, kind.colours)

    return {row: thinned(picture, kind.strips[row].edge) for row, picture in zip(kind.strips, made_strips)}
