"""16 x 16 cells for the Banteay Srei tile kits, cut on their sheets' joints, with the light of the
plan: the sun on the right, so a run's right face and its cap's right end are lit warm, the left
ones in deep teal shade; and one walk line drawn the same in every top so a run reads as one edge.
"""
import numpy as np
from PIL import Image

import bs_paths  # noqa: F401
import kit_cells as cells
from bs_art import array, keyed, picture, resized, trimmed
from bs_layer_kit import despeckled_band

BLOCK = 16


def rgb(colour):
    return np.array(colour, dtype=float)


def band_of(name, pitch, box=None):
    return despeckled_band(trimmed(resized(keyed(name, box=box), BLOCK / pitch)))


def surface(band, share=0.9):
    alpha = np.asarray(band.getchannel('A')) > 0

    return next(y for y in range(band.height) if alpha[y].mean() >= share)


def tops_from(band, count=8, lift=0):
    return cells.band_cells(band, surface(band) - lift, count)


def texture(name, pitch, count=8, top=0):
    image = resized(keyed(name).convert('RGBA'), BLOCK / pitch)
    first = cells.band_cells(image, top, count // 2)
    second = cells.band_cells(image, top + BLOCK, count - count // 2)

    return first + second


def cracked(cell, seed):
    # a hairline crack down the block, its lit lip on the right, toward the sun
    rng = np.random.default_rng(seed)
    values = array(cell)
    x = int(rng.integers(4, 12))
    for y in range(int(rng.integers(0, 4)), BLOCK - int(rng.integers(0, 4))):
        values[y, x, :3] = values[y, x, :3] * 0.35
        if x + 1 < BLOCK:
            values[y, x + 1, :3] = np.minimum(values[y, x + 1, :3] * 1.25, 255)
        x = int(np.clip(x + rng.integers(-1, 2) * (rng.random() < 0.35), 1, BLOCK - 2))

    return picture(values)


def carved_cell(index, colour, share):
    # one of the temple's carved blocks (lotus band, rosette, balusters), sized to a cell and
    # leaned into the kit's own stone
    from bs_art import pieces

    found = pieces(keyed('bs-tile-blocks-carved'), join=4)[index][1]

    return lean(resized(found, size=(BLOCK, BLOCK)), colour, share)


def varied(fill, deep, colour, seed=0):
    # so no stretch of the body reads flat: a cracked block among the courses, a carved block and a
    # crack among the deep ones
    fill = list(fill)
    deep = list(deep)
    fill[3] = cracked(fill[3], seed)
    fill[6] = cracked(fill[6], seed + 1)
    deep[5] = cracked(deep[5], seed + 3)
    deep[6] = carved_cell(1, colour, 0.5)
    deep[7] = cracked(deep[7], seed + 2)

    return fill, deep


def flat(cells_, amount):
    return cells.flattened(cells_, amount)


def running_bond(fill):
    # the second course laid half a block over: each cell the right half of one block and the
    # left half of the next, so the courses do not stack joint over joint
    out = []
    for i in range(len(fill)):
        cell = Image.new('RGBA', (BLOCK, BLOCK))
        cell.paste(fill[i].crop((BLOCK // 2, 0, BLOCK, BLOCK)), (0, 0))
        cell.paste(fill[(i + 3) % len(fill)].crop((0, 0, BLOCK // 2, BLOCK)), (BLOCK // 2, 0))
        out.append(cell)

    return out


def walk_line(cell, colours):
    values = array(cell)
    solid = values[..., 3] > 0
    for x in range(BLOCK):
        rows = np.nonzero(solid[:, x])[0]
        for i, colour in enumerate(colours):
            if len(rows) and rows[0] + i < BLOCK:
                values[rows[0] + i, x, :3] = colour

    return picture(values)


def edged(cell, side, colour, width=2, gain=1.0, share=1.0):
    values = array(cell)
    values[..., :3] *= gain
    columns = slice(0, width) if side == 'left' else slice(BLOCK - width, BLOCK)
    values[:, columns, :3] += (rgb(colour) - values[:, columns, :3]) * share

    return picture(values)


def lean(cell, colour, share):
    values = array(cell)
    values[..., :3] += (rgb(colour) - values[..., :3]) * share

    return picture(values)


def toned(cells_, colour, share, gain=1.0):
    return [lean(picture(array(cell) * [gain, gain, gain, 1]), colour, share) for cell in cells_]


def caps(tops, shade, sun):
    return [edged(tops[0], 'left', shade, 3, 0.8, 0.85), edged(tops[1], 'right', sun, 2, 1.05, 0.7)]


def faces(fill, shade, sun):
    left = [edged(cell, 'left', shade, 3, 0.62, 0.8) for cell in fill[:2]]
    right = [edged(cell, 'right', sun, 2, 1.08, 0.6) for cell in fill[2:4]]

    return left + right


def under_cells(name, pitch, reference_colour=None, share=0.0):
    band = band_of(name, pitch)
    alpha = np.asarray(band.getchannel('A')) > 0
    last_full = max(y for y in range(band.height) if alpha[y].mean() >= 0.95)
    under = cells.band_cells(band, max(0, last_full - 9), 6)
    if reference_colour is not None:
        under = [lean(cell, reference_colour, share) for cell in under]

    return under + [cells.rounded(under[0], 'left'), cells.rounded(under[1], 'right')]


def strand(seed, palette, kind='root'):
    # a hanging root, weed or soot drip, drawn a pixel at a time down from the cell's top
    rng = np.random.default_rng(seed)
    values = np.zeros((BLOCK, BLOCK, 4))
    for _ in range(int(rng.integers(1, 4))):
        x, length = int(rng.integers(1, BLOCK - 2)), int(rng.integers(4, 13 if kind == 'root' else 8))
        for y in range(length):
            shade = palette[min(len(palette) - 1, y * len(palette) // length)]
            values[y, x, :3], values[y, x, 3] = shade, 255
            if kind == 'root' and rng.random() < 0.25:
                x = int(np.clip(x + rng.integers(-1, 2), 0, BLOCK - 1))

    return picture(values)


def hangs(seed, palette, kind='root'):
    empty = picture(np.zeros((BLOCK, BLOCK, 4)))

    return [strand(seed + i, palette, kind) for i in range(6)] + [empty, empty]


def halves(tops):
    return [cells.tread(top) for top in tops[:4]]


def ledges(tops, unders):
    built = [cells.built_ledge(top, low) for top, low in zip(tops[:4], unders[:4])]

    return [cells.rounded(built[0], 'left', 3), built[1], built[2], cells.rounded(built[3], 'right', 3)]


def inner(top):
    return cells.inner(top)


def opaque_share(cell):
    return (np.asarray(cell.getchannel('A')) > 0).mean()


def flipped(cell):
    return cell.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
