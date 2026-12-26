"""What goes by behind the Gallop's raft. One px to a world px, so far from it: old drowned trees of
chatgpt/dead-trees.png and of the painting `np-cause-mid`, and what is left of the old causeway before the island, low heaps of broken
blocks from chatgpt/rework/c-banks.png. Two px to a world px: the cattails and the drowned branch of
chatgpt/rework/g-front.png. Each has the morning's light and the lake's air on it, so who
fights before it is read first. Writes `dress/pale-<name>.png` (data/gallop-fields.js), and the few
dark plants that whip past before the raft, `dress/front-<name>.png` (data/gallop-fronts.js)."""
from PIL import Image

import np_gallop_wood as wood
from np_art import BACKDROPS, graded, pieces, trimmed
from np_gallop_own import REWORK, aired, own_pixels, without_pink
from np_gallop_setting import morning
from np_planes import firmed_up

DRESS = BACKDROPS / 'dress'
AIR = 0.26
BANKS, BANK_PIXEL = REWORK / 'c-banks.png', 8.05
# the painter's honey stone, in the dull grey-brown of the lake's old wood
STONE = {'multiply': (0.72, 0.71, 0.66), 'saturation': 0.5}


def banks():
    """The sheet's low heaps and loose blocks, row by row."""
    return pieces(without_pink(own_pixels(BANKS, BANK_PIXEL)), gap=2, smallest=60, rows=True)


def passing():
    fork, nest = wood.trees(1)[4], wood.ruins()[0]
    heap = banks()[2]
    cattails, branch, _ = wood.near_things()

    return {
        'dead-tree-nest': aired(morning(nest, 0.7), 0.2),
        'dead-fork': aired(morning(fork, 0.8), AIR),
        'old-blocks': aired(graded(heap, **STONE), AIR),
        'cattails': aired(graded(cattails, (0.9, 0.86, 0.8), 0.6), AIR),
        # it leans the other way than the one before the raft
        'branch': aired(graded(branch.transpose(Image.FLIP_LEFT_RIGHT), (0.86, 0.9, 0.84), 0.7), AIR),
    }


def fronts():
    return {name: wood.dark(piece) for name, piece in zip(('cattails', 'branch', 'post'), wood.near_things())}


def main():
    for prefix, found in (('pale', passing()), ('front', fronts())):
        for name, piece in found.items():
            firmed_up(trimmed(piece)).save(DRESS / f'{prefix}-{name}.png', optimize=True)
            print(prefix, name, piece.size)


if __name__ == '__main__':
    main()
