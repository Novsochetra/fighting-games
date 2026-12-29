"""What the Naga Stair's own art is drawn with: ordered pictures on their own pixels, stone ramps,
moss and broken edges. What is made here is listed in phnom-banan-dress-stair-scene.js."""
from functools import lru_cache

import numpy as np
from PIL import Image

from pb_art import BACKDROPS, MISSION, labelled, painting
from pb_fit import onto, palette_of

LIGHT = np.array([0.3, 0.59, 0.11])
# the ordered pictures all have pixels this wide
PITCH = 4.02

# sandstone in gold light: teal in the shade, cream where the sun lies on it
SAND = ((18, 32, 38), (34, 52, 54), (58, 74, 70), (92, 100, 86), (134, 130, 102), (178, 164, 122), (216, 198, 148), (246, 230, 186))
LATERITE = ((34, 24, 26), (62, 34, 30), (96, 46, 32), (134, 62, 36), (170, 84, 44), (202, 112, 60), (228, 148, 88))
FUR = ((44, 28, 22), (82, 52, 34), (122, 80, 48), (160, 112, 68), (196, 148, 96), (228, 188, 136))


@lru_cache(maxsize=None)
def ordered(name):
    """A picture of `chatgpt/` on its own pixels."""
    path = MISSION / 'chatgpt' / f'{name}.png'
    width = round(Image.open(path).width / PITCH)

    return painting(str(path), width=width)


def trim(picture):
    found = picture.getchannel('A').getbbox()

    return picture.crop(found) if found else picture


def pixels_of(picture):
    return np.asarray(picture.convert('RGBA')).copy()


def picture_of(pixels):
    return Image.fromarray(np.clip(pixels, 0, 255).astype(np.uint8), 'RGBA')


def blank(width, height):
    return Image.new('RGBA', (width, height))


def lay(canvas, piece, x, y):
    canvas.alpha_composite(piece, (max(x, 0), max(y, 0)), (max(-x, 0), max(-y, 0)))

    return canvas


