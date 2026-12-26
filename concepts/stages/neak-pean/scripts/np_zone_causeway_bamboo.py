"""The raiders' walk over the drowned stretch of the causeway: its two broken ends (`cwWalk48High`,
`cwWalk32High`) and the loose boards laid across the gap, which give way (`np-planks`), all out of
../chatgpt/rework/edge-walks.png.
Run: PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python np_zone_causeway_bamboo.py"""
import numpy as np
from PIL import Image

from np_art import BACKDROPS, pieces, save
from np_settle import settled
from np_zone_causeway_painted import cut, drowned, tinted

# old boards in the brown of the crane, so that wood is never the colour of the stone it leans on
OLD = dict(multiply=(0.84, 0.86, 0.7), saturation=0.86)

# the walk's boards lie on this row of the screen; its painting stands as high as the drowned stones lie under it
WALK, WALKS = 120, 228
# (which length of the painting, the columns of it, where they begin in a picture so wide): the longer one
# goes on into the quay's wall
ENDS = {'cwWalk48High': (0, (12, 68), 8, 64), 'cwWalk32High': (2, (0, 47), 6, 60)}
BOARDS = slice(3, 6)
PLANKS, PLANKS_ROW = (80, 87), 8
# each frame's boards, the far one first: (which, column, row, how far its right end hangs under its left)
LAID = [[(1, 7, 6, 0), (0, 5, 0, 0)], [(1, 7, 8, -1), (0, 5, 1, 2)], [(1, 9, 13, -7), (0, 3, 2, 9)]]


def end(walks, name):
    which, (left, right), column, wide = ENDS[name]
    piece = walks[which].crop((left, 0, right, walks[which].height))
    out = Image.new('RGBA', (wide, piece.height))
    out.paste(piece, (column, 0))

    return settled(drowned(out, WALK), 0.025)


def slipped(board, hanging):
    """A board with one end lower than the other, each column by whole pixels."""
    pixels = np.asarray(board)
    down = np.round(np.linspace(0, hanging, board.width) - min(hanging, 0)).astype(int)
    out = np.zeros((board.height + abs(hanging), board.width, 4), np.uint8)
    for x, drop in enumerate(down):
        out[drop:drop + board.height, x] = pixels[:, x]

    return Image.fromarray(out)


def giving_way(boards):
    """Lying; slipping; and gone from under him, one after the other."""
    out = Image.new('RGBA', (PLANKS[0] * len(LAID), PLANKS[1]))
    for frame, laid in enumerate(LAID):
        for which, column, row, hanging in laid:
            out.alpha_composite(slipped(boards[which], hanging), (PLANKS[0] * frame + column, PLANKS_ROW + row))

    return out


if __name__ == '__main__':
    walks = pieces(tinted(cut('rework/edge-walks', WALKS), **OLD), gap=2, smallest=60)
    pictures = {
        **{f'decks/{name}.png': end(walks, name) for name in ENDS},
        str(BACKDROPS.parents[1] / 'sprites/lake/np-planks.png'): giving_way(walks[BOARDS]),
    }
    for name, picture in pictures.items():
        print(save(picture, name).name, picture.size)
