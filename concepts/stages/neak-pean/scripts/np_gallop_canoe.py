"""The fishing people's canoe (chatgpt/rework/g-canoe.png), as they kneel in it and as it drifts by empty,
and the broken bamboo walk of chatgpt/boardwalk.png; all two sheet px to a world px."""
from PIL import Image

from np_art import BACKDROPS, graded, pieces, trimmed
from np_gallop_own import REWORK, aired, own_pixels
from np_gallop_perches import AIR
from np_planes import firmed_up

OWN = 4
# old wet wood, as dull as the stage the others stand on
DAY = {'multiply': (0.8, 0.84, 0.78), 'saturation': 0.75}


def canoe():
    return aired(graded(trimmed(own_pixels(REWORK / 'g-canoe.png', OWN, colours=64, exact=True)), **DAY), AIR)


def empty():
    """The one that drifts by with nobody in it, seen from its other side."""
    return canoe().transpose(Image.FLIP_LEFT_RIGHT)


def broken_walk():
    walks = pieces(own_pixels(REWORK.parent / 'boardwalk.png', 4), gap=2, smallest=200)

    return aired(graded(walks[1], (0.78, 0.84, 0.8), 0.55), 0.2)


def main():
    for name, piece in {'canoe': canoe(), 'canoe-empty': empty(), 'broken-walk': broken_walk()}.items():
        firmed_up(piece).save(BACKDROPS / f'dress/pale-{name}.png', optimize=True)
        print(name, piece.size)


if __name__ == '__main__':
    main()