def cells(shape, size, seed):
    """Smooth noise between 0 and 1, its swells `size` pixels wide."""
    height, width = shape
    chance = np.random.default_rng(seed)
    grid = chance.random((height // size + 3, width // size + 3))
    ys, xs = np.arange(height) / size, np.arange(width) / size
    top, left = ys.astype(int), xs.astype(int)
    down, across = (ys - top)[:, None], (xs - left)[None]
    down, across = down * down * (3 - 2 * down), across * across * (3 - 2 * across)
    first = grid[top][:, left] * (1 - across) + grid[top][:, left + 1] * across
    second = grid[top + 1][:, left] * (1 - across) + grid[top + 1][:, left + 1] * across

    return first * (1 - down) + second * down


def ramped(picture, ramp, low=2, high=98, gamma=1.0):
    """Repainted along `ramp`, dark to light as its own brightness runs."""
    pixels = pixels_of(picture).astype(float)
    solid = pixels[..., 3] > 0
    light = pixels[..., :3] @ LIGHT
    least, most = np.percentile(light[solid], [low, high])
    share = np.clip((light - least) / max(most - least, 1), 0, 1) ** gamma
    steps = np.array(ramp, float)[(share * (len(ramp) - 1)).round().astype(int)]
    pixels[solid, :3] = steps[solid]

    return picture_of(pixels)


def mixed(first, second, share):
    """The second picture's colours laid `share` over the first's."""
    one, two = pixels_of(first).astype(float), pixels_of(second).astype(float)
    one[..., :3] += (two[..., :3] - one[..., :3]) * share

    return picture_of(one.round())


MOSS = np.array(((58, 66, 38), (92, 98, 48), (132, 132, 66), (172, 164, 88)), float)


def mossed(picture, seed, share=0.4, deep=4):
    """Moss on whatever lies open to the sky, in patches, hanging down a few pixels here and there."""
    pixels = pixels_of(picture)
    height, width = pixels.shape[:2]
    solid = pixels[..., 3] > 0
    swell, fine = cells((height, width), 9, seed), cells((height, width), 2, seed + 1)
    for x in range(width):
        tops = [y for y in range(height) if solid[y, x] and (y == 0 or not solid[y - 1, x])]
        for top in tops:
            reach = int((swell[top, x] - 1 + share) * deep * 2.4 + fine[top, x] * 2.6)
            for y in range(top, min(top + max(reach, 0), height)):
                if solid[y, x]:
                    tone = 3 - min(3, (y - top) + (fine[y, x] > 0.55))
                    pixels[y, x, :3] = MOSS[tone]

    return picture_of(pixels)


LEAF = ((38, 48, 34), (62, 72, 40), (94, 100, 48), (134, 134, 62), (176, 168, 86), (214, 202, 124))


def olive(picture):
    """The picture's leaves turned to the mission's olive and straw, whatever else it holds left as it is."""
    pixels = pixels_of(picture)
    red, green, blue = (pixels[..., i].astype(int) for i in range(3))
    leaf = (pixels[..., 3] > 0) & (green * 10 > red * 9) & (green > blue + 14) & (green * 2 > red + blue + 12)
    leaf &= (red < 216) | (blue < 110)
    light = pixels[..., :3] @ LIGHT
    tones = np.digitize(light, (46, 74, 108, 146, 184))
    pixels[leaf, :3] = np.array(LEAF, np.uint8)[tones[leaf]]

    return picture_of(pixels)


def cleared(picture, *boxes):
    """The picture without what lies in the boxes (left, top, right, bottom)."""
    pixels = pixels_of(picture)
    for left, top, right, bottom in boxes:
        pixels[top:bottom, left:right] = 0

    return picture_of(pixels)


def snapped(picture, side, seed, rows=None):
    """The end of a stone broken off: a stepped edge with its fresh face lit."""
    pixels = pixels_of(picture)
    height, width = pixels.shape[:2]
    first, last = rows or (0, height)
    chance = np.random.default_rng(seed)
    reach = 4
    for y in range(first, last):
        if (y - first) % 3 == 0:
            reach = int(np.clip(reach + chance.integers(-3, 4), 0, 9))

        line = pixels[y] if side < 0 else pixels[y, ::-1]
        line[:reach, 3] = 0
        lit = line[reach:reach + 2]
        lit[..., :3] = np.where(lit[..., 3:] > 0, np.clip(lit[..., :3] * 0.55 + np.array([112, 92, 58]), 0, 255), lit[..., :3])

    return picture_of(pixels)


def cut(name, box):
    """One thing out of an ordered picture, cut to its own edges."""
    return trim(ordered(name).crop(box))


def warmed(picture):
    """The plums a shade can fall into turned to umber, or to slate where they are more blue than red."""
    pixels = pixels_of(picture)
    red, green, blue = (pixels[..., i].astype(int) for i in range(3))
    plum = (blue > green) & (red > green) & (red * 10 > blue * 8)
    pixels[..., 2] = np.where(plum, np.minimum(green, blue), blue)
    violet = (red > green) & (blue > red) & ~plum
    pixels[..., 1] = np.where(violet, red + 4, green)

    return picture_of(pixels)


def keep(name, picture=None, colours=16, frames=None, folder='dress'):
    """Saves a piece, or its frames on one palette, into `dress/` or `decks/`."""
    shots = frames or [picture]
    palette = palette_of(shots, colours)
    for i, shot in enumerate(shots):
        path = BACKDROPS / folder / (f'{name}-{i}.png' if frames else f'{name}.png')
        warmed(onto(shot, palette)).save(path, optimize=True)

    print(f'{folder}/{name}', shots[0].size, f'{len(shots)} frames' if frames else '')


ROOT = ((34, 28, 32), (62, 46, 42), (100, 74, 58), (142, 106, 78), (186, 146, 104), (226, 192, 142), (250, 228, 178))
