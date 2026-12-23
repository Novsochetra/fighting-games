"""What never lies still on the moat, in frames: the sun's road twinkling, the temple's gold broken by
the ripples, a breath of wind. A layer plays its frames side by side (`beside`)."""
import numpy as np
from PIL import Image

from bm_scene_crossing_parts import SHORE, WATERS, picture

# the sun's own road over the water: its middle, and how wide it lies far off and close by
GLITTER = (92, 14, 62)
# and what the great tower throws down on it: its middle, how wide, how many rows, how far apart its strokes
TOWER = (270, 15, 34, 2)
# the strip they both lie on
ACROSS = 304


def drawn(size, marks):
    """Level strokes, (row, from, to, colour), on a clear picture."""
    width, height = size
    rgb, solid = np.zeros((height, width, 3)), np.zeros((height, width), bool)
    for row, start, end, colour in marks:
        if 0 <= row < height:
            rgb[row, max(0, start):max(0, end)] = colour
            solid[row, max(0, start):max(0, end)] = True

    return picture(rgb, solid)


def beside(pictures):
    out = Image.new('RGBA', (sum(each.width for each in pictures), pictures[0].height))
    x = 0
    for each in pictures:
        out.paste(each, (x, 0))
        x += each.width

    return out


def glitter(frames=4, seed=61):
    """The sun's road: every row of it keeps its strokes, and on each frame another third of them is out,
    a neighbour lit in their place, so it twinkles row by row and never slides."""
    middle, narrow, wide = GLITTER
    random = np.random.default_rng(seed)
    height = 216 - SHORE
    spots = []
    for row in range(1, height):
        near = row / height
        half = narrow + (wide - narrow) * near
        for _ in range(int(15 - 10 * near)):
            x = middle + random.normal(0, 0.5) * half
            long = random.uniform(3, 7) + 11 * near * random.uniform(0.3, 1)
            spots.append((row, x - long / 2, long, near, random.integers(0, frames), random.uniform()))

    pictures = []
    for frame in range(frames):
        marks = []
        for row, x, long, near, beat, bright in spots:
            age = (frame + beat) % frames
            if age == 0:
                continue

            shown = max(1, long * (1, 0.55, 1, 0.8)[age])
            tone = 7 if bright > 0.2 + 0.3 * near and age != 1 else 6
            marks.append((row, round(x + age % 2), round(x + age % 2 + shown), WATERS[tone]))

        pictures.append(drawn((ACROSS, height), marks + towers_gold(frame, frames)))

    return pictures


def towers_gold(frame, frames, seed=23):
    """The temple's light side on the water under it: whole strokes close to the bank, fewer and shorter as
    they come nearer, every third row of them out on each frame."""
    middle, half, deep, apart = TOWER
    random = np.random.default_rng(seed)
    marks = []
    for row in range(2, deep, apart):
        near = row / deep
        for _ in range(3 if near < 0.4 else 2):
            x, long = middle + random.normal(0, 0.42) * half, random.uniform(4, 13) * (1.1 - near * 0.7)
            sway = round(1.3 * np.sin(row * 0.9 + frame * 2 * np.pi / frames))
            if (row // apart + frame) % 3 or near < 0.2:
                marks.append((row, round(x - long / 2) + sway, round(x + long / 2) + sway, WATERS[6 if near < 0.45 else 5]))

    return marks


def still_glitter(seed=88):
    """What of the sun's road never goes out: a thin dim scatter under the frames."""
    middle, narrow, wide = GLITTER
    random = np.random.default_rng(seed)
    height, marks = 216 - SHORE, []
    for row in range(1, height, 2):
        near = row / height
        x = middle + random.normal(0, 0.55) * (narrow + (wide - narrow) * near)
        marks.append((row, int(x), int(x + 3 + 8 * near), WATERS[5]))

    return drawn((ACROSS, height), marks)


def gust(seed=33):
    """A cat's-paw: the wind's own patch of small bright and dark ripples, thinning to both its ends."""
    random = np.random.default_rng(seed)
    wide, tall = 168, 13
    marks = []
    for row in range(tall):
        for _ in range(9):
            x = wide / 2 + random.normal(0, 0.2) * wide * (1 - abs(row - tall / 2) / tall * 0.8)
            long = int(random.integers(3, 12))
            marks.append((row, int(x), int(x) + long, WATERS[(1, 4, 4, 5)[int(random.integers(0, 4))]]))

    return drawn((wide, tall), marks)
