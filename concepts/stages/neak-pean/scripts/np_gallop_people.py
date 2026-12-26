"""The five people who wait in the lake of the Gallop, each from his own painting of seven whole poses
(chatgpt/rework/g-elder, g-hat-man-b, g-boy-small, g-pole-boy, g-rower): two sheet px to a world px, the
painter's own pixels as whole poses side by side, held where they stand or sit. What each pose is for is in
data/gallop-people.js."""
import numpy as np
from PIL import Image

from np_art import graded
from np_gallop_horse import LAKE, row
from np_gallop_own import REWORK, aired, own_pixels
from np_gallop_vote import tones_of, voted
from np_settle import settled
from np_whole import whole

CELL, FEET = (88, 96), 94
# they stand beyond the raft, so a little of the lake's air lies over them
LIGHT, AIR = {'multiply': (0.88, 0.88, 0.84), 'saturation': 0.8}, 0.1
# how many px of the picture its own pixel is, and how many go to one of the game's: the elder, painted taller
# than the others, comes down to their size
PEOPLE = {
    'elder': ('g-elder', 5.7, 6.3),
    'hat-man': ('g-hat-man-b', 4.45, 5.73),
    'boy': ('g-boy-small', 5.03, 6),
    'pole-boy': ('g-pole-boy', 5.4, 6),
    'rower': ('g-rower', 5.27, 6),
}
# the basket over the head was painted again for these two, full of flowers: which figure of that sheet each
# is, how large its own pixel is, how many of its px go to one of the game's, and the pose it stands for
BASKETS, FULL = 'g-basket-b', {'boy': (0, 6.4, 11.37), 'rower': (1, 6.4, 9.5)}
LIFTS = 3
# what keeps its place in every pose, so many rows over the soles, and the column of the cell it begins at:
# the heel of who stands, the seat of who sits
HELD = {'elder': (5, 0, 30), 'hat-man': (5, 0, 30), 'boy': (22, 12, 32), 'pole-boy': (5, 0, 32), 'rower': (5, 0, 28)}
# how many of the painting's colours are kept: more where there are flowers among them
TONES = {'hat-man': 150}
# painted in two rows: which of its figures, counted from the left, is each pose
ORDER = {'hat-man': (0, 2, 4, 6, 1, 3, 5)}
# their tones lie close together, so only near twins go onto one another
NEAR = 0.018


def tones(name, size, count):
    """The painting's own colours; not the pink of a tongue, which goes green as its backdrop is cleared."""
    found = tones_of([graded(own_pixels(REWORK / f'{name}.png', size, colours=count, exact=True), **LIGHT)]).astype(int)
    red, green, blue = found.T

    return found[~((green - red > 28) & (blue - red > 28))].astype(np.uint8)


def held(figure, place):
    high, low, column = place
    left = figure.crop((0, figure.height - high, figure.width, figure.height - low)).getbbox()[0]
    cell = Image.new('RGBA', CELL)
    cell.alpha_composite(figure, (column - left, FEET - figure.height))

    return cell


def full(name, skin):
    which, own, size = FULL[name]
    flowers = tones(BASKETS, own, 64)
    known = np.unique(np.concatenate([skin, flowers]), axis=0)

    return voted(f'rework/{BASKETS}', known, LIGHT, size)[which]


def poses(name):
    painting, own, size = PEOPLE[name]
    figures = voted(f'rework/{painting}', tones(painting, own, TONES.get(name, 40)), LIGHT, size)
    figures = [figures[i] for i in ORDER.get(name, range(len(figures)))]
    if name in FULL:
        figures[LIFTS] = full(name, tones(painting, own, 40))

    return [held(whole(aired(figure, AIR)), HELD[name]) for figure in figures]


def main():
    for name in PEOPLE:
        settled(row(poses(name)), NEAR).save(LAKE / f'np-{name}.png', optimize=True)


if __name__ == '__main__':
    main()
