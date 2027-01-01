"""The Moat's near water, as wide as the zone: what stands in it hangs in it upside down, dark and pressed flat, under the painted water's
own light strips. `moat-water-back.png` lies behind the pieces, `moat-water-front.png` over their feet.

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python moat_mirror.py <the zone's near things on one clear picture> <folder>
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image

from sd_art import MISSION, graded
from sd_one_sheet import SPOTS, pixelized

ZONE = 1452
COLOURS = 20
# painted rows of the water, for the part behind the way and the part before it, and how many game rows each has
BACK, BACK_ROWS = (150, 342), 48
FRONT, FRONT_ROWS = (420, 516), 24
CALM = {'multiply': (1.2, 1.18, 1.12), 'saturation': 0.72}
DEEP = (62, 92, 84)
# the light on the water is dull sand, and only its middle rows stay, or it lies there like paper
SAND = (196, 184, 146)
WET = (44, 58, 50)
LINE = 200
# game rows of the things that are seen in the front water, and how much of the water's own colour lies over them
SEEN, SUNK = 60, 0.5
# rows at the water's edge that thin out
EDGE = 5
LIGHT = 480


def strip(rows, height):
    painted = Image.open(MISSION / 'chatgpt/moat/water.png').convert('RGBA')
    band = graded(painted.crop((0, rows[0], painted.width, rows[1])), **CALM)
    tile = band.resize((384 * SPOTS, height * SPOTS), Image.BOX)
    out = Image.new('RGBA', (ZONE * SPOTS, height * SPOTS))
    for i in range(ZONE // 384 + 1):
        # turned every other time, so its strips do not come again in step
        out.paste(tile.transpose(Image.Transpose.FLIP_LEFT_RIGHT) if i % 2 else tile, (i * 384 * SPOTS, 0))

    return glinting(np.asarray(out).astype(float))


def glinting(water):
    """a wide strip of light becomes thin broken ones"""
    light = water[..., :3].sum(-1) > LIGHT
    rows, across = np.arange(len(water))[:, None], np.arange(water.shape[1])[None, :]
    broken = np.sin(across / 11 + rows // SPOTS * 2.3) + np.sin(across / 27 + rows // SPOTS * 1.1) > 0.2
    keep = light & (rows // SPOTS % 3 == 0) & broken
    calm = np.median(water[~light], 0)
    water[light, :3] = calm[:3]
    water[keep, :3] = SAND

    return water


def mirrored(things):
    """each row a little to one side, as still water does"""
    above = things.crop((0, LINE - SEEN, ZONE, LINE)).transpose(Image.Transpose.FLIP_TOP_BOTTOM)
    small = np.asarray(above.resize((ZONE * SPOTS, FRONT_ROWS * SPOTS), Image.NEAREST)).astype(float)
    for row in range(len(small)):
        small[row] = np.roll(small[row], round(np.sin(row / SPOTS * 1.7) * 1.4) * SPOTS, 0)

    return small


def uneven(across):
    """game rows the water stands lower than its highest line, from place to place"""
    step = across // SPOTS

    return np.floor(1.5 + np.sin(step / 7.3) * 0.9 + np.sin(step / 3.1) * 0.7).clip(0, 3)


def front(things):
    water, mirror = strip(FRONT, FRONT_ROWS), mirrored(things)
    light = (water[..., :3] == SAND).all(-1)
    seen = (mirror[..., 3] > 0) & ~light
    water[seen, :3] = mirror[seen, :3] * (1 - SUNK) * 0.8 + np.array(DEEP) * SUNK
    standing = np.asarray(things)[LINE - 2 : LINE, :, 3].any(0).repeat(SPOTS)
    foot = uneven(np.arange(water.shape[1]))
    for row in range(5 * SPOTS):
        water[row, (row < foot * SPOTS) & ~standing] = 0
        water[row, (row >= foot * SPOTS) & (row < (foot + 1.5) * SPOTS) & standing] = (*WET, 255)
        water[row, (row < foot * SPOTS) & standing] = 0

    return Image.fromarray(water.round().clip(0, 255).astype(np.uint8))


def thinned(picture):
    """the edge of the water is no ruled line: its first rows stay only in long runs, more of them further down"""
    pixels = np.asarray(picture).copy()
    across = np.arange(pixels.shape[1])
    for row in range(EDGE):
        wave = np.sin(across / 23 + row * 1.9) + np.sin(across / 9.5 + row * 0.7) * 0.6
        pixels[row, wave > (row + 1) / EDGE * 2.2 - 1.1] = 0

    return Image.fromarray(pixels)


if __name__ == '__main__':
    things, out = Image.open(sys.argv[1]).convert('RGBA'), Path(sys.argv[2])
    back = Image.fromarray(strip(BACK, BACK_ROWS).round().clip(0, 255).astype(np.uint8))
    made = pixelized('moat-water', [(back, (ZONE, BACK_ROWS)), (front(things), (ZONE, FRONT_ROWS))], COLOURS)
    thinned(made[0]).save(out / 'moat-water-back.png', optimize=True)
    made[1].save(out / 'moat-water-front.png', optimize=True)
    print([picture.size for picture in made])
