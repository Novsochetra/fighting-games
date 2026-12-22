"""Drawing helpers for the Dig's own pieces (sp_zone_dig_pieces.py): the kit's own earth cut to a lit,
broken shape, raw logs, planks and roots, all lit from the upper left with blue-teal shade.
"""

import os

import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.join(HERE, '../../../../apps/web/games/steel-and-dust-2/assets/backdrops/sambor-prei-kuk')

SHADE = np.array([18, 26, 34], float)
LOG = [(26, 26, 32), (58, 46, 40), (88, 66, 50), (118, 90, 64), (152, 120, 84)]
END = [(70, 54, 42), (132, 104, 72), (176, 146, 104)]
ROOT = [(38, 40, 40), (98, 88, 70), (156, 136, 100)]


def fill():
    return np.asarray(Image.open(os.path.join(ART, 'fill-sp-dig.png')).convert('RGBA')).astype(float)


def save(values, relative):
    path = os.path.join(ART, f'{relative}.png')
    Image.fromarray(np.clip(values, 0, 255).round().astype(np.uint8), 'RGBA').save(path, optimize=True)
    print(relative, values.shape[1], 'x', values.shape[0])


def brick_box(texture, size):
    """Where the kit's earth holds the most footing brick in its lower half, so a block is that footing."""
    height, width = size
    red = (texture[..., 0] - texture[..., 2]) > 25
    best, place = -1, (0, 0)
    for top in range(0, texture.shape[0] - height, 2):
        for left in range(0, texture.shape[1] - width, 4):
            share = red[top + height // 2:top + height, left:left + width].mean()
            if share > best:
                best, place = share, (top, left)

    return place


def walk(length, random, reach, rough=1):
    """A broken edge: runs of 1 to 4 columns, each at its own depth up to `reach`, `rough` the most likely."""
    out = []
    while len(out) < length:
        depth = int(random.integers(0, reach + 1)) if random.random() < 0.6 else rough
        out.extend([depth] * int(random.integers(1, 5)))

    return np.array(out[:length])


def lit_edges(values, light=38, dark=True):
    """A pale rim where the mass meets air up and to the left, a blue-teal line down and to the right."""
    solid = values[..., 3] > 0
    up = solid & ~np.pad(solid, ((1, 0), (0, 0)))[:-1]
    left = solid & ~np.pad(solid, ((0, 0), (1, 0)))[:, :-1]
    down = solid & ~np.pad(solid, ((0, 1), (0, 0)))[1:]
    right = solid & ~np.pad(solid, ((0, 0), (0, 1)))[:, 1:]

    out = values.copy()
    out[up | left, :3] = np.minimum(255, out[up | left, :3] + light)
    if dark:
        out[(down | right) & ~(up | left), :3] = SHADE

    return out


def cracked(values, start, random, length=10):
    """A crack from `start` down at a slant: a dark line, its right lip caught by the light."""
    y, x = start
    for _ in range(length):
        if 0 <= y < values.shape[0] and 0 < x < values.shape[1] - 1 and values[y, x, 3] > 0:
            values[y, x, :3] = SHADE
            values[y, x + 1, :3] = np.minimum(255, values[y, x + 1, :3] + 26)

        y, x = y + 1, x + int(random.choice([-1, 0, 0, 1]))

    return values


def block(size, random, crown=0, bite=3, at=None):
    """A piece of the footing's own earth and brick (`at` in the kit's fill, or where that holds the most
    brick): teeth on its top `crown` high, its foot broken."""
    height, width = size
    texture = fill()
    top, left = at or brick_box(texture, (height + crown, width))
    out = texture[top:top + height + crown, left:left + width].copy()
    teeth = walk(width, random, crown, crown // 2) if crown else np.zeros(width, int)
    feet = walk(width, random, bite, 1)
    for x in range(width):
        out[:teeth[x], x, 3] = 0
        out[out.shape[0] - feet[x]:, x, 3] = 0

    sides = walk(out.shape[0], random, 3, 1), walk(out.shape[0], random, 3, 1)
    for y in range(out.shape[0]):
        out[y, :sides[0][y], 3] = 0
        out[y, width - sides[1][y]:, 3] = 0

    return lit_edges(out)


def sag(values, at, by=1):
    """The part right of `at` sunk a row or two, as a block that has cracked and is going."""
    out = values.copy()
    out[by:, at:] = values[:-by, at:]
    out[:by, at:, 3] = 0

    return out


def log(length, thick, angle, random):
    """A raw log on a slant (`angle` from the floor, in degrees), bark streaked along it, lit above."""
    turn = np.radians(angle)
    axis = np.array([np.cos(turn), -np.sin(turn)])
    normal = np.array([-axis[1], axis[0]])
    width = int(abs(axis[0]) * length + thick * 2) + 2
    height = int(abs(axis[1]) * length + thick * 2) + 2

    out = np.zeros((height, width, 4))
    foot = np.array([thick, height - thick - 1], float)
    streaks = random.integers(0, 3, length + 4)
    for y in range(height):
        for x in range(width):
            offset = np.array([x, y], float) - foot
            along, across = offset @ axis, offset @ normal
            if -0.5 <= along <= length and abs(across) <= thick / 2:
                side = across / (thick / 2)
                step = 3 - (side > 0.35) - (side > 0.75) + (side < -0.55)
                step -= streaks[int(along)] == 0
                out[y, x, :3], out[y, x, 3] = LOG[int(np.clip(step, 1, 4))], 255
                if along < 1.5:
                    out[y, x, :3] = END[1 if abs(across) < thick / 4 else 0]

    return out, foot


def lay(canvas, piece, at):
    """Lays a picture's opaque pixels with their top left at `at` (row, column)."""
    top, left = at
    height, width = piece.shape[:2]
    view = canvas[max(0, top):top + height, max(0, left):left + width]
    part = piece[max(0, -top):max(0, -top) + view.shape[0], max(0, -left):max(0, -left) + view.shape[1]]
    solid = part[..., 3] > 0
    view[solid] = part[solid]


def root(canvas, start, length, random, sway=1):
    """A root hanging down from `start`: three tones, lit on its left, wandering as it goes."""
    y, x = start
    for i in range(length):
        x += int(random.choice([-sway, 0, 0, 0, sway])) if i > 2 else 0
        for dx, tone in ((-1, 2), (0, 1), (1, 0)):
            if 0 <= y + i < canvas.shape[0] and 0 <= x + dx < canvas.shape[1]:
                canvas[y + i, x + dx, :3], canvas[y + i, x + dx, 3] = ROOT[tone], 255
