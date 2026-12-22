"""What breaks the fall's water on its way down the shaft: the stones that jut from its wall, the last brink over the cave's
mouth that hides where it goes in; and the hall beyond the fallen place, of the Cave's own far pictures."""
import numpy as np
from PIL import Image

from pd_art import BACKDROPS
from pd_kit_cave import CREAM, ROCK
from pd_kit_matter import noise
from pd_rides_lip import ledge
from pd_rides_shaft import LATERITE
from pd_zone_cave_roof import duskily

# of the Cave's gallery: its first column and width here, and where its live part lies on it
HALL, HALL_WIDE = 180, 300
LIVE = (274, 40)
# where the cave's own curtain of flowstone hangs, in the world's columns
CURTAIN = (6203, 6245)


def lay_jut(picture, middle, top, owner, wide=32, tall=12):
    """A stone standing out of the wall: its wet top bright, its face lit from the upper left, its shade under it."""
    colours = LATERITE if owner[top + 4, middle] == 'lining' else ROCK
    rough = noise((64, 32), (6, 4), middle + top)
    half = wide / 2
    for row in range(tall + 4):
        for x in range(-int(half) - 2, int(half) + 3):
            edge = half - max(0, row - 2) * 0.9 + rough[row, x % 64] * 1.6
            spot = picture[top + row, middle + x]
            if row < tall and abs(x) < edge:
                tone = 4.4 - row * 0.34 - x / half * 0.9 + rough[row + 12, x % 64] * 0.8
                tone = 6 if row == 0 else 0 if row == tall - 1 or x > edge - 1.4 else tone
                spot[:3] = colours[int(np.clip(round(tone), 0, 6))]
            elif row > 1 and abs(x - 2) < half + 2 - max(0, row - 7) * 1.8 + rough[row, x % 64] * 2:
                spot[:3] = (spot[:3] * 0.55).astype(np.uint8)


def brink(rock, world):
    """The shaft's last stones once more, before the water: it goes in behind them where the cave's roof begins, as dark
    at their foot as the roof is there."""
    height, width = rock.shape[:2]
    rows, columns = np.mgrid[0:height, 0:width]
    up = height - rows
    own = (rock[..., :3].astype(float) * 1.16 + 5) * duskily(up, columns, world, 34, 1)
    out = ledge(np.dstack([own, np.full((height, width), 255.0)]), up, columns, world, 20, 331)

    return flowstone(np.clip(out, 0, 255).astype(np.uint8), world)


def flowstone(pixels, world):
    """The head of the cream curtain that hangs in the cave's roof from the screen's first row down: its folds run together
    out of cracks in the stone, each from a height of its own."""
    left, right = (column - world for column in CURTAIN)
    rng = np.random.default_rng(337)
    folds = [(left + 2, 5, 5), (left + 9, 6, 9), (left + 17, 7, 13), (left + 26, 6, 10), (left + 33, 6, 7), (left + 39, 4, 4)]
    grain = noise((64, 32), (2.2, 9), 339)
    for middle, half, tall in sorted(folds, key=lambda fold: -fold[2]):
        for up in range(tall):
            wide = half * min(1, (0.25 + (tall - up) / tall) ** 0.7)
            for x in range(int(middle - wide), int(middle + wide) + 1):
                across = (x - middle) / wide
                tone = 3.2 - across * 1.5 - (across > 0.7) + grain[up, x % 64] * 0.8 + (up == tall - 1) + rng.normal(0, 0.12)
                if left <= x < right:
                    shade = 0.6 + 0.14 * min(up / 12, 1)
                    pixels[-1 - up, x] = (*(np.array(CREAM[int(np.clip(round(tone), 0, 5))]) * shade).astype(int), 255)

    return pixels


def layer(name):
    return Image.open(BACKDROPS / f'{name}.png').convert('RGBA')


def far_hall(frame):
    """The flooded hall the Cave has behind its window, its fall and the raiders' lamp alive, every other frame of them."""
    out = layer('cave-gallery')
    out.alpha_composite(layer('cave-gallery-lake'))
    live = layer('cave-gallery-live')
    wide = live.width // 8
    out.alpha_composite(live.crop((wide * frame * 2, 0, wide * (frame * 2 + 1), live.height)), LIVE)

    return np.asarray(out.crop((HALL, 0, HALL + HALL_WIDE, out.height)))
