"""Pixel tools for the ferry and the bridge (pd_crossings*.py): paintings on their own pixels as
arrays, columns taken out where wood runs on, ropes laid pixel by pixel, lamplight on what
stands near a lamp, and pieces put onto few colours."""
import numpy as np
from PIL import Image

from pd_art import painting

# twisted rope, dark to light, from the bridge's painting
ROPE = [(36, 33, 38), (88, 70, 50), (134, 106, 72), (180, 148, 102), (214, 190, 144)]
GLASS = [(255, 246, 206), (255, 220, 132), (246, 176, 78)]


def own(name, colours=32):
    return np.asarray(painting(name, None, colours)).copy()


def blank(width, height):
    return np.zeros((height, width, 4), np.uint8)


def image(pixels):
    return Image.fromarray(pixels)


def cut(pixels, left, top, right, bottom):
    """The part from (left, top) to before (right, bottom), as its own copy."""
    return pixels[top:bottom, left:right].copy()


def without_columns(pixels, *spans):
    """Without the columns from..to of each span: the wood on both sides meets."""
    keep = np.ones(pixels.shape[1], bool)
    for start, end in spans:
        keep[start:end] = False

    return pixels[:, keep]


def side_by_side(*parts):
    return np.concatenate(parts, axis=1)


def lay(canvas, piece, x, y):
    """Lays a piece with its corner at (x, y); what falls outside is left off."""
    height, width = canvas.shape[:2]
    left, top = max(0, -x), max(0, -y)
    right = min(piece.shape[1], width - x)
    bottom = min(piece.shape[0], height - y)
    if right <= left or bottom <= top:
        return canvas

    part = piece[top:bottom, left:right]
    seen = part[..., 3] > 0
    canvas[y + top : y + bottom, x + left : x + right][seen] = part[seen]

    return canvas


def dot(canvas, x, y, colour):
    if 0 <= y < canvas.shape[0] and 0 <= x < canvas.shape[1]:
        canvas[y, x] = (*colour, 255)


def bar(canvas, box, colour):
    left, top, right, bottom = box
    canvas[max(top, 0) : max(bottom, 0), max(left, 0) : max(right, 0)] = (*colour, 255)


def is_near(pixels, colour, reach):
    """Where the picture is within `reach` of a colour, counted over the three channels."""
    away = np.abs(pixels[..., :3].astype(int) - np.array(colour)).sum(-1)

    return (away <= reach) & (pixels[..., 3] > 0)


def graded(pixels, multiply=(1, 1, 1), saturation=1.0, lift=0):
    rgb = pixels[..., :3].astype(float)
    grey = (rgb @ np.array([0.3, 0.59, 0.11]))[..., None]
    rgb = (grey + (rgb - grey) * saturation) * np.array(multiply) + lift
    out = pixels.copy()
    out[..., :3] = np.clip(rgb, 0, 255).round()
    out[pixels[..., 3] == 0] = 0

    return out


def lamplit(pixels, at, reach, strength=0.55):
    """Warm light from a lamp at `at` on the paint within `reach`: strongest near it, on the light
    parts of the paint more than in its cracks."""
    ys, xs = np.mgrid[0 : pixels.shape[0], 0 : pixels.shape[1]]
    away = np.hypot(xs - at[0], ys - at[1]) / reach
    share = np.clip(1 - away, 0, 1) ** 1.3 * strength
    rgb = pixels[..., :3].astype(float)
    bright = (rgb.max(-1) / 255) ** 0.6
    out = pixels.copy()
    warm = rgb * np.array([1.5, 1.12, 0.72]) + np.array([34, 16, 0])
    mix = (share * bright)[..., None]
    out[..., :3] = np.clip(rgb * (1 - mix) + warm * mix, 0, 255).round()
    out[pixels[..., 3] == 0] = 0

    return out


def few(pixels, colours):
    """Onto a palette of its own, its alpha all or nothing."""
    solid = pixels[..., 3] > 127
    row = Image.fromarray(pixels[solid][:, :3][None])
    paletted = row.quantize(colours, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)
    out = np.zeros_like(pixels)
    out[solid] = np.concatenate([np.asarray(paletted.convert('RGB'))[0], np.full((solid.sum(), 1), 255)], 1)

    return out


def indexed(picture):
    """A small file: the picture on its own palette, its clear pixels one entry."""
    pixels = np.asarray(picture.convert('RGBA'))
    colours, places = np.unique(pixels.reshape(-1, 4), axis=0, return_inverse=True)
    if len(colours) > 256:
        return picture

    out = Image.fromarray(places.reshape(pixels.shape[:2]).astype(np.uint8), 'P')
    # a palette of 17 or more keeps the file at 8 bits, the least the game's tests read
    full = np.zeros((max(len(colours), 17), 3), np.uint8)
    full[: len(colours)] = colours[:, :3]
    out.putpalette(full.tobytes(), 'RGB')
    out.info['transparency'] = bytes(int(alpha) for alpha in colours[:, 3])

    return out


def sag_row(x, start, end, sag):
    """The row of a rope hung from `start` to `end`, `sag` rows down at its middle."""
    share = (x - start[0]) / (end[0] - start[0])

    return start[1] + (end[1] - start[1]) * share + 4 * sag * share * (1 - share)


def lay_rope(canvas, rows, first, thick=2):
    """A twisted rope along `rows` (its top row at each column from `first` on): its strands run
    slantwise, light above, dark under."""
    for i, row in enumerate(rows):
        x, y = first + i, int(round(row))
        twist = (x + y) % 4
        dot(canvas, x, y, ROPE[4] if twist < 2 else ROPE[2])
        if thick > 2:
            dot(canvas, x, y + 1, ROPE[3] if twist in (1, 2) else ROPE[1])

        dot(canvas, x, y + thick - 1, ROPE[1])
        dot(canvas, x, y + thick, ROPE[0])


def hang_rope(canvas, x, top, foot, lean=0):
    """A thin rope straight down, `lean` columns along at its foot."""
    for y in range(top, foot):
        column = x + round(lean * (y - top) / max(foot - top - 1, 1))
        dot(canvas, column, y, ROPE[3] if y % 3 else ROPE[1])
        dot(canvas, column + 1, y, ROPE[0] if y % 3 else ROPE[1])


def slanted(piece, rise):
    """Set aslant by whole pixels: its right end `rise` rows lower than its left (up if under 0)."""
    height, width = piece.shape[:2]
    out = blank(width, height + abs(rise))
    for x in range(width):
        shift = round(rise * x / max(width - 1, 1)) + max(0, -rise)
        out[shift : shift + height, x] = piece[:, x]

    return out
