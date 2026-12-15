"""What every Banteay Srei cut is finished with, on top of `bs_cut.py`: a palette fold that keeps
small bright patches, the zone's air laid over far things, a rim of the zone's sun on right edges,
contact shadows, layers laid on a 216-row strip, and contact sheets to look at.

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 <script>
"""
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage

import bs_paths  # noqa: F401  (puts the older missions' scripts on the path)
from bs_cut import (  # noqa: F401
    OUT, array, filled_holes, guard, hard, keyed, painting, picture, pieces, resized, save, trimmed,
)

HEIGHT = 216
ROAD = 184
NOTES = Path(__file__).resolve().parents[1] / 'notes'
SHADOW = (40, 22, 26)

# each zone's air (its far haze), its sun (the rim on right edges) and its shade (left sides),
# as plan.md's "Mood and light" says them
AIR = {
    'moat': {'haze': (64, 104, 112), 'sun': (255, 176, 110), 'shade': (22, 52, 64)},
    'wall': {'haze': (214, 120, 84), 'sun': (255, 190, 120), 'shade': (40, 52, 70)},
    'burn': {'haze': (150, 74, 46), 'sun': (255, 150, 70), 'shade': (40, 34, 40)},
    'terrace': {'haze': (232, 190, 130), 'sun': (255, 226, 150), 'shade': (34, 70, 84)},
    'court': {'haze': (228, 150, 96), 'sun': (255, 232, 170), 'shade': (36, 58, 76)},
}


def fold(image, colours=48):
    values = np.asarray(image.convert('RGBA')).copy()
    opaque = values[..., 3] > 0
    if opaque.sum() == 0:
        return image.convert('RGBA')

    row = Image.fromarray(values[opaque][None, :, :3])
    flat = row.quantize(colors=colours, method=Image.Quantize.FASTOCTREE, dither=Image.Dither.NONE)
    values[opaque, :3] = np.asarray(flat.convert('RGB'))[0]

    return Image.fromarray(values, 'RGBA')


def toward(image, colour, share, rows=None):
    # every opaque pixel moved `share` of the way to `colour`; `rows` (from, to, extra) adds more
    # toward the foot, the ground haze that keeps the hero off dark masses
    values = array(image.convert('RGBA'))
    amount = np.full(values.shape[:2], float(share))
    if rows:
        start, end, extra = rows
        ys = np.arange(values.shape[0])[:, None]
        amount = amount + extra * np.clip((ys - start) / max(1, end - start), 0, 1)

    solid = values[..., 3] > 0
    values[..., :3] += (np.array(colour) - values[..., :3]) * (amount * solid)[..., None]

    return picture(values)


def graded(image, multiply=(255, 255, 255), lift=0.0, saturation=1.0):
    values = array(image.convert('RGBA'))
    values[..., :3] *= np.array(multiply) / 255
    grey = values[..., :3].mean(axis=2, keepdims=True)
    values[..., :3] = grey + (values[..., :3] - grey) * saturation
    values[..., :3] += (255 - values[..., :3]) * lift

    return picture(values)


def rimmed(image, colour, width=1, strength=0.55, side='right'):
    # the sun's edge on each piece's right side (or top-right), where the plan's light falls
    values = array(image.convert('RGBA'))
    solid = values[..., 3] > 0
    step = 1 if side == 'right' else -1
    edge = solid & ~np.roll(solid, -step, axis=1)
    for extra in range(1, width):
        edge |= solid & ~np.roll(solid, -step * (extra + 1), axis=1)

    top = solid & ~np.roll(solid, 1, axis=0)
    lit = edge | (top & np.roll(edge, 1, axis=0))
    values[lit, :3] += (np.array(colour) - values[lit, :3]) * strength

    return picture(values)


def sheet_piece(name, index, height=None, scale=None, join=6, box=None):
    # one piece of a keyed sheet, at a height in world px (or a scale)
    found = pieces(keyed(name, box=box), join=join)[index][1]
    scale = scale or height / found.height

    return trimmed(resized(found, scale))


