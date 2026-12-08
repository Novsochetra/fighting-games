"""Cutting tools for the Koh Ker paintings (copied from Preah Vihear's pv_cut.py), on top of Phnom Kulen's (`kulen_cut.py`): load a
painting, cut a keyed sheet into its pieces in reading order, find how wide one stone block is
painted, tint toward a zone's light, and add the dark outline sprites carry.
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / 'phnom-kulen/scripts'))
from kulen_cut import (  # noqa: E402,F401
    ROOT, array, best_period, colour_count, dissolved_ends, fold, hard, hazed, hemmed, lit, picture,
    pure, resized, sliced_edges, strip, trimmed, unmixed, without_edge_specks,
)

PAINTINGS = Path.home() / 'ComfyUI-Shared/output/koh-ker'
# a speck closer than this (painting pixels) to a piece is part of it: a pebble, a seed head
JOIN = 9
# pieces smaller than this share of the biggest on a sheet are specks, not pieces
SPECK_SHARE = 0.004
OUTLINE = (34, 24, 30, 255)


def painting(name):
    return Image.open(PAINTINGS / f'{name}_00001_.png').convert('RGB')


def keyed(name, box=None):
    image = painting(name)

    return unmixed(image.crop(box) if box else image)


def reading_order(boxes, image_height):
    # pieces whose rows overlap are one row of the sheet, read left to right, rows top to bottom
    order = sorted(range(len(boxes)), key=lambda i: boxes[i][1])
    rows, row_bottom = [], -1
    for i in order:
        top, bottom = boxes[i][1], boxes[i][3]
        if rows and top < row_bottom - 0.25 * (bottom - top):
            rows[-1].append(i)
            row_bottom = max(row_bottom, bottom)
        else:
            rows.append([i])
            row_bottom = bottom

    return [i for row in rows for i in sorted(row, key=lambda j: boxes[j][0])]


def sheet_pieces(name, box=None, join=JOIN, source=None):
    # every piece of a keyed sheet at painting size, as (box, image) in reading order
    image = source if source is not None else keyed(name, box)
    values = np.asarray(image)
    solid = values[..., 3] > 0
    grown = ndimage.binary_dilation(solid, iterations=join) if join else solid
    labels, count = ndimage.label(grown, structure=np.ones((3, 3)))
    labels = np.where(solid, labels, 0)
    sizes = ndimage.sum(solid, labels, range(1, count + 1))
    keep = [i + 1 for i, size in enumerate(sizes) if size >= SPECK_SHARE * sizes.max()]

    found = []
    for label in keep:
        ys, xs = np.nonzero(labels == label)
        piece_box = (int(xs.min()), int(ys.min()), int(xs.max()) + 1, int(ys.max()) + 1)
        piece = values.copy()
        piece[labels != label] = 0
        found.append((piece_box, Image.fromarray(piece, 'RGBA').crop(piece_box)))

    order = reading_order([piece_box for piece_box, _ in found], image.height)

    return [found[i] for i in order]


def pieces(name, scale, box=None, join=JOIN, source=None):
    return [trimmed(resized(piece, scale)) for _, piece in sheet_pieces(name, box, join, source)]


def joint_period(image, axis=1, low=24, high=220):
    # how many painting pixels one block spans: the strongest repeat of the mortar joints, read
    # from the brightness steps across the picture
    grey = array(image.convert('RGB')).mean(axis=2)
    steps = np.abs(np.diff(grey, axis=axis)).mean(axis=1 - axis)
    steps = steps - steps.mean()
    corr = np.correlate(steps, steps, 'full')[len(steps) - 1:]
    corr = corr / corr[0]
    window = corr[low:high]

    return low + int(np.argmax(window))


def tinted(image, factor, lift=(0, 0, 0)):
    values = array(image.convert('RGBA'))
    values[..., :3] = values[..., :3] * np.array(factor) + np.array(lift)

    return picture(values)


def outlined(image, colour=OUTLINE):
    # one pixel of dark round the paint, on a canvas a pixel bigger each side, as the raiders and
    # the props of the older roads carry
    values = np.asarray(image.convert('RGBA'))
    height, width = values.shape[:2]
    out = np.zeros((height + 2, width + 2, 4), np.uint8)
    out[1:-1, 1:-1] = values
    solid = out[..., 3] > 0
    ring = ndimage.binary_dilation(solid, structure=np.array([[0, 1, 0], [1, 1, 1], [0, 1, 0]])) & ~solid
    out[ring] = colour

    return Image.fromarray(out, 'RGBA')


def even_width(image):
    # a sprite is drawn at half scale, so it must be an even number of pixels wide
    if image.width % 2 == 0:
        return image
    padded = Image.new('RGBA', (image.width + 1, image.height))
    padded.paste(image, (0, 0))

    return padded


def frames(pieces_list, width, height, align='bottom'):
    out = Image.new('RGBA', (width * len(pieces_list), height))
    for i, piece in enumerate(pieces_list):
        if piece.width > width or piece.height > height:
            raise ValueError(f'frame {i} is {piece.size}, more than {width}x{height}')
        top = height - piece.height if align == 'bottom' else (height - piece.height) // 2
        out.alpha_composite(piece, (i * width + (width - piece.width) // 2, top))

    return out


def unkeyed(name, scale, box=None):
    # a picture on flat black, for an additive light: the black is its own clear
    image = painting(name)
    image = image.crop(box) if box else image
    size = (round(image.width * scale), round(image.height * scale))

    return image.resize(size, Image.Resampling.LANCZOS)


def light_pieces(name, scale, threshold=24):
    # an additive picture cut into its shapes: each one's box, kept on black
    image = unkeyed(name, scale)
    values = array(image)
    bright = values.max(axis=2) > threshold
    grown = ndimage.binary_dilation(bright, iterations=2)
    labels, count = ndimage.label(grown, structure=np.ones((3, 3)))
    boxes = ndimage.find_objects(labels)
    order = reading_order([(cols.start, rows.start, cols.stop, rows.stop) for rows, cols in boxes], image.height)

    return [image.crop((boxes[i][1].start, boxes[i][0].start, boxes[i][1].stop, boxes[i][0].stop)) for i in order]


def column_pieces(name, box=None, gap=4, source=None, min_fill=1):
    # a sheet of things standing side by side on one line, cut where whole columns are clear
    image = source if source is not None else keyed(name, box)
    solid = (np.asarray(image)[..., 3] > 0).sum(axis=0) > min_fill
    runs, start, clear = [], None, 0
    for x, filled in enumerate(list(solid) + [False] * (gap + 1)):
        if filled:
            start = x if start is None else start
            clear = 0
        elif start is not None:
            clear += 1
            if clear > gap:
                runs.append((start, x - clear + 1))
                start = None

    return [((left, 0, right, image.height), trimmed(image.crop((left, 0, right, image.height)))) for left, right in runs]


def despeckled(image, smallest=6):
    # loose specks a key leaves round a strip (dust, seed heads cut to a pixel or two) go
    values = np.asarray(image).copy()
    labels, count = ndimage.label(values[..., 3] > 0, structure=np.ones((3, 3)))
    sizes = ndimage.sum(labels > 0, labels, range(1, count + 1))
    small = np.isin(labels, [i + 1 for i, size in enumerate(sizes) if size < smallest])
    values[small] = 0

    return Image.fromarray(values, 'RGBA')


def matched(image, reference, strength=0.75):
    # each channel's spread and middle moved toward the reference's, so a sheet painted in
    # another light sits with the strip it joins
    values = array(image.convert('RGBA'))
    ref = array(reference.convert('RGBA'))
    solid, ref_solid = values[..., 3] > 0, ref[..., 3] > 0
    if solid.sum() < 2:
        return image.convert('RGBA')

    for channel in range(3):
        source = values[..., channel][solid]
        target = ref[..., channel][ref_solid]
        moved = (source - source.mean()) / max(source.std(), 1) * target.std() + target.mean()
        values[..., channel][solid] = source + (moved - source) * strength

    return picture(values)


def seam(values, left, right):
    a, b = values[:, left], values[:, right]
    alpha = (a[:, 3] > 0) != (b[:, 3] > 0)
    colour = ((a[:, :3] - b[:, :3]) ** 2).sum(axis=1)

    return alpha.sum() * 30000 + colour[~alpha].sum()


def repeat_cut(image, period=128):
    # the `period` columns whose two ends match best, so the strip tiles sideways
    values = array(image)
    lefts = range(0, image.width - period - 1)
    left = min(lefts, key=lambda x: seam(values, x, x + period) + 0.5 * seam(values, x + 1, x + period + 1))

    return image.crop((left, 0, left + period, image.height))


def standing_pieces(name, ground_rows=40, join=2, smallest=0.002, source=None):
    # things standing side by side on a strip of painted ground: told apart above the ground (its
    # last `ground_rows` painted rows), each cut out by its own pixels and the ground under it,
    # left to right; two crowns that overlap in x stay two pieces
    image = source if source is not None else keyed(name)
    values = np.asarray(image)
    alpha = values[..., 3] > 0
    bottom = int(np.nonzero(alpha.any(axis=1))[0].max())
    ground_top = bottom - ground_rows
    above = alpha.copy()
    above[ground_top:] = False
    grown = ndimage.binary_dilation(above, iterations=join) if join else above
    labels, count = ndimage.label(grown, structure=np.ones((3, 3)))
    labels = np.where(above, labels, 0)
    sizes = ndimage.sum(above, labels, range(1, count + 1))

    found = []
    for label in [i + 1 for i, size in enumerate(sizes) if size >= smallest * alpha.size]:
        mine = labels == label
        cols = np.nonzero(mine[ground_top - 6:ground_top].any(axis=0))[0]
        mask = mine.copy()
        if len(cols):
            mask[ground_top:, cols] = alpha[ground_top:, cols]
        piece = values.copy()
        piece[~mask] = 0
        found.append((int(np.nonzero(mine.any(axis=0))[0].min()), trimmed(Image.fromarray(piece, 'RGBA'))))

    return [piece for _, piece in sorted(found, key=lambda item: item[0])]


def crowned_top(image, seed=1, low=6, high=19):
    # a far band cut straight across ends instead in a skyline of rounded crowns, no two alike
    rng = np.random.default_rng(seed)
    values = np.asarray(image).copy()
    solid = values[..., 3] > 0
    top = int(np.nonzero(solid.any(axis=1))[0].min())
    x, last = 0, None
    while x < values.shape[1]:
        width, depth = int(rng.integers(14, 41)), int(rng.integers(low, high))
        while last and abs(width - last[0]) < 4 and abs(depth - last[1]) < 3:
            width, depth = int(rng.integers(14, 41)), int(rng.integers(low, high))
        last = (width, depth)
        for i in range(width):
            if x + i >= values.shape[1]:
                break
            bulge = 1 - ((i - width / 2) / (width / 2)) ** 2
            values[:top + int(round(depth * (1 - bulge))), x + i] = 0
        x += width

    return Image.fromarray(values, 'RGBA')


def rim_lit(image, colour, ring=2):
    # a painted rim of light round a whole piece taken back into it, and 1 px of `colour` laid
    # on its right and upper right edges only, where the sun from the right would catch it
    values = np.asarray(image).copy()
    solid = values[..., 3] > 0
    inner = ndimage.binary_erosion(solid, iterations=ring) if ring else solid
    ring_pixels = solid & ~inner
    if ring and inner.any():
        _, (near_y, near_x) = ndimage.distance_transform_edt(~inner, return_indices=True)
        values[ring_pixels, :3] = values[near_y[ring_pixels], near_x[ring_pixels], :3]
    right_open = solid & ~np.pad(solid, ((0, 0), (0, 1)))[:, 1:]
    upper_right_open = solid & ~np.pad(solid, ((1, 0), (0, 1)))[:-1, 1:]
    # a twig a pixel or two thick catches no rim: lit all along, it reads as a glowing crack
    thick = np.pad(solid, ((0, 0), (2, 0)))[:, :-2] & np.pad(solid, ((0, 0), (1, 0)))[:, :-1]
    values[(right_open | upper_right_open) & thick, :3] = colour

    return Image.fromarray(values, 'RGBA')


def rusted(image, rust=(176, 98, 46)):
    # bright red leaves fold to rust
    values = np.asarray(image).copy()
    red, green, blue = (values[..., i].astype(int) for i in range(3))
    leaf = (red > 140) & (green < 90) & (blue < 90) & (values[..., 3] > 0)
    values[leaf, :3] = rust

    return Image.fromarray(values, 'RGBA')


def faded_ends(image, columns, sides=('left', 'right')):
    # a layer's ends thin out in their cover over `columns` columns, every pixel kept (the review
    # asks for haze by colour, never by dropping pixels)
    values = array(image)
    xs = np.arange(values.shape[1], dtype=float)
    ramp = np.ones_like(xs)
    if 'left' in sides:
        ramp = np.minimum(ramp, xs / columns)
    if 'right' in sides:
        ramp = np.minimum(ramp, (values.shape[1] - 1 - xs) / columns)
    values[..., 3] *= np.clip(ramp, 0, 1)[None, :]

    return picture(values)
