"""The causeway's myna and frog, drawn by hand at their size beside a man of 30: a bird of 10, a frog of 7.

    ~/flux3-env/bin/python bc_zone_causeway_life.py
"""
from bc_art import save
from bc_dress_morning_tools import drawn

MYNA = {'k': '#20262b', 'g': '#39434a', 'b': '#5f4337', 'B': '#83604b', 'w': '#ece5cf', 'y': '#e8b040', 'o': '#c07a30'}
FROG = {'k': '#24382e', 'g': '#5f7a3c', 'G': '#8f9f4e', 'y': '#dcc060', 'p': '#d8d6a8'}

SITS = (
    '......kkk.',
    '.....kkyyo',
    '.....kkkk.',
    '...bbbbk..',
    '..bBBbbk..',
    '.kkwwbb...',
    'kk..oo....',
    'k...oo....',
)
PECKS = (
    '..........',
    '..........',
    '...bbbkk..',
    '..bBBbkkk.',
    '.kkwwbkky.',
    'kk..ob..yo',
    'k...oo....',
    '....oo....',
)
LOOKS = (
    '......kkk.',
    '....oyykk.',
    '.....kkkk.',
    '...bbbbk..',
    '..bBBbbk..',
    '.kkwwbb...',
    'kk..oo....',
    'k...oo....',
)
FLIGHT = (
    ('...gk.......', '....gkk.....', '....gwwk....', '.....gkk....', '.kbbbbbkkyo.', 'kkk.bBBk....'),
    ('............', '...ggk......', '....gwwk....', '....gkkk....', '.kbbbbbkkyo.', 'kkk.bBBk....'),
    ('............', '............', '............', '.ggwwwkkkk..', '.kbbbbbkkyo.', 'kkk.bBBk....'),
    ('............', '............', '............', '.....kkkk...', '.kbbbbbkkyo.', 'kkkggwBk....', '...gww......'),
    ('............', '............', '............', '......kkk...', '.kbbbbbkkyo.', 'kkk.gkwk....', '....gwwk....', '....ggk.....', '....gk......'),
    ('............', '............', '............', '......kkk...', '.kbbbbbkkyo.', 'kkkggwBk....', '..ggww......'),
    ('............', '............', '............', '.ggwwwkkkk..', '.kbbbbbkkyo.', 'kkk.bBBk....'),
    ('............', '....gk......', '....gwwk....', '....gkkk....', '.kbbbbbkkyo.', 'kkk.bBBk....'),
)
FROGS = (
    ('...kk..', '..gGyk.', '.gGGgpp', 'kggGgp.', 'gg.k.g.'),
    ('...kk..', '..gGyk.', '.gGGpppp', 'kggGpp.', 'gg.k.g.'),
)
LEAPS = (
    ('.....kk.', '...gGyk.', '..gGGpp.', '.gg.g...', 'gk......', 'g.......'),
    ('........', '.gGGGyk.', 'ggGGGpp.', 'g...g.g.'),
)


def evened(frames):
    tall = max(len(frame) for frame in frames)

    return [(*frame, *('.' * len(frame[0]),) * (tall - len(frame))) for frame in frames]


if __name__ == '__main__':
    for i, rows in enumerate((SITS, PECKS, LOOKS)):
        save(drawn(rows, MYNA), f'dress/cz-myna-{i}.png')
    for i, rows in enumerate(evened(FLIGHT)):
        save(drawn(rows, MYNA), f'dress/cz-myna-flight-{i}.png')
    for i, rows in enumerate(FROGS):
        save(drawn([row.ljust(8, '.') for row in rows], FROG), f'dress/cz-frog-{i}.png')
    for i, rows in enumerate(LEAPS):
        save(drawn(rows, FROG), f'dress/cz-frog-leap-{i}.png')
