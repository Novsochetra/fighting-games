"""What the layers of the gallery, the yard, the heart and the sanctuary share: canvases, a painting's
things by number, colour ramps by light, noise that is the same on every run, and skies in flat steps.
"""
import numpy as np
from PIL import Image

from bc_art import painting, pieces, save
from bc_fit import folded, shrunk  # noqa: F401 (the layers import them from here)

TALL = 216
LIGHT = np.array([0.3, 0.59, 0.11])


def canvas(width, height=TALL):
    return Image.new('RGBA', (width, height))


def nth(name, index, **options):
    return pieces(painting(name), **options)[index]


def put(base, piece, x, foot):
    """Left edge at x, lowest row on `foot - 1`; what stands past the canvas is cut."""
    top = foot - piece.height
    base.alpha_composite(piece, (max(x, 0), max(top, 0)), (max(-x, 0), max(-top, 0)))

    return base


def flipped(piece):
    return piece.transpose(Image.FLIP_LEFT_RIGHT)


def pixels(picture):
    return np.asarray(picture.convert('RGBA')).copy()


def image(values):
    return Image.fromarray(np.clip(values, 0, 255).astype(np.uint8), 'RGBA')


def light_of(values):
    return values[..., :3].astype(float) @ LIGHT


def smaller(piece, height=None, width=None):
    return shrunk(folded(piece, 24), width=width, height=height)


def ramped(picture, colours, steps=None):
    """Every painted pixel takes one of `colours`, dark to light, by its light: even shares of the
    picture each, or the shares of `steps`."""
    values = pixels(picture)
    solid = values[..., 3] > 0
    light = light_of(values)
    steps = steps or [share / len(colours) for share in range(1, len(colours))]
    tones = np.digitize(light, np.quantile(light[solid], steps))
    values[solid, :3] = np.array(colours, np.uint8)[tones[solid]]

    return image(values)


def by_light(picture, colours, lights):
    """As `ramped`, but the tones part at fixed lights, so one flat face of a stone keeps one tone."""
    values = pixels(picture)
    solid = values[..., 3] > 0
    values[solid, :3] = np.array(colours, np.uint8)[np.digitize(light_of(values), lights)[solid]]

    return image(values)


def is_leaf(values):
    red, green, blue = (values[..., channel].astype(int) for channel in range(3))

    return (green > red + 3) & (green > blue + 14)


def is_wood(values):
    red, green, blue = (values[..., channel].astype(int) for channel in range(3))

    return (red > green + 16) & (red > blue + 26)


def lifted(ramp, share):
    """A ramp made lighter: the game lays the eclipse's shade over the picture, so it is painted without it."""
    return [tuple(min(round(part * share), 255) for part in colour) for colour in ramp]


def shares_of(count, bright):
    """Where the tones of a ramp part: even shares, but the last tone keeps to `bright` of the picture."""
    return [(1 - bright) * step / (count - 1) for step in range(1, count)]


def dyed(picture, stone, leaf=None, wood=None, bright=0.1):
    """Stone, leaves and timber each onto a ramp of their own, dark to light."""
    values = pixels(picture)
    out = values.copy()
    solid = values[..., 3] > 0
    leaves = solid & is_leaf(values) if leaf else np.zeros_like(solid)
    timber = solid & is_wood(values) & ~leaves if wood else np.zeros_like(solid)
    for mask, ramp in ((leaves, leaf), (timber, wood), (solid & ~leaves & ~timber, stone)):
        if mask.sum() < 4:
            continue

        light = light_of(values)
        cuts = np.quantile(light[mask], shares_of(len(ramp), bright))
        out[mask, :3] = np.array(ramp, np.uint8)[np.digitize(light[mask], cuts)]

    return image(out)


def noise(length, step, seed):
    """A smooth random walk from 0 to 1, the same on every run."""
    rng = np.random.default_rng(seed)
    knots = rng.random(int(length / step) + 3)

    return np.interp(np.arange(length) / step, np.arange(len(knots)), knots)


def field(shape, step, seed):
    """Smooth noise from 0 to 1 over a picture, `step` pixels (across, down) from knot to knot."""
    height, width = shape
    across, down = step if isinstance(step, tuple) else (step, step)
    rng = np.random.default_rng(seed)
    knots = rng.random((int(height / down) + 3, int(width / across) + 3))
    along = np.stack([np.interp(np.arange(width) / across, np.arange(knots.shape[1]), row) for row in knots])

    return np.stack([np.interp(np.arange(height) / down, np.arange(along.shape[0]), column) for column in along.T], 1)


def edge_of(width, row, wobble, seed):
    """Where one step of a sky ends: a long uneven stair of its own, never a ruled line."""
    slow = noise(width, 71, seed) - 0.5
    quick = np.round(noise(width, 19, seed + 1) * 3) / 3 - 0.5

    return row + np.round(slow * 2.4 * wobble + quick * wobble)


def dashes(index, step, width, edge, rng):
    """Short strokes of the step above, let into the one below its edge, as a brush leaves them."""
    for _ in range(width // 34):
        x, long, down = int(rng.integers(0, width)), int(rng.integers(5, 26)), int(rng.integers(1, 4))
        for column in range(x, min(x + long, width)):
            row = int(edge[column]) + down
            if 0 < row < index.shape[0]:
                index[row, column] = step


def sky(size, stops, seed=1, wobble=4, glow=None):
    """Flat steps of colour from the top down. `stops` are (row, colour); `glow` (x, y, reach, rows)
    lifts the steps round a light, so the sky is paler there."""
    width, height = size
    rng = np.random.default_rng(seed)
    lift = np.zeros((height, width))
    if glow:
        x, y, reach, rows = glow
        away = np.hypot((np.arange(width)[None] - x) * 0.72, np.arange(height)[:, None] - y)
        lift = np.clip(1 - away / reach, 0, 1) * rows

    down = np.arange(height)[:, None] + lift
    index = np.zeros((height, width), int)
    edges = [edge_of(width, row, wobble, seed + 10 * i) for i, (row, _) in enumerate(stops[1:])]
    for edge in edges:
        index += down >= edge[None]

    for step, edge in enumerate(edges):
        # the edge as it stands after the lift
        dashes(index, step, width, (index <= step).sum(axis=0), rng)

    out = np.zeros((height, width, 4), np.uint8)
    out[..., :3] = np.array([colour for _, colour in stops], np.uint8)[index]
    out[..., 3] = 255

    return image(out)


def written(layers):
    for name, picture in layers.items():
        save(picture, f'{name}.png')
        print(name, picture.size, len(picture.getcolors(100000)), 'colours', flush=True)
