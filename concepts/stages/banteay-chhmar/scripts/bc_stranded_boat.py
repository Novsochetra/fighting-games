"""The boats on the dry lake bed, from ChatGPT's paintings: the whole stranded boat (dress/bz-prow), the silks at its
bow in four frames (dress/bz-prow-live-0 to -3, as large as the boat so they lie on it) and the round basket boat the
raiders hide behind (dress/hide-boat)."""
import numpy as np
from PIL import Image

from bc_art import MISSION, boxed, graded, painting, save, trimmed
from bc_pieces import labelled
from bc_true_pixels import cleaned, evened, measured

BOAT_WIDE, SILKS_WIDE, BASKET_WIDE = 276, 200, 86
COLOURS, GRAIN = 24, 120
# rows of the painted clay under each, which the lake bed itself takes the place of
CLAY = {'stranded-boat': 5, 'basket-boat': 1}
# where the knot of the silks is tied on the bow
KNOT = (16, 34)
# the lake's bank stands before this corner, and its open arch would show the post and the grass in it
BEHIND_BANK = (62, 108)
# the woven roof, whose straw is grain at this size, and the first row of the dry grass, painted as bright as fire
ROOF, GRASS = (100, 44, 174, 72), 126


def painted(name, wide, finish=lambda picture: picture):
    picture = trimmed(painting(MISSION / 'chatgpt' / f'{name}.png', wide, 32, 'violet'))
    foot = picture.height - CLAY.get(name, 0)

    return cleaned(finish(picture.crop((0, 0, picture.width, foot))), COLOURS, GRAIN)


def weathered(boat):
    """behind the fight, so a step duller than what fights before it"""
    dull = graded(boat, (0.95, 0.94, 0.93), 0.82)
    dull.paste(graded(boat.crop((0, GRASS, boat.width, boat.height)), (0.86, 0.88, 0.86), 0.55), (0, GRASS))

    roof = np.asarray(dull.crop(ROOF)).copy()
    solid = roof[..., 3] > 0
    straw = roof[..., :3].astype(float)
    for _ in range(3):
        straw = evened(straw, solid, 60)
    roof[..., :3] = straw.round()
    dull.paste(Image.fromarray(roof), ROOF[:2])

    return without_dots(dull)


def without_dots(picture, smallest=5):
    values = np.asarray(picture).copy()
    labels, _ = labelled(values[..., 3] > 0)
    values[np.bincount(labels.ravel())[labels] < smallest] = 0

    return Image.fromarray(values)


def silks(size):
    pieces = [piece for _, piece in boxed(painting(MISSION / 'chatgpt/bow-silks.png', SILKS_WIDE, 32, 'violet'), 4)]
    assert len(pieces) == 4, len(pieces)
    row = Image.new('RGBA', (sum(piece.width for piece in pieces), max(piece.height for piece in pieces)))
    lefts = np.cumsum([0, *(piece.width for piece in pieces)])
    for left, piece in zip(lefts, pieces):
        row.alpha_composite(piece, (int(left), 0))
    row = cleaned(row, 16)

    frames = []
    for left, piece in zip(lefts, pieces):
        silk = row.crop((int(left), 0, int(left) + piece.width, piece.height))
        # each hangs from its knot, the middle of its first rows
        tied = np.argwhere(np.asarray(silk)[:5, :, 3] > 0)[:, 1]
        frame = Image.new('RGBA', size)
        frame.alpha_composite(silk, (max(0, KNOT[0] - round(tied.mean())), KNOT[1]))
        frames.append(frame)

    return frames


def main():
    boat = painted('stranded-boat', BOAT_WIDE, weathered)
    wide, top = BEHIND_BANK
    boat.paste((0, 0, 0, 0), (0, top, wide, boat.height))
    save(boat, 'dress/bz-prow.png')
    for i, frame in enumerate(silks(boat.size)):
        save(frame, f'dress/bz-prow-live-{i}.png')

    basket = painted('basket-boat', BASKET_WIDE)
    save(basket, 'dress/hide-boat.png')
    print('boat', boat.size, measured(boat), 'basket', basket.size, measured(basket))


if __name__ == '__main__':
    main()
