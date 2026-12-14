"""The pieces of a block sheet (`kk-tile-<kit>-blocks`), found, told apart and scaled to world
size: the block, the frame, the bar, the single block, the lip strip and the fringe strip.
"""
from pathlib import Path

import numpy as np
from PIL import Image

from kit_cells import BLOCK
from kk_blocks_cells import grid, scaled
from kk_cut import PAINTINGS, array, fold, picture, sheet_pieces, unmixed

# one palette for the whole sheet, folded before anything is cut, so every cell shares it
COLOURS = 24
FRAME_SIZES = (48, 64, 80, 96)
# a block sheet lays its pieces a few pixels apart: the strips' wider join welds them into one
SHEET_JOIN = 3


def sheet(path_or_name):
    path = Path(path_or_name)
    if not path.exists():
        path = PAINTINGS / f'{path_or_name}_00001_.png'

    return unmixed(Image.open(path).convert('RGB'))


def palette_of(image):
    values = array(image)

    return np.unique(values[values[..., 3] > 0][:, :3], axis=0)


# a twin sheet folded on its own would bring its own 24 colours; moved onto the first sheet's, the
# variants it gives sit in the same kit
def shared_palette(image, palette=None):
    folded = fold(image, COLOURS)
    if palette is None:
        return folded, palette_of(folded)

    values = array(folded)
    solid = values[..., 3] > 0
    nearest = ((values[solid][:, None, :3] - palette[None]) ** 2).sum(axis=2).argmin(axis=1)
    values[solid, :3] = palette[nearest]

    return picture(values), palette


def has_hole(image):
    alpha = np.asarray(image.getchannel('A')) > 0
    height, width = alpha.shape

    return alpha[height * 2 // 5:height * 3 // 5, width * 2 // 5:width * 3 // 5].mean() < 0.3


def by_shape(found):
    squares = [piece for piece in found if 0.7 < piece.width / piece.height < 1.4]
    bars = [piece for piece in found if 2.2 < piece.width / piece.height < 4.5]
    strips = [piece for piece in found if piece.width / piece.height >= 4.5]

    return sorted(squares, key=lambda piece: piece.width * piece.height, reverse=True), bars, strips


def sorted_pieces(image):
    squares, bars, strips = by_shape([piece for _, piece in sheet_pieces(None, source=image, join=SHEET_JOIN)])

    # the painter draws the bar longer than asked, five to ten blocks, but it stays the shortest strip
    if not bars and len(strips) > 2:
        bars = [min(strips, key=lambda piece: piece.width)]
        strips = [piece for piece in strips if piece is not bars[0]]

    holed = [piece for piece in squares[:2] if has_hole(piece)]
    if len(squares) < 2 or len(holed) != 1 or not bars or len(strips) < 2:
        raise ValueError(
            f'a block sheet needs a block, a frame, a bar and two strips: found {len(squares)} squares '
            f'({len(holed)} with a hole), {len(bars)} bars, {len(strips)} strips'
        )

    frame = holed[0]
    block = next(piece for piece in squares[:2] if piece is not frame)

    # the single is the biggest piece left: a loose pebble off a strip is smaller
    return {
        'block': block, 'frame': frame, 'bar': max(bars, key=lambda piece: piece.width),
        'single': squares[2] if len(squares) > 2 else None, 'lip': strips[0], 'fringe': strips[1],
    }


def wall_share(frame):
    alpha = np.asarray(frame.getchannel('A')) > 0
    row = alpha[alpha.shape[0] // 2]

    return int(np.argmin(row[: len(row) // 2])) / len(row)


# the frame's wall must land on a 16 w line for its inside corners to be whole cells
def frame_size(frame):
    wall = wall_share(frame)

    fits = [(abs(wall * size - BLOCK * thick), size, thick) for size in FRAME_SIZES for thick in (1, 2)]
    _, size, thick = min(fits)

    return size, thick


def frame_runs(frame, wall):
    rows, last = grid(frame), frame.width // BLOCK - 1
    middle = range(1, last)
    floor = last - wall + 1

    return {
        'top': [rows[0][i] for i in middle], 'bottom': [rows[last][i] for i in middle],
        'left': [rows[i][0] for i in middle], 'right': [rows[i][last] for i in middle],
        'innerL': rows[floor][wall], 'innerR': rows[floor][last - wall],
    }


def strip_cells(strip):
    width = max(BLOCK * 2, round(strip.width * BLOCK / strip.height))

    return grid(scaled(strip, (width, BLOCK)))[0]


# squeezed whole into three blocks, a long bar's rounded ends would come out stretched thin
def bar_cells(bar):
    count = max(3, round(bar.width / bar.height))
    cells = grid(scaled(bar, (count * BLOCK, BLOCK)))[0]

    ends_and_middle = Image.new('RGBA', (3 * BLOCK, BLOCK))
    for i, cell in enumerate((cells[0], cells[count // 2], cells[-1])):
        ends_and_middle.paste(cell, (i * BLOCK, 0))

    return ends_and_middle


def parts_of(path_or_name, palette=None):
    image, palette = shared_palette(sheet(path_or_name), palette)
    found = sorted_pieces(image)
    size, wall = frame_size(found['frame'])
    single = found['single']

    return {
        'block': grid(scaled(found['block'], (3 * BLOCK, 3 * BLOCK))),
        'frame': frame_runs(scaled(found['frame'], (size, size)), wall),
        'bar': bar_cells(found['bar']),
        'single': scaled(single, (BLOCK, BLOCK)) if single else None,
        'lip': strip_cells(found['lip']),
        'fringe': strip_cells(found['fringe']),
    }, palette
