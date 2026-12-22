"""The storm's wind on what hangs on the ferry and the near stage: each lamp and the tips of the
roofs' thatch fringes are cut out of their pictures and played as loops of a few frames, leaning
right with the wind and back, one pixel at a time; and each lamp's pool goes with it."""
import numpy as np
from PIL import Image

from pd_art import BACKDROPS

# what swings, in its picture: rows and columns, and the rows of the piece from which it leans a
# pixel further right
FERRY_LAMP = ((13, 30), (49, 58), (3, 10))
FERRY_FRINGE = ((26, 37), (66, 124), (3, 5, 7, 9))
STAGE_LAMP = ((25, 42), (73, 84), (4, 11))


def cut_out(pixels, box):
    """The piece, and the picture with a hole where it hung."""
    (top, foot), (left, right), _ = box
    piece = pixels[top:foot, left:right].copy()
    pixels[top:foot, left:right] = 0

    return piece


def leaning(piece, rows_from, by):
    """The piece with its rows from each of `rows_from` on one more pixel to the right, up to `by`."""
    out = np.zeros((piece.shape[0], piece.shape[1] + len(rows_from), 4), np.uint8)
    for row in range(piece.shape[0]):
        shift = sum(row >= start for start in rows_from[:by])
        out[row, shift:shift + piece.shape[1]] = piece[row]

    return out


def swung(pixels, box):
    """The picture with the piece taken out, and its frames: still, leaning, leaning more."""
    piece = cut_out(pixels, box)

    return [Image.fromarray(leaning(piece, box[2], by)) for by in range(len(box[2]) + 1)]


def pools():
    """The light under a lamp as it swings, two pixels either way of none."""
    pool = np.array(Image.open(BACKDROPS / 'fx/pool-lamp.png').convert('RGBA'))
    frames = []
    for by in range(3):
        out = np.zeros((pool.shape[0], pool.shape[1] + 4, 4), np.uint8)
        out[:, by * 2:by * 2 + pool.shape[1]] = pool
        frames.append(Image.fromarray(out))

    return {f'fx/canal-pool-{by}': frame for by, frame in enumerate(frames)}


# the near shelter's hem, on its own picture
SHELTER_FRINGE = ((11, 24), (0, 64), (3, 6, 9))


def shelter_swings(roof):
    """{name: frame} of the shelter's hem; the array `roof` loses it."""
    return {f'fx/canal-shelter-fringe-{index}': frame for index, frame in enumerate(swung(roof, SHELTER_FRINGE))}


def ferry_swings(ferry):
    """{name: frame} of the ferry's lamp and fringe; `ferry` loses both."""
    pixels = np.array(ferry)
    lamp = swung(pixels, FERRY_LAMP)
    fringe = swung(pixels, FERRY_FRINGE)
    ferry.paste(Image.fromarray(pixels))

    return {**{f'fx/canal-ferry-lamp-{index}': frame for index, frame in enumerate(lamp)},
            **{f'fx/canal-ferry-fringe-{index}': frame for index, frame in enumerate(fringe)}}


def ferry_hem(dusk):
    """{name: frame} of her fringe under the storm; `dusk` loses it, and her lamp, which burns as it did."""
    pixels = np.array(dusk)
    cut_out(pixels, FERRY_LAMP)
    fringe = swung(pixels, FERRY_FRINGE)
    dusk.paste(Image.fromarray(pixels))

    return {f'fx/canal-ferry-fringe-dusk-{index}': frame for index, frame in enumerate(fringe)}


def stage_swings(stage):
    pixels = np.array(stage)
    lamp = swung(pixels, STAGE_LAMP)
    stage.paste(Image.fromarray(pixels))

    return {f'fx/canal-stage-lamp-{index}': frame for index, frame in enumerate(lamp)}
