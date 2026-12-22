"""The hole he fell by, seen from the landing under it: the shaft's mouth in the Cave's roof with a ragged
opening on the screen's first rows, a rim of the Cut's wet red stone round it, what is left of the yard's
plank cover and a rope's end let down into it, and the day standing pale in the shaft over it."""
import numpy as np

from pd_kit_matter import cells, noise, paint, ramp, shaded
from pd_zone_cave_heap import LATERITE, plank
from pd_zone_cave_rock import STONES

# the opening's two edges by the picture's rows, and how much of the red rim is seen on either side
EDGES = [(0, 84, 117), (5, 82, 119), (10, 79, 122), (16, 77, 125), (24, 75, 128)]
RIM = [(0, 7, 6), (6, 9, 8), (12, 8, 9), (18, 5, 7), (23, 2, 3)]
DAY = ramp('#56687a', '#728694', '#93a6ae', '#b4c3c6', '#d2dcda', '#e6ece6')
SHAFT = ramp('#33201f', '#4a2a26', '#6b3a2f', '#8a5342', '#a87663')
HEMP = ramp('#3d2f22', '#7d6343', '#b8976a')
FADE = (11, 27)
# the snapped boards: (middle, lean, long, thick), in the picture's columns and rows
BOARDS = [((87, 11), 66, 27, 4), ((93, 3), 14, 21, 3), ((114, 13), -58, 24, 4), ((117, 4), -8, 15, 3)]
ROPE = (106, 30)


def between(rows, table, column):
    ups, *sides = zip(*table)

    return np.interp(rows, ups, sides[column])


def opening(shape):
    """Where the roof is open, and how far each pixel is outside it on its own side."""
    rows, x = np.arange(shape[0]), np.arange(shape[1])[None]
    broken = [noise((96, 8), (5, 8), seed)[0][: shape[0]] * 2.2 + noise((96, 8), (2.4, 8), seed + 1)[0][: shape[0]] for seed in (611, 613)]
    left = between(rows, EDGES, 0) + broken[0]
    right = between(rows, EDGES, 1) + broken[1]

    return left[:, None] - x, x - right[:, None]


def day(size, left, right):
    """The shaft's far wall, wet and red at its sides, and the day down its middle, gone in the air under it."""
    y, x = np.mgrid[0:size[1], 0:size[0]]
    middle = (EDGES[0][1] + EDGES[0][2]) / 2 + 1
    away = np.abs(x - middle + y * 0.1) + noise(size, (6, 9), 615) * 3
    wall = paint(np.clip(shaded(cells(size, (9, 6), 616, sizes=0.5, warp=1.6), STONES) * 0.7 + 1.3 - y * 0.03, 0, 4), SHAFT)
    core = paint(np.clip(5.4 - away * 0.46 - y * 0.05, 0, 5), DAY)
    last = FADE[1] + noise(size, (7, 200), 617) * 5
    out = np.where((away < 12)[..., None], core, wall).astype(float)
    out[..., 3] = np.where((left < 0) & (right < 0), 255 * np.clip((last - y) / (last - FADE[0]), 0, 1), 0)

    return out


def rim(pixels, left, right):
    """Blocks of the Cut's stone the roof ends in, each lit on the side the day falls past."""
    height, width = left.shape
    rows = np.arange(height)
    tones = shaded(cells((width, height), (8, 6), 618, sizes=0.5, warp=1.2), STONES)
    for away, side in ((left, 1), (right, 2)):
        wide = between(rows, RIM, side - 1)[:, None] + noise((96, 8), (4, 8), 619 + side)[0][:height, None] * 2
        there = (away >= 0) & (away < wide) & (rows[:, None] < RIM[-1][0] + noise((width, 8), (5, 8), 623)[0][None] * 3)
        lit = tones * 0.8 - 0.5 + np.clip(1 - away / 5, 0, 1) * (3.0 if side == 2 else 2.4) - (rows[:, None] > 17) * 0.8
        red = paint(np.where(there, np.clip(lit, 0, 5), np.nan), LATERITE)
        pixels[there] = red[there]
        wet = there & (away < 1) & (noise((96, 8), (3, 8), 625 + side)[0][:height, None] > 0)
        pixels[wet, :3] = DAY[3]

    return pixels


def boards(pixels):
    """On a canvas of the heap's own size, laid over the opening."""
    layer = np.zeros((40, 112, 4))
    first = 60
    for i, ((x, y), *look) in enumerate(BOARDS):
        layer = plank(layer, ((x - first, y + 4), *look), 631 + i)
    seen = layer[4:, :, 3] > 0
    window = pixels[: seen.shape[0], first:first + 112]
    window[seen] = layer[4:][seen]

    return pixels


def rope(pixels):
    """Two strands turned round each other, the end undone."""
    column, long = ROPE
    for row in range(long):
        x = column + round(1.2 * np.sin(row / 9))
        for step in range(2):
            pixels[row, x + step] = (*HEMP[2 if (row + step * 2) % 4 < 2 else 1], 255)
        pixels[row, x + 2] = (*HEMP[0], 255)
    for x, more in ((-2, 3), (0, 5), (2, 4)):
        for down in range(more):
            pixels[long + down, column + round(1.2 * np.sin(long / 9)) + 1 + round(x * down / more)] = (*HEMP[1 + (down < 2)], 255)

    return pixels


def landing_mouth(closed):
    """The roof over the landing as the shaft's rock ends there (`pd_rides_ends.mouth`), with the hole in it."""
    pixels = np.asarray(closed).astype(float).copy()
    left, right = opening(pixels.shape)
    gone = (left < 0) & (right < 0)
    pixels[gone] = 0
    light = day(pixels.shape[1::-1], left, right)
    pixels[gone] = light[gone]

    return rope(boards(rim(pixels, left, right))).round().astype(np.uint8)


# the shaft's last stones over the screen (`ride/fall-brink`): how the way into the hole narrows, by rows over
# the screen's first one, in that picture's columns
FUNNEL = [(0, 68, 101), (8, 65, 105), (18, 58, 110), (60, 50, 116)]


def brink_opened(brink):
    """The brink with the hole's own columns open, red stone down both sides, the day coming up out of it."""
    pixels = np.asarray(brink).astype(float).copy()
    height, width = pixels.shape[:2]
    up, x = height - np.arange(height), np.arange(width)[None]
    broken = [noise((96, 8), (4, 8), seed)[0][:height] * 1.8 for seed in (641, 643)]
    left = (between(up, FUNNEL, 0) + broken[0])[:, None] - x
    right = x - (between(up, FUNNEL, 1) + broken[1])[:, None]
    rock = pixels[..., 3] == 255
    gone = (left < 0) & (right < 0)
    pixels[gone] = 0
    tones = shaded(cells((width, height), (8, 6), 645, sizes=0.5, warp=1.2), STONES) * 0.8 - 0.3
    for away in (left, right):
        there = rock & (away >= 0) & (away < 7 + noise((96, 8), (4, 8), 647)[0][:height, None] * 2)
        pixels[there] = paint(np.clip(tones + np.clip(1 - away / 5, 0, 1) * 2.2, 0, 5), LATERITE)[there]
    pale = np.clip(1 - np.abs(x - 84) / 13, 0, 1) * np.clip(1 - up[:, None] / 24, 0, 1)
    pixels[gone] = np.dstack([np.broadcast_to(DAY[3], (height, width, 3)), 210 * pale])[gone]

    return pixels.astype(np.uint8)
