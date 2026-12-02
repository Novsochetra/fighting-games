"""Cutting tools for the Phnom Kulen paintings, shared by export_game.py: key Krea's off-magenta,
scale with hard edges, fold to a palette, haze toward the dawn air, lay pieces on a strip and check
that no piece is sliced by an edge.
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / 'tools'))
from painting_layers import KEY, KEY_CLEAR, KEY_SOLID  # noqa: E402

HEIGHT = 216
HAZE = (207, 216, 168)


def array(image):
    return np.asarray(image, dtype=np.float64)


def picture(values, mode='RGBA'):
    return Image.fromarray(np.clip(np.rint(values), 0, 255).astype(np.uint8), mode)


# Krea paints the flat ground anywhere from true magenta to a dusky pink near (190, 67, 156); the
# reds it paints on purpose here (lychees, banners, the rag) have far less blue in them
def pure(image):
    rgb = array(image.convert('RGB'))
    red, green, blue = rgb[..., 0], rgb[..., 1], rgb[..., 2]
    pink = (red > 150) & (blue > 100) & (green < 100) & (red - green > 90) & (blue - green > 50)
    rgb[pink] = KEY

    return picture(rgb, 'RGB')


def unmixed(image):
    rgb = array(pure(image))
    spread = np.minimum(rgb[..., 0], rgb[..., 2]) - rgb[..., 1]
    share = np.clip((KEY_CLEAR - spread) / (KEY_CLEAR - KEY_SOLID), 0, 1)
    safe = np.maximum(share, 1e-6)[..., None]
    paint = np.clip((rgb - (1 - share[..., None]) * np.array(KEY)) / safe, 0, 255)
    alpha = np.where(share <= 0.05, 0, share * 255)

    return picture(np.dstack([paint, alpha]))


def hard(image):
    values = array(image)
    solid = values[..., 3] >= 128
    red, green, blue = values[..., 0], values[..., 1], values[..., 2]
    # what is left of the pink in a thin leaf's edge turns warm, as painting_layers.key does
    spill = (np.minimum(red, blue) - green) > 20
    values[spill, 0] = np.minimum(red[spill], np.rint(green[spill] * 1.6))
    values[spill, 2] = np.minimum(blue[spill], np.rint(green[spill] * 0.6))
    values[..., 3] = np.where(solid, 255, 0)
    values[~solid] = 0

    return picture(values)


def resized(image, scale=None, size=None):
    size = size or (max(1, round(image.width * scale)), max(1, round(image.height * scale)))

    return hard(image.convert('RGBa').resize(size, Image.Resampling.LANCZOS).convert('RGBA'))


def keyed_band(painting, box, scale):
    return resized(unmixed(painting.crop(box)), scale)


def parts(image):
    alpha = np.asarray(image.getchannel('A')) > 0
    labels, _ = ndimage.label(alpha, structure=np.ones((3, 3)))

    return labels, ndimage.find_objects(labels)


def main_part(image):
    # the biggest solid part and the specks inside its box: what a neighbour left in a cut box goes
    labels, boxes = parts(image)
    sizes = ndimage.sum(labels > 0, labels, range(1, len(boxes) + 1))
    biggest = int(np.argmax(sizes))
    rows, cols = boxes[biggest]
    keep = [biggest + 1] + [
        i + 1
        for i, (part_rows, part_cols) in enumerate(boxes)
        if sizes[i] < 0.02 * sizes[biggest]
        and rows.start <= part_rows.start and part_rows.stop <= rows.stop
        and cols.start <= part_cols.start and part_cols.stop <= cols.stop
    ]
    values = np.asarray(image).copy()
    values[~np.isin(labels, keep)] = 0

    return Image.fromarray(values, 'RGBA')


def cut(painting, box, scale, drop=(), main=False):
    # one piece of a sheet: keyed, the rectangles in `drop` (painting pixels) cleared first, scaled
    # with hard edges and trimmed to its paint
    keyed = unmixed(painting.crop(box))
    values = np.asarray(keyed).copy()
    for x0, y0, x1, y1 in drop:
        values[max(0, y0 - box[1]):max(0, y1 - box[1]), max(0, x0 - box[0]):max(0, x1 - box[0])] = 0

    piece = resized(Image.fromarray(values, 'RGBA'), scale)
    piece = main_part(piece) if main else piece

    return trimmed(piece)


def trimmed(image):
    box = image.getchannel('A').getbbox()

    return image.crop(box) if box else image


# the octree keeps a small bright patch (the falls' blue) that median cut melts into its neighbours
def fold(image, colours, method=Image.Quantize.FASTOCTREE):
    values = np.asarray(image.convert('RGBA')).copy()
    opaque = values[..., 3] > 0
    row = Image.fromarray(values[opaque][None, :, :3])
    flat = row.quantize(colors=colours, method=method, dither=Image.Dither.NONE)
    values[opaque, :3] = np.asarray(flat.convert('RGB'))[0]

    return Image.fromarray(values, 'RGBA')


def colour_count(image):
    values = np.asarray(image.convert('RGBA'))

    return len(np.unique(values[values[..., 3] > 0][:, :3], axis=0))


def hazed(image, amount, colour=HAZE, ground=0.0, from_row=100, to_row=190, top=0):
    # the whole layer leans toward the air, and more from `from_row` down (the ground haze), so
    # the near-black hero never stands against a dark mass; `top` is the layer row of row 0
    values = array(image.convert('RGBA'))
    rows = np.arange(values.shape[0])[:, None] + top
    share = amount + ground * np.clip((rows - from_row) / (to_row - from_row), 0, 1)
    values[..., :3] += (np.array(colour) - values[..., :3]) * share[..., None]

    return picture(values)


def lit(image, factor):
    values = array(image.convert('RGBA'))
    values[..., :3] *= np.array(factor)

    return picture(values)


def mirrored_end(piece, side, from_row, columns):
    # a piece whose end the painting's edge sliced: the rows from `from_row` down get the other
    # end's last `columns` columns, mirrored, on a canvas widened to hold them
    width, height = piece.size
    out = Image.new('RGBA', (width + columns, height))
    out.alpha_composite(piece, (columns if side == 'left' else 0, 0))

    source = piece.crop((width - columns, from_row, width, height) if side == 'left' else (0, from_row, columns, height))
    end = source.transpose(Image.Transpose.FLIP_LEFT_RIGHT)

    clear = Image.new('RGBA', end.size)
    x = 0 if side == 'left' else width
    out.paste(clear, (x, from_row))
    out.alpha_composite(end, (x, from_row))

    return trimmed(out)


def tapered(piece, rows):
    # a liana cut short ends in a point instead of a straight cut
    values = np.asarray(piece).copy()
    height, width = values.shape[:2]
    for i in range(rows):
        y = height - rows + i
        keep = width * (1 - (i + 1) / (rows + 1)) / 2
        middle = width / 2
        left, right = int(round(middle - keep)), int(round(middle + keep))
        values[y, :left] = 0
        values[y, right:] = 0

    return trimmed(Image.fromarray(values, 'RGBA'))


def settled(image):
    # loose shards fall to the bottom row, each where it lay sideways, as a pile on the ground
    labels, boxes = parts(image)
    values = np.asarray(image)
    out = np.zeros_like(values)
    for i, (rows, _) in enumerate(boxes):
        drop = image.height - rows.stop
        ys, xs = np.nonzero(labels == i + 1)
        out[ys + drop, xs] = values[ys, xs]

    return Image.fromarray(out, 'RGBA')


def strip(width, items, height=HEIGHT):
    # items are (piece, left, base_row): each piece's lowest row stands on base_row
    out = Image.new('RGBA', (width, height))
    for piece, left, base in items:
        out.alpha_composite(piece, (left, base + 1 - piece.height))

    return out


def frames(pieces, width, height):
    # one row of frames, each piece centred in its frame and standing on its last row
    out = Image.new('RGBA', (width * len(pieces), height))
    for i, piece in enumerate(pieces):
        if piece.width > width or piece.height > height:
            raise ValueError(f'frame {i} is {piece.size}, more than {width}x{height}')
        out.alpha_composite(piece, (i * width + (width - piece.width) // 2, height - piece.height))

    return out


def sliced_edges(image, allow=()):
    # every solid part whose box touches a side of the canvas, with the sides it touches, leaving
    # out specks and the sides named in `allow` (a front piece's foot runs on below the screen)
    _, boxes = parts(image)
    found = []
    for rows, cols in boxes:
        touching = {
            'left': cols.start == 0,
            'right': cols.stop == image.width,
            'top': rows.start == 0,
            'bottom': rows.stop == image.height,
        }
        sides = [side for side, touches in touching.items() if touches and side not in allow]
        if sides and (rows.stop - rows.start) * (cols.stop - cols.start) > 12:
            found.append(((cols.start, rows.start, cols.stop, rows.stop), sides))

    return found


def without_edge_specks(image, largest=120, speck=24):
    # a scrap of a neighbour that a tile's cut leaves on its left or right edge, and loose specks
    labels, boxes = parts(image)
    values = np.asarray(image).copy()
    for i, (rows, cols) in enumerate(boxes):
        size = (labels[rows, cols] == i + 1).sum()
        edge = cols.start == 0 or cols.stop == image.width
        if size < speck or (size < largest and edge):
            values[labels == i + 1] = 0

    return Image.fromarray(values, 'RGBA')


def seam_cost(values, left, right):
    left_column, right_column = values[:, left], values[:, right]
    alpha = (left_column[:, 3] > 0) != (right_column[:, 3] > 0)
    colour = ((left_column[:, :3] - right_column[:, :3]) ** 2).sum(axis=1)

    return alpha.sum() * 30000 + colour[~alpha].sum()


def best_period(image, lefts, rights, min_width=1):
    # the two columns whose rows match best, so the strip between them tiles
    values = array(image)
    pairs = [(left, right) for left in lefts for right in rights if right - left >= min_width]

    return min(pairs, key=lambda pair: seam_cost(values, *pair) + 0.5 * seam_cost(values, pair[0] - 1, pair[1] - 1))


# a treetop crown's width, and how much lower each crown stands than the one before it
CROWN_WIDTH = 14
CROWN_DROP = 12
# an ordered dither: a 4 x 4 cell keeps fewer of its pixels the lower the threshold
BAYER = np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]) / 16


def dissolved_ends(image, columns, sides=('left', 'right'), from_row=0):
    # a layer's end thins out over `columns` columns in an ordered dither, so it never stops on a
    # straight line where the road leaves its zone and the next zone's scene takes over
    values = np.asarray(image).copy()
    height, width = values.shape[:2]
    ys, xs = np.indices((height, width))

    distance = np.full((height, width), float(columns))
    if 'left' in sides:
        distance = np.minimum(distance, xs)
    if 'right' in sides:
        distance = np.minimum(distance, width - 1 - xs)

    gone = (BAYER[ys % 4, xs % 4] >= distance / columns) & (ys >= from_row)
    values[gone, 3] = 0

    return Image.fromarray(values, 'RGBA')


def stepped_end(piece, side, depth=None):
    # a band of treetops comes down at one end in a run of rounded crowns, each a step lower than
    # the last, over `depth` rows (to its foot when None), instead of stopping on a straight edge
    values = np.asarray(piece).copy()
    height, width = values.shape[:2]
    top = int(np.argmax((values[..., 3] > 0).any(axis=1)))
    depth = height - top if depth is None else depth
    crowns = int(np.ceil(depth / CROWN_DROP))

    for distance in range(crowns * CROWN_WIDTH):
        x = distance if side == 'left' else width - 1 - distance
        step = crowns - distance // CROWN_WIDTH
        middle = abs((distance % CROWN_WIDTH) / CROWN_WIDTH - 0.5) * 2
        ceiling = top + step * CROWN_DROP + 6 * middle ** 2
        values[:int(min(ceiling, height)), x] = 0

    return Image.fromarray(values, 'RGBA')


def hemmed(image, rows):
    # the first `rows` rows repeat the next ones upside down, so a layer drawn that much higher
    # than its paint shows paint, not sky, when a screen shake drops it
    values = np.asarray(image).copy()
    values[:rows] = values[rows:2 * rows][::-1]

    return Image.fromarray(values, 'RGBA')

