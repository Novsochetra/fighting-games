"""The village dog, lying in the morning warm: asleep on its paws, its head coming up to look, down
again.

    fx/bc-dog-0..3   26 x 16   asleep, the ear up, head half raised, head up

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python bc_life_dog.py
"""
from bc_life_tools import framed, keep, rows

INKS = {'O': (40, 17, 10), 'c': (205, 89, 33), 'd': (135, 56, 28), 'k': (1, 1, 3), 'j': (246, 231, 186)}

# the haunch is a round of its own over the folded hind leg; the head changes, the body stays
HAUNCH = ['.....OOOOO', '...OOcccccO', '..Occccccccc', '.Occcddddccc', 'OOccdccccdcc', 'OcOcdccccdcc',
          'OcOOcdcccdcc', '.OOOOOdddOdd']
LEGS = ['.......OOOOOOOOOOOOOOOOOO.', '......OjjjOOOOOOOjjjOjjjO.', '.......OOO.......OOOOOOO..']
ASLEEP = [
    '..........................', '..........................', '..........................',
    '..........................', '..........................', '..........................',
    '..........................', '............OOOOOO........', '............ccccccOOOOO...',
    '............cccccccccdcOO.', '............ccccccccdcOkcO', '............cccccccccccjjO',
    '............ddddddddjjjjkO',
]
EAR = [*ASLEEP[:6], '..................OO......', '............OOOOOOdcOO....', *ASLEEP[8:]]
HALF = [
    '..........................', '..........................', '..........................',
    '..........................', '.................OO.OO....', '................OdcOccO...',
    '................OccccccOO.', '............OOOOcccOkccO..', '............ccccccccccjjOO',
    '............cccccccccjjjkO', '............ccccccccjjOOO.', '............cccccccjjO....',
    '............ddddddddjO....',
]
UP = [
    '................OO..OO....', '...............OdcOOccO...', '...............OccccccO...',
    '...............OcccOkccOO.', '...............OccccccjjkO', '...............OcccjjjjjO.',
    '...............OcccjOOOO..', '............OOOccccjO.....', '............ccccccjjO.....',
    '............cccccccjO.....', '............ccccccccO.....', '............cccccccjO.....',
    '............ddddddddO.....',
]


def lying(head):
    """The head's rows with the haunch laid over their left end, and the paws under both."""
    rows_ = [list(row) for row in head]
    for i, row in enumerate(HAUNCH):
        at = len(rows_) - len(HAUNCH) + i
        for x, key in enumerate(row):
            if key != '.':
                rows_[at][x] = key

    return rows([''.join(row) for row in rows_] + LEGS, INKS)


if __name__ == '__main__':
    keep(framed('bc-dog', [lying(pose) for pose in (ASLEEP, EAR, HALF, UP)]))
