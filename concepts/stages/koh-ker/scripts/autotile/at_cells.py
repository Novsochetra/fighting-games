"""16 x 16 cells cut from a painting on its own stone grid: the painting folded to one small palette,
then every game pixel takes the colour most of its painting pixels hold (a mode, never a blend), so
the pixels stay hard. Each cell runs from just past its left and top joints to the middle of its
right and bottom ones, so every cell carries its joint on its last column and row, alike.
"""
import numpy as np
from PIL import Image

CELL = 16


def palette_of(values, colours):
    solid = values[..., 3] > 128
    pixels = values[solid][:, :3].astype(np.uint8)
    strip = Image.fromarray(pixels.reshape(1, -1, 3), 'RGB')
    folded = strip.quantize(colours, method=Image.Quantize.MEDIANCUT, kmeans=4)

    return np.array(folded.getpalette()[:colours * 3], dtype=np.float64).reshape(-1, 3)


def indexed(values, palette):
    # every painting pixel as its nearest palette colour; -1 where the ground was keyed off
    flat = values[..., :3].reshape(-1, 3)
    nearest = np.empty(len(flat), dtype=np.int16)
    for start in range(0, len(flat), 65536):
        chunk = flat[start:start + 65536]
        nearest[start:start + 65536] = ((chunk[:, None] - palette[None]) ** 2).sum(axis=2).argmin(axis=1)
    out = nearest.reshape(values.shape[:2])
    out[values[..., 3] <= 128] = -1

    return out


def mode_of(block, solid_share=0.5):
    picks = block[block >= 0]
    if picks.size < solid_share * block.size:
        return -1

    return int(np.bincount(picks).argmax())


def sampled(index, box, solid_share=0.5, size=(CELL, CELL)):
    # the painting box (left, top, right, bottom, in painting pixels) as `size` game pixels
    left, top, right, bottom = box
    width, height = size
    xs = np.linspace(left, right, width + 1)
    ys = np.linspace(top, bottom, height + 1)
    out = np.full((height, width), -1, dtype=np.int16)
    for row in range(height):
        for column in range(width):
            y0, y1 = int(round(ys[row])), max(int(round(ys[row + 1])), int(round(ys[row])) + 1)
            x0, x1 = int(round(xs[column])), max(int(round(xs[column + 1])), int(round(xs[column])) + 1)
            window = index[max(0, y0):max(0, y1), max(0, x0):max(0, x1)]
            out[row, column] = mode_of(window, solid_share) if window.size else -1

    return out


def spans(edges, pitch):
    # the joints' middles as cell spans that end half a game pixel past each joint's middle
    half = pitch / CELL / 2

    return [(edges[i] + (half if i else 0), edges[i + 1] + (half if i + 1 < len(edges) - 1 else 0))
            for i in range(len(edges) - 1)]


def rgba(cell, palette):
    out = np.zeros(cell.shape + (4,), dtype=np.uint8)
    solid = cell >= 0
    out[solid, :3] = palette[cell[solid]].astype(np.uint8)
    out[solid, 3] = 255

    return out


def despeckled(cell):
    # a pixel no neighbour shares takes the colour most of its neighbours hold: the noise of a
    # busy texture calmed, its shapes kept
    out = cell.copy()
    height, width = cell.shape
    for y in range(height):
        for x in range(width):
            if cell[y, x] < 0:
                continue

            around = cell[max(0, y - 1):y + 2, max(0, x - 1):x + 2].ravel()
            others = around[around >= 0]
            if (others == cell[y, x]).sum() <= 1 and others.size > 3:
                out[y, x] = int(np.bincount(others).argmax())

    return out