def shadowed(image, width=None, depth=4, alpha=150, colour=SHADOW):
    # a soft dark ellipse under the piece's foot, so it stands on the ground and never floats:
    # the picture grows `depth` rows, the shadow lies under the last painted rows
    width = width or image.width
    out = Image.new('RGBA', (max(image.width, width), image.height + depth))
    shade = Image.new('L', out.size, 0)
    draw = ImageDraw.Draw(shade)
    middle = out.width / 2
    for i, share in enumerate((1.0, 0.75, 0.5)):
        half = width / 2 * (1.08 - 0.14 * i)
        draw.ellipse((middle - half, image.height - depth + i, middle + half, image.height + depth - i), fill=int(alpha * share))

    layer = Image.new('RGBA', out.size, colour + (0,))
    layer.putalpha(shade.point(lambda value: value))
    out.alpha_composite(dithered_alpha(layer))
    out.alpha_composite(image, ((out.width - image.width) // 2, 0))

    return out


BAYER = np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]) / 16 + 1 / 32


def dithered_alpha(image, levels=(0, 90, 150, 210)):
    # soft cover stepped to a few levels and ordered-dithered between them: no smooth blur
    values = array(image.convert('RGBA'))
    cover = values[..., 3] / 255
    height, width = cover.shape
    threshold = BAYER[np.arange(height)[:, None] % 4, np.arange(width)[None, :] % 4]
    steps = np.array(levels) / 255
    index = np.clip(np.searchsorted(steps, cover, side='right') - 1, 0, len(steps) - 1)
    low = steps[index]
    high = steps[np.minimum(index + 1, len(steps) - 1)]
    between = np.where(high > low, (cover - low) / np.maximum(high - low, 1e-6), 0)
    values[..., 3] = np.where(threshold < between, high, low) * 255

    return picture(values)


def laid(width, items, height=HEIGHT):
    # pieces on a clear strip: (image, x, foot row) each, the foot row where its last row sits
    out = Image.new('RGBA', (width, height))
    for image, x, foot in items:
        out.alpha_composite(image, (int(x), int(foot - image.height)))

    return out


def tall(image, height):
    return resized(image, height / image.height)


def wide(image, width):
    return resized(image, width / image.width)


def black_fx(name, box=None, scale=1.0, gain=1.0, floor=10):
    # an effect painted on flat black, kept as it is for the game's additive drawing: black is
    # clear, every other pixel opaque at its own colour (`lighter` adds it)
    image = painting(name)
    if box:
        image = image.crop(box)

    if scale != 1:
        size = (max(1, round(image.width * scale)), max(1, round(image.height * scale)))
        image = image.resize(size, Image.Resampling.LANCZOS)

    values = array(image)
    values = np.clip(values * gain, 0, 255)
    alpha = np.where(values.max(axis=2) > floor, 255, 0)

    return trimmed(picture(np.dstack([values, alpha])))


def on_ground(image, colour=(32, 52, 58), scale=3):
    back = Image.new('RGBA', image.size, colour + (255,))
    back.alpha_composite(image.convert('RGBA'))

    return back.convert('RGB').resize((image.width * scale, image.height * scale), Image.Resampling.NEAREST)


def contact(images, path, scale=3, colour=(32, 52, 58), columns=6):
    # a labelled sheet of cuts at `scale`, to look at
    tiles = [(name, on_ground(image, colour, scale)) for name, image in images]
    cell_w = max(tile.width for _, tile in tiles) + 8
    rows = [tiles[i:i + columns] for i in range(0, len(tiles), columns)]
    heights = [max(tile.height for _, tile in row) + 16 for row in rows]
    sheet = Image.new('RGB', (cell_w * min(columns, len(tiles)), sum(heights)), (16, 16, 18))
    draw = ImageDraw.Draw(sheet)
    y = 0
    for row, height in zip(rows, heights):
        for i, (name, tile) in enumerate(row):
            sheet.paste(tile, (i * cell_w, y + 14))
            draw.text((i * cell_w + 2, y + 2), f'{name} {tile.width // scale}x{tile.height // scale}', fill=(230, 230, 230))
        y += height

    NOTES.mkdir(parents=True, exist_ok=True)
    sheet.save(NOTES / path)


def solid_rows(image):
    alpha = np.asarray(image.getchannel('A')) > 0

    return np.nonzero(alpha.any(axis=1))[0]


def despeck(image, smallest=6):
    values = np.asarray(image.convert('RGBA')).copy()
    labels, count = ndimage.label(values[..., 3] > 0, structure=np.ones((3, 3)))
    if count:
        sizes = ndimage.sum(labels > 0, labels, range(1, count + 1))
        small = np.isin(labels, [i + 1 for i, size in enumerate(sizes) if size < smallest])
        values[small] = 0

    return Image.fromarray(values, 'RGBA')
