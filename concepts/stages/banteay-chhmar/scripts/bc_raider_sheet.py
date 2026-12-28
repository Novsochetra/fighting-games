"""Frames made into a raider's sheet: a row per strip and a cell per frame, feet on (72, 92)."""
import numpy as np
from PIL import Image

from bc_pieces import labelled
from bc_raider_cut import CLEAR, painted, shrunk
from bc_raider_rig import ORIGIN, placed

SIZE = (160, 96)
FEET = (72, 92)


def turned(figure, degrees):
    """A painted pose turned round its own middle, before it is shrunk, so no pixel is smeared."""
    if not degrees:
        return figure
    rows, columns = np.nonzero(figure[..., 3])
    middle = ((columns.min() + columns.max()) / 2, (rows.min() + rows.max()) / 2)

    return np.asarray(Image.fromarray(figure).rotate(degrees, Image.NEAREST, center=middle))


def without_crumbs(grid, least=6):
    """No loose bits: a speck left by a neighbour's cut shrinks to a blot beside the figure."""
    labels, count = labelled(grid != CLEAR)
    out = grid.copy()
    for label in range(1, count + 1):
        if (labels == label).sum() < least:
            out[labels == label] = CLEAR

    return out


def shrunk_layer(canvas, inks, step, down=0, lifted=False):
    """A canvas shrunk onto a frame of its own, its feet on the frame's. A puppet's is cut at the
    floor; a painted body turned under it is `lifted` back onto it instead."""
    grid, (ahead, up) = shrunk(canvas, ORIGIN, step, inks)
    grid = without_crumbs(grid)
    out = Image.new('RGBA', SIZE)
    if grid.max() < 0:
        return out, (0, 0)
    low = np.nonzero((grid >= 0).any(1))[0].max() + 1 - up if lifted else 0
    if not lifted:
        grid[up:] = CLEAR
    picture = painted(grid, inks)
    left, top = FEET[0] - ahead - 1, FEET[1] - up - 1 + down - max(low, 0)
    box = picture.getbbox()
    if left + box[0] < 0 or top + box[1] < 0 or left + box[2] > SIZE[0] or top + box[3] > SIZE[1]:
        raise SystemExit(f'does not fit: {(left, top)} {box}')
    out.alpha_composite(picture.crop(box), (left + box[0], top + box[1]))

    return out, box


def layers_of(shot):
    """A shot is a frame of the puppet, as layers, or ('painted', (pixels, origin), turn, down)."""
    if not isinstance(shot, tuple):
        return shot, 0
    _, (pixels, origin), turn, *down = shot
    canvas = np.asarray(placed(turned(pixels, turn), origin))

    return [canvas], down[0] if down else 0


def cell(shot, inks, step):
    layers, down = layers_of(shot)
    out = Image.new('RGBA', SIZE)
    for layer in layers:
        if layer.shape[:2] == (SIZE[1], SIZE[0]):
            out.alpha_composite(Image.fromarray(layer))
        else:
            out.alpha_composite(shrunk_layer(layer, inks, step, down, isinstance(shot, tuple))[0])

    return out


def indexed(picture, inks):
    """An indexed PNG, its first colour clear, as the packer keeps them. Every colour drawn outside
    the inks is added after them."""
    pixels = np.asarray(picture)
    solid = pixels[..., 3] > 0
    colours = [tuple(int(part) for part in colour) for colour in inks.colours]
    for extra in sorted({tuple(int(channel) for channel in pixel) for pixel in pixels[solid][:, :3]}):
        if extra not in colours:
            colours.append(extra)
    out = np.zeros(solid.shape, np.uint8)
    for place, colour in enumerate(colours, start=1):
        out[solid & (pixels[..., :3] == colour).all(-1)] = place
    image = Image.fromarray(out, 'P')
    palette = [0, 0, 0, *(part for colour in colours for part in colour)]
    image.putpalette(palette + [0] * (768 - len(palette)))

    return image, len(colours)


def sheet_of(name, rows, inks, step):
    across = max(len(shots) for shots in rows.values())
    out = Image.new('RGBA', (SIZE[0] * across, SIZE[1] * len(rows)))
    for row, (key, shots) in enumerate(rows.items()):
        for column, shot in enumerate(shots):
            try:
                drawn = cell(shot, inks, step)
            except SystemExit as fault:
                raise SystemExit(f'{name} {key} {column}: {fault}') from None
            out.paste(drawn, (column * SIZE[0], row * SIZE[1]))
    image, colours = indexed(out, inks)
    print(name, ', '.join(f'{key} {len(shots)}' for key, shots in rows.items()), f'({colours} colours)')

    return image
