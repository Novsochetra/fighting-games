"""The Heart's pieces (`he-`): the giant fig with its face tower (behind the fight, never stood
on), pale fig roots, the propped and the carved doorways, the fallen hall's pillars, heaps, the
braziers, and the two covers.
"""
import numpy as np
from PIL import Image

from bc_art import boxed, graded, painting, trimmed
from bc_ec_common import candle_group, fire_piece, painted
from bc_ec_lib import MISSION, Brush, blank, flipped, given, only, outlined, rows_of, small
from bc_ec_stone import ragged_sides, ragged_top

HALL = MISSION / 'chatgpt' / 'fallen-hall.png'
FIG_SCALE = 0.5


def sage(picture, saturation=0.72):
    """Toward the Heart's deep teal and dark sage."""
    return graded(picture, (0.86, 0.96, 0.98), saturation)


def holes(solid):
    """The clear pixels walled in on every side, as sets of points, largest first."""
    seen = solid.copy()
    height, width = solid.shape
    found = []
    for sy in range(height):
        for sx in range(width):
            if seen[sy, sx]:
                continue

            found.append(flooded(seen, sx, sy))

    inner = [spot for spot in found if not touches_edge(spot, width, height)]

    return sorted(inner, key=len, reverse=True)


def flooded(seen, x, y):
    stack, points = [(x, y)], []
    seen[y, x] = True
    while stack:
        px, py = stack.pop()
        points.append((px, py))
        for nx, ny in ((px + 1, py), (px - 1, py), (px, py + 1), (px, py - 1)):
            if 0 <= ny < seen.shape[0] and 0 <= nx < seen.shape[1] and not seen[ny, nx]:
                seen[ny, nx] = True
                stack.append((nx, ny))

    return points


def touches_edge(points, width, height):
    return any(x in (0, width - 1) or y in (0, height - 1) for x, y in points)


