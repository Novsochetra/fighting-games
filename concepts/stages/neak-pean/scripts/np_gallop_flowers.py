"""The marigolds of the rope between the horse and the raft, and the basket of them the stranded throw
aboard: the flower heads of chatgpt/rework/g-flowers.png in the very basket the hat man holds over his head,
two sheet px to a world px."""
import numpy as np
from PIL import Image

from np_art import graded, pieces
from np_gallop_horse import LAKE, row
from np_gallop_own import REWORK, own_pixels
from np_settle import settled
from np_water_join import placed

HEADS = 22
CELL = 9
# a little less fire in the petals than in the painting, under this pale sky
LIGHT = {'multiply': (0.95, 0.92, 0.9), 'saturation': 0.86}
# the open flowers of the painting's first row, then its two wilted ones
OPEN, WILTED = (0, 1, 2, 4, 5, 7), (3, 6)
# the frame he holds it in, and from which column and row on
HOLDS, HELD_AT, REACH = 3 * 88, (28, 13), 34
# its first and last column row by row, clear of his hands
EDGES = [(13, 24), (10, 28), (8, 30), (6, 32), (5, 33), (4, 33), (4, 33), (4, 33), (4, 33), (5, 32), (6, 31),
         (8, 31), (9, 31), (10, 30), (10, 30), (11, 29), (12, 28), (13, 26), (15, 23)]
# from this row on his fingers were round it, so its line is closed again
GRIPPED, LINE = 7, (36, 31, 37, 255)
# its cell, where it lies in it, and its open top, over whose near rim no flower hangs
GIFT, LIES = 32, (-3, 7)
MOUTH, MOUTH_ROUND = (18.5, 5.5), (12, 4)
# where each head lies in it, and which it is
FILLED = [(9, 3, 0), (20, 3, 4), (14, 2, 2)]


def soft_edged(head):
    """The painter's black line is as wide as a whole px so small: it goes, the red petals stay."""
    pixels = np.asarray(head).copy()
    pixels[pixels[..., :3].max(axis=-1) < 90] = 0

    return Image.fromarray(pixels)


def heads():
    found = pieces(own_pixels(REWORK / 'g-flowers.png', HEADS, exact=True), gap=0, smallest=16, rows=True)
    row_of_heads = [graded(soft_edged(piece), **LIGHT) for piece in found if piece.width < 10][:8]

    return [row_of_heads[i] for i in (*OPEN, *WILTED)]


def celled(head):
    cell = Image.new('RGBA', (CELL, CELL))
    cell.alpha_composite(head, ((CELL - head.width) // 2, (CELL - head.height) // 2))

    return cell


def held():
    """The basket out of his hands."""
    left, top = HELD_AT
    frames = np.asarray(Image.open(LAKE / 'np-hat-man.png').convert('RGBA'))
    pixels = frames[top : top + len(EDGES), HOLDS + left : HOLDS + left + REACH].copy()
    for row, (first, last) in enumerate(EDGES):
        pixels[row, :first] = pixels[row, last + 1:] = 0
        if row >= GRIPPED:
            pixels[row, [first, last]] = LINE

    pixels[-1, EDGES[-1][0]:EDGES[-1][1] + 1] = LINE

    return pixels


def filled(empty, flowers):
    heap = Image.new('RGBA', (empty.shape[1], empty.shape[0]))
    for x, y, which in FILLED:
        heap.alpha_composite(flowers[which], (x, y))

    heads = np.asarray(heap)
    rows, columns = np.indices(empty.shape[:2])
    off = [(at - middle) / reach for at, middle, reach in zip((columns, rows), MOUTH, MOUTH_ROUND)]
    shown = (heads[..., 3] > 0) & (off[0] ** 2 + off[1] ** 2 < 1)

    return np.where(shown[..., None], heads, empty)


def basket(flowers):
    whole = Image.new('RGBA', (GIFT, GIFT))
    whole.alpha_composite(placed(Image.fromarray(filled(held(), flowers)), whole.size, LIES))

    return row([whole.rotate(-90 * i) for i in range(4)])


def main():
    flowers = heads()
    settled(row([celled(head) for head in flowers])).save(LAKE / 'np-marigolds.png', optimize=True)
    settled(basket(flowers)).save(LAKE / 'np-gift.png', optimize=True)


if __name__ == '__main__':
    main()
