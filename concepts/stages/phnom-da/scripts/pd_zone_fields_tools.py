"""How pd_zone_fields.py draws what bends: poles, trunks and ropes along a curve."""
import numpy as np
from PIL import Image

INK = (22, 22, 24)


def blank(width, height):
    return np.zeros((height, width, 4), np.uint8)


def bezier(start, bend, end, steps=400):
    share = np.linspace(0, 1, steps)[:, None]
    start, bend, end = (np.array(spot, float) for spot in (start, bend, end))

    return (1 - share) ** 2 * start + 2 * share * (1 - share) * bend + share ** 2 * end


def sides(path):
    """At each step of a path, the way across it that points away from the light, upper left."""
    ahead = np.gradient(path, axis=0)
    ahead /= np.maximum(np.hypot(*ahead.T), 1e-6)[:, None]
    across = np.column_stack([-ahead[:, 1], ahead[:, 0]])

    return across * np.where(across @ (0.62, 0.78) < 0, -1, 1)[:, None]


def bodied(size, path, widths, colours, bands=None):
    """A round thing along `path`, `widths` wide at its two ends, lit from the upper left: `colours` go
    from its light side to its dark one. `bands(step along it, across -1..1)` darkens or lightens."""
    width, height = size
    pixels = blank(width, height)
    away = np.full((height, width), np.inf)
    y, x = np.mgrid[0:height, 0:width] + 0.5
    lengths = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(path, axis=0).T))])
    for i, ((px, py), side) in enumerate(zip(path, sides(path))):
        half = (widths[0] + (widths[1] - widths[0]) * i / (len(path) - 1)) / 2
        far = np.hypot(x - px, y - py)
        mine = (far <= half) & (far < away)
        away[mine] = far[mine]
        across = np.clip(((x - px) * side[0] + (y - py) * side[1]) / half, -1, 1)
        tone = (across + 1) / 2 * (len(colours) - 1) + (0 if bands is None else bands(lengths[i], across))
        steps = np.clip(np.round(tone).astype(int), 0, len(colours) - 1)
        pixels[mine, :3] = np.array(colours)[steps][mine]
        pixels[mine, 3] = 255

    return pixels


def ringed(pixels, colour=INK, foot=True):
    """A one-pixel outline round everything solid; none under the foot unless `foot` is False."""
    out = np.pad(pixels, ((1, 1), (1, 1), (0, 0)))
    solid = out[..., 3] > 0
    ring = np.zeros_like(solid)
    for axis in (0, 1):
        for way in (1, -1):
            ring |= np.roll(solid, way, axis)
    ring &= ~solid
    if foot:
        ring[-1] = False
    out[ring] = (*colour, 255)

    return out[:-1] if foot else out


def line(pixels, start, end, colour, alpha=255):
    steps = int(max(abs(end[0] - start[0]), abs(end[1] - start[1]))) + 1
    for share in np.linspace(0, 1, steps):
        x, y = round(start[0] + (end[0] - start[0]) * share), round(start[1] + (end[1] - start[1]) * share)
        if 0 <= y < pixels.shape[0] and 0 <= x < pixels.shape[1]:
            pixels[y, x] = (*colour, alpha)

    return pixels


def picture(pixels):
    return Image.fromarray(pixels)


def massed(piece, shade):
    """Its blades drawn together, dark teal but for the seed heads: thin and pale they were a mesh over the water."""
    out = np.asarray(piece).copy()
    solid = out[..., 3] > 0
    gaps = np.zeros_like(solid)
    gaps[:, 1:-1] = ~solid[:, 1:-1] & solid[:, :-2] & solid[:, 2:]
    rgb = out[..., :3].astype(float)
    seeds = rgb[..., 0] > rgb[..., 1]
    out[..., :3] = np.where(seeds[..., None], rgb * 0.78, rgb * (0.44, 0.52, 0.62))
    out[gaps] = (*shade, 255)

    return Image.fromarray(out)
