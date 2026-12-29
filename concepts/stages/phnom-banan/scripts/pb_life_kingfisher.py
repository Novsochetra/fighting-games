"""The kingfisher: blue back, orange breast, white throat and a long dark bill. Near ones are eleven
pixels tall with their bill; the one on the river's far stake is smaller, as the far plane is.
"""
from pb_life_tools import changed, drawn, on_canvas, placed

INKS = {'K': (20, 28, 44), 'B': (24, 78, 140), 'b': (32, 130, 196), 'c': (104, 214, 232),
        'o': (236, 124, 28), 'y': (252, 176, 60), 'w': (252, 246, 228), 'k': (12, 12, 18),
        'n': (58, 34, 34), 'r': (154, 62, 30)}

SIT = ['.............',
       '....KKKK.....',
       '...KbcbcK....',
       '..KbbbbbbK...',
       '..KoowbkwKnnn',
       '..KBBwwwKrrr.',
       '.KBbcByyK....',
       '.KBcBbooK....',
       'KBbBBooK.....',
       'KBKKooK......',
       'BK..r.r......']
# a bob of the bill, a flick of the tail, the head up to look
BOB = changed(SIT, {(10, 4): '.', (11, 4): '.', (12, 4): '.', (9, 4): 'w', (10, 5): 'n', (9, 5): 'K',
                    (10, 6): 'n', (11, 6): 'n', (9, 6): 'r', (10, 7): 'r'})
FLICK = changed(SIT, {(0, 10): '.', (0, 9): '.', (0, 8): 'K', (0, 7): 'K', (0, 6): 'B', (1, 7): 'B'})
LOOK = ['....KKKK.....',
        '...KbcbcK....',
        '..KbbbbbbKnnn',
        '..KoowbkwKrr.',
        '..KBBwwwKK...'] + SIT[5:]

DIVE = [['bb.........',
         '.BbK.......',
         '.KBbKK.....',
         '..KybbK....',
         '..KooBbK...',
         '...KoocbK..',
         '....KowbkK.',
         '.....KwbbK.',
         '.......Knn.',
         '........rn.',
         '.........n.'],
        ['.bb........',
         '..BK.......',
         '..KBbK.....',
         '..KybbK....',
         '..KooBbK...',
         '...KoocbK..',
         '....KowbkK.',
         '.....KwbbK.',
         '.......Knn.',
         '........rn.',
         '.........n.']]

BODY = ['..........KKK....',
        '.........KcbcK...',
        '....KKKKKbokwKnnn',
        'KKKKbcbbbboowKrr.',
        '.BBKKoooooooK....',
        '......KKrKKK.....']
# the wing by the place its root is laid: high, raised, level, down
WINGS = {
    'up': (['KK.......', 'KwwK.....', '.KcwbK...', '.KbcbbK..', '..KBbcbK.', '...KBbbbK', '....KBBbK',
            '.....KBBK'], 2, 0),
    'raised': (['KKKK......', 'KwccbKK...', '.KKbcbbbK.', '....KBbbbK', '......KBBK'], 1, 3),
    'level': (['.KKKKKK..', 'KwcbbbbbK', '.KKBBBBBK'], 1, 7),
    'down': (['....KBBbbK', '...KBbbbK.', '..KBbcbK..', '.KbcbKK...', 'KwwKK.....', 'KK........'], 2, 10),
}
BEAT = ('up', 'raised', 'level', 'down', 'level', 'raised')

# the far one, eight pixels
FAR_SIT = ['...KKK...',
           '..KbcbK..',
           '..KowkKnn',
           '.KBbwwK..',
           '.KBbooK..',
           'KBbBoK...',
           'KKKoK....',
           'K..r.r...']
FAR_BOB = changed(FAR_SIT, {(7, 2): 'K', (8, 2): '.', (7, 3): 'n', (8, 3): 'n'})
FAR_DIVE = ['Kb......',
            '.BbK....',
            '.KybK...',
            '..KobK..',
            '...KwbK.',
            '....KwkK',
            '......nn',
            '.......n']
FAR_FLY = [['.Kw......', '..KbK....', '...KbKKK.', 'KBbbbbkKnn', '..KooowK..'],
           ['.........', '.........', 'KKKKKKKK.', 'KBbcbbkKnn', '..KooowK..'],
           ['.........', '.........', '.....KKK.', 'KBbbbbkKnn', '..KbcbwK..', '...KbK....',
            '...Kw.....'],
           ['.........', '.........', 'KKKKKKKK.', 'KBbcbbkKnn', '..KooowK..']]


def sits():
    return [drawn(rows, INKS) for rows in (SIT, BOB, FLICK, LOOK)]


def dives():
    return [drawn(rows, INKS) for rows in DIVE]


def flying():
    """Six beats, the wing alone moving over one body."""
    body = drawn(BODY, INKS)
    out = []
    for name in BEAT:
        rows, x, y = WINGS[name]
        out.append(placed((18, 16), [(body, 0, 6), (drawn(rows, INKS), x, y)]))

    return out


def far():
    sit = [drawn(rows, INKS) for rows in (FAR_SIT, FAR_BOB)]
    fly = on_canvas([drawn(rows, INKS) for rows in FAR_FLY], hung=True)

    return sit, drawn(FAR_DIVE, INKS), fly
