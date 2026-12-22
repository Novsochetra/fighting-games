"""The canal's raiders' boats going down whole: each tipped by the stern about the middle of its deck, hull,
roof and pole as one, further from frame to frame. The frames lie side by side, the picture's own size
grown by what the tilt needs, on every kind's own deck."""
import numpy as np
from PIL import Image

from pd_art import GAME

BOATS = GAME / 'sprites/boats'
ANGLES = (3, 7, 12, 17)
# each boat's deck on its own picture: first column, width, row
DECKS = {'pd-punt-canal': (10, 88, 3), 'pd-longboat-canal': (17, 96, 30), 'pd-sampan-canal': (17, 96, 36),
         'pd-raft-canal': (14, 96, 30), 'pd-raft-open-canal': (14, 96, 30)}
MARGIN = 26


def tipped(picture, deck, angle):
    first, across, row = deck
    grown = Image.new('RGBA', (picture.width, picture.height + MARGIN * 2))
    grown.paste(picture, (0, MARGIN))

    return grown.rotate(angle, Image.Resampling.NEAREST, center=(first + across / 2, row + MARGIN))


def going_down(name, picture):
    """The strip, and the row of the deck on it once the empty rows over the last frame are gone."""
    deck = DECKS[name]
    frames = np.concatenate([np.array(tipped(picture, deck, angle)) for angle in ANGLES], 1)
    rows = np.flatnonzero(frames[..., 3].any(1))

    return Image.fromarray(frames[rows.min():rows.max() + 1]), deck[2] + MARGIN - int(rows.min())


def founderings(boats):
    strips = {}
    for name in DECKS:
        strip, row = going_down(name, boats[BOATS / f'{name}.png'])
        print(f'{name}-down: deck row {row}')
        strips[BOATS / f'{name}-down.png'] = strip

    return strips