def back_wall(picture, largest=1):
    """Fills a doorway the painting left clear with a dim wall of courses, so no sky shows
    through the stone."""
    values = np.asarray(picture).copy()
    walled = np.vstack([values[..., 3] > 0, np.ones((1, values.shape[1]), bool)])
    for spot in holes(walled)[:largest]:
        top = min(y for _, y in spot)
        for x, y in spot:
            joint = y % 7 == 0 or (x + (y // 7) * 5) % 13 == 0
            shade = (13, 26, 33) if joint or y - top < 4 else (22, 42, 48)
            values[y, x] = (*shade, 255)

    return Image.fromarray(values, 'RGBA')


def fig():
    """The great fig with the face tower in its roots, a candle alight in the doorway."""
    tree = small(given('great-fig'), FIG_SCALE, 32)

    return {'frames': [back_wall(sage(tree, 0.85))], 'behind': True}


def stone_only(picture):
    """The painting's trees lean over its stones: their leaves are dropped."""
    return only(picture, lambda red, green, blue: ~((green > red + 2) & (green > blue + 14)))


def doorway(box, scale, leaves):
    """A doorway of heap-mid; `leaves` is the corner its neighbour's tree hangs into."""
    cut = stone_only(painting('heap-mid').crop(box))
    largest = max(boxed(cut), key=lambda item: item[1].width * item[1].height)[1]
    values = np.asarray(small(largest, scale, 24)).copy()
    left, top, right, bottom = leaves
    values[top:bottom, left:right] = 0

    return back_wall(sage(trimmed(Image.fromarray(values, 'RGBA'))))


def doorways():
    return {
        'he-doorway-propped': {'frames': [doorway((216, 40, 308, 170), 0.82, (0, 0, 15, 31))], 'behind': True},
        'he-doorway-carved': {'frames': [doorway((68, 68, 144, 170), 0.82, (43, 0, 70, 14))], 'behind': True},
    }


def bare_sides(picture, dim=52):
    """Takes the dark niche behind a painted column off both its sides, row by row."""
    values = np.asarray(picture).copy()
    light = values[..., :3].astype(float) @ (0.3, 0.59, 0.11)
    for y in range(values.shape[0]):
        lit = np.flatnonzero((light[y] > dim) & (values[y, :, 3] > 0))
        first, last = (lit[0], lit[-1]) if lit.size else (0, -1)
        values[y, :first] = 0
        values[y, last + 1:] = 0

    return trimmed(Image.fromarray(values, 'RGBA'))


def hall_pillar():
    """One pillar of the painted hall, its capital and base kept and the niche behind it cut."""
    hall = painting(str(HALL), width=560, keyed=False)
    scale = 560 / 428
    crop = hall.crop((round(15 * scale), round(56 * scale), round(33 * scale), round(120 * scale)))

    return outlined(bare_sides(crop))


def pillars():
    whole = hall_pillar()
    low = rows_of(whole, whole.height - 24, (26, whole.height - 28))
    stump = ragged(whole.crop((0, whole.height - 40, whole.width, whole.height)), 7, 11)

    return {
        'he-pillar': {'frames': [whole]},
        'he-pillar-low': {'frames': [low]},
        'he-pillar-stump': {'frames': [stump]},
    }


def ragged(picture, depth, seed):
    """A broken head: each column loses a different few rows, the break edged dark."""
    values = np.asarray(picture).copy()
    dice = np.random.default_rng(seed)
    cut = depth
    for x in range(values.shape[1]):
        cut = int(np.clip(cut + dice.integers(-2, 3), 1, depth))
        values[:cut, x] = 0
        if values[cut, x, 3]:
            values[cut, x] = (10, 20, 28, 255)
            values[cut + 1, x] = (150, 160, 130, 255)

    return trimmed(Image.fromarray(values, 'RGBA'))


def clumped(width, height, seed):
    """A cushion of moss, its lit side up and left."""
    brush = Brush(width, height, 'moss', seed)
    for i in range(width // 2):
        x = brush.dice.randrange(0, width - 4)
        y = brush.dice.randrange(height // 3, height - 2)
        brush.oval([x, y - 2, x + 5, y + 3], 1)
        brush.oval([x, y - 2, x + 3, y + 1], 3)
        brush.dot(x + 1, y - 1, 4)

    return brush.image


def root_hump():
    """A pale fig root heaving out of the floor, moss where it goes back in."""
    cut = painting(str(MISSION / 'chatgpt' / 'front-plants.png')).crop((316, 44, 392, 118))
    largest = max(boxed(cut), key=lambda item: item[1].width * item[1].height)[1]
    canvas = blank(largest.width, largest.height - 8)
    canvas.alpha_composite(largest, (0, 0), (0, 8))

    return tapered(canvas, 10)


def tapered(picture, rows):
    """Rounds off a trunk the painting's box cut square: it narrows to a snapped end."""
    values = np.asarray(picture).copy()
    for y in range(rows):
        solid = np.flatnonzero(values[y, picture.width // 2:, 3] > 0) + picture.width // 2
        if not solid.size:
            continue

        inset = round((rows - y) ** 1.4 / 3)
        first, last = solid[0] + inset, solid[-1] - inset // 2
        values[y, :max(first, 0)] = 0
        values[y, max(last, 0) + 1:] = 0
        if first <= last:
            values[y, first] = values[y, last] = (10, 20, 28, 255)

    return trimmed(Image.fromarray(values, 'RGBA'))


def roots():
    hump = small(root_hump(), 0.999, 16)

    return {
        'he-root': {'frames': [hump]},
        'he-root-b': {'frames': [flipped(small(hump, 0.72, 16))]},
    }


def root_cover():
    """Roots heaved over old blocks, wide enough to hide behind."""
    blocks = painted('hide-heap', 0, 0.52)
    hump = small(root_hump(), 0.75, 16)
    canvas = blank(58, max(blocks.height, hump.height))
    canvas.alpha_composite(blocks, (0, canvas.height - blocks.height))
    canvas.alpha_composite(hump, (58 - hump.width, canvas.height - hump.height))

    return canvas


def covers():
    return {
        'hide-roots': {'frames': [root_cover()]},
        'hide-lintel': {'frames': [painted('hide-heap', 1, 0.74)]},
        'he-winch-crate': {'frames': [painted('hide-heap', 2, 0.6)]},
    }


def heaps():
    heap = sage(small(given('fallen-bay').crop((206, 92, 366, 175)), 0.5, 24))

    return {
        'he-heap': {'frames': [ragged_sides(ragged_top(heap, 5, 7), 3, ('left', 'right'))]},
    }


def brazier():
    lamp = painted('lamps', 5, 0.62)
    cold = np.asarray(lamp).copy()
    cold[:10] = 0
    bowl = trimmed(Image.fromarray(cold, 'RGBA'))

    return fire_piece(bowl, [(bowl.width // 2, 1)], big=True)


def fires():
    return {
        'he-brazier': brazier(),
        'he-candles': candle_group(31, 4, 21),
        'he-candles-b': candle_group(47, 2, 10),
        'he-spirit': {'frames': [painted('dress-offerings', 0, 0.55)]},
    }


def greens():
    return {
        'he-fern': {'frames': [painted('tile-heap-dress-r2', 0, 0.8)], 'wind': True},
        'he-fern-dark': {'frames': [painted('tile-heap-dress', 0, 0.85, 'moss')], 'wind': True},
        'he-mushrooms': {'frames': [painted('tile-heap-dress', 5, 0.7)]},
        'he-mushrooms-b': {'frames': [painted('tile-heap-dress-r2', 5, 0.62)]},
        'he-finial': {'frames': [painted('tile-heap-dress', 9, 0.85)]},
        'he-drum-stone': {'frames': [painted('tile-heap-dress', 10, 0.8)]},
        'he-ball': {'frames': [painted('tile-heap-dress', 3, 0.7, 'heart')]},
        'he-moss': {'frames': [clumped(22, 9, 9)]},
        'he-moss-wide': {'frames': [clumped(40, 8, 12)]},
    }


def heart_pieces():
    return {'he-fig': fig(), **doorways(), **pillars(), **roots(), **covers(), **heaps(),
            **fires(), **greens()}
