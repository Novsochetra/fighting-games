"""The Gate Stairs terraces' body: grey sandstone in the evening light rather than navy, and no
two neighbours the same (build spec 3.1 and the C4 review).

Course 2 has four blocks (plain, a hairline crack, a chipped corner, one a shade lighter) and the
deep rows eight (those four again in the deeper grey, and two with a pale sand stain running down
from a joint). The pieces laid on the body by hand are cut here too: a buttress every eight
blocks, carved rosette and lotus blocks, the brazier niches with their flame, roots hanging from
the joints, dry tufts, and the sand drifted at the foot of a flight.
"""
import numpy as np
from PIL import Image

import kit_paint as paint
from kit_cells import BLOCK
from pv_cut import array, despeckled, fold, picture, resized, rim_lit, sheet_pieces, trimmed
from ramps import rgb, toward_ramps

FACE, LIGHT, JOINT = '#454a5a', '#5a6070', '#1f2536'
DEEP_FACE, DEEP_LIGHT = '#2e3446', '#3e4456'
SAND = np.array((181, 132, 80), dtype=float)
RIM = (242, 160, 60)


def chipped(cell, corner):
    # a corner knocked off: three rows of it gone to the joint's shade
    values = array(cell)
    joint = np.array(rgb(JOINT), dtype=float)
    for i in range(4):
        width = 4 - i
        rows = slice(i, i + 1) if corner == 'top' else slice(BLOCK - 2 - i, BLOCK - 1 - i)
        values[rows, BLOCK - 1 - width:BLOCK - 1, :3] = joint * 0.6 + values[rows, BLOCK - 1 - width:BLOCK - 1, :3] * 0.4

    return picture(values)


def lighter(cell, share=0.12):
    values = array(cell)
    values[..., :3] += (255 - values[..., :3]) * share

    return picture(values)


def stained(cell, x, seed):
    # pale sand washed down from the joint above, narrowing as it runs
    rng = np.random.default_rng(seed)
    values = array(cell)
    for y in range(BLOCK - 1):
        strength = 0.45 * (1 - y / BLOCK)
        for dx in range(max(1, 3 - y // 5)):
            column = min(BLOCK - 2, x + dx)
            values[y, column, :3] = values[y, column, :3] * (1 - strength) + SAND * strength
        x += int(rng.integers(-1, 2)) if y % 4 == 3 else 0

    return picture(values)


def course_two():
    plain = paint.block_cell(FACE, LIGHT, JOINT, 1)
    cracked = paint.block_cell(FACE, LIGHT, JOINT, 2, crack=True)

    return [plain, cracked, chipped(paint.block_cell(FACE, LIGHT, JOINT, 3), 'top'), lighter(paint.block_cell(FACE, LIGHT, JOINT, 4))]


def deep_rows():
    # five plain, one chipped, one lighter, one stained: the mark is the exception (review S2)
    block = lambda seed, crack=False: paint.block_cell(DEEP_FACE, DEEP_LIGHT, JOINT, seed, crack=crack)

    return [
        block(21), block(22), block(23), block(24), block(25),
        chipped(block(26), 'bottom'), lighter(block(27), 0.08), stained(block(28), 9, 28),
    ]


def finished(image, colours=32, rim=False):
    image = rim_lit(image, RIM, ring=0) if rim else image

    return toward_ramps(fold(despeckled(image, 3), colours), 0.15)


def cut(sheet, index, width=None, height=None):
    piece = sheet_pieces(sheet)[index][1]
    scale = width / piece.width if width else height / piece.height

    return trimmed(resized(piece, scale))


def buttress(height=200):
    # one block wide, a shade lighter than the wall, with two columns of slate shadow on its left
    out = Image.new('RGBA', (BLOCK + 2, height))
    for y in range(0, height, BLOCK):
        block = lighter(paint.block_cell(FACE, LIGHT, JOINT, 40 + y), 0.1)
        out.paste(block, (2, y))
    values = array(out)
    values[:, :2, :3] = rgb('#1c2333')
    values[:, :2, 3] = 150

    return picture(values)


def sand_drift(width=40, tall=6):
    # a low wedge of pale sand banked at the foot of a flight, its top edge ragged
    rng = np.random.default_rng(5)
    values = np.zeros((tall, width, 4))
    for x in range(width):
        top = int(round(tall * (1 - np.sin(np.pi * x / width) ** 0.7))) + int(rng.integers(0, 2))
        values[min(top, tall - 1):, x, :3] = SAND * (0.9 + 0.1 * rng.random())
        values[min(top, tall - 1):, x, 3] = 255
        values[min(top, tall - 1), x, :3] = np.minimum(SAND * 1.25, 255)

    return picture(values)


def swaying(tree, frames=3, fork=0.55):
    # a tree's crown sheared 0, 1, 2 px to the right from its fork up, so the canopy sways as one
    values = np.asarray(tree)
    height, width = values.shape[:2]
    out = []
    for step in range(frames):
        frame = np.zeros((height, width + frames, 4), np.uint8)
        for row in range(height):
            lean = round(step * max(0, (fork * height - row) / (fork * height)))
            frame[row, lean:lean + width] = values[row]
        out.append(Image.fromarray(frame, 'RGBA'))

    return out


def pieces():
    import pieces as set_pieces

    tree = set_pieces.pieces()['rim-frangipani']
    return {
        **{f'rim-frangipani-{i}': frame for i, frame in enumerate(swaying(tree))},
        **{f'stairs-buttress-{tall}': finished(buttress(tall)) for tall in (48, 56, 64, 72, 80)},
        'stairs-rosette': finished(cut('pv-tile-blocks-carved', 2, width=16)),
        'stairs-lotus': finished(cut('pv-tile-blocks-carved', 4, width=16)),
        'stairs-niche': finished(cut('pv-tile-braziers', 1, width=24)),
        'stairs-roots': finished(cut('pv-tile-shrubs', 2, height=14)),
        'stairs-tuft': finished(cut('pv-tile-shrubs', 1, height=12), rim=True),
        'stairs-drift': finished(sand_drift()),
    }
