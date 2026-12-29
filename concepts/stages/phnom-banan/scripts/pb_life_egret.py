"""The great egret: white with a grey-buff shade, a yellow bill, long dark-orange legs. Twenty six
pixels standing near; a smaller one stands on the river's far plane and flies the middle sky.
"""
from pb_life_tools import drawn, placed

INKS = {'K': (56, 48, 46), 'w': (254, 252, 240), 'c': (228, 222, 202), 's': (178, 172, 160),
        'y': (250, 188, 44), 'l': (130, 80, 36), 'o': (206, 134, 46), 'k': (16, 12, 14)}

HEAD = ['.........KKK......',
        '........KwwwK.....',
        '........KwkwwKKKKK',
        '........KwwwwyyyyK',
        '.........KswKKKKK.',
        '..........KwwK....',
        '..........KwcK....',
        '.........KwcK.....',
        '........KwcK......',
        '........KwcK......',
        '........KwwcK.....']
BODY = ['......KKKwwwK.....',
        '....KKwwwwwwwK....',
        '...KwwwwwwwwcK....',
        '...KwwwwwwwccK....',
        '..KwwwswwwccsK....',
        '..KwwswwwccssK....',
        '.KwwswwwccssK.....',
        '.KcsswcccssK......',
        'KcsKcsssKKK.......']
LEGS = ['KsKKKKlKl.........',
        'KK....l.l.........',
        '......l.l.........',
        '......l.l.........',
        '......l.l.........',
        '.....ool.oo.......']
STEP_LEGS = ['KsKKKKlKll........',
             'KK....l...ll......',
             '.....l......lo....',
             '.....l.......o....',
             '....l........oo...',
             '...ool............']
STOOPED = ['..........................'] * 9 + [
    '...........KKK............',
    '.........KKwwwK...........',
    '......KKKwwccKwwK.........',
    '....KKwwwwwwK.KwwwK.......',
    '...KwwwwwwwwK..KwkwK......',
    '...KwwwwwwwcK...KwyyK.....',
    '..KwwwswwwccK....KKyyK....',
    '..KwwswwwccsK......KyyK...',
    '.KwwswwwccssK.......KK....',
    '.KcsswcccssK..............',
    'KcsKcsssKKK...............']

FAR_HEAD = ['......KK....', '.....KwkK...', '.....KwwyyyK', '......KwKKK.', '......KwK...',
            '.....KwK....', '.....KwwK...']
FAR_BODY = ['...KKwwwK...', '..KwwwwwK...', '..KwwwwcK...', '.KwswwccK...', '.KswccsK....',
            'KcKsKKK.....']
FAR_LEGS = ['KK..l.l.....', '....l.l.....', '....l.l.....', '...ol.ol....']
FAR_STOOPED = ['..............'] * 5 + ['......KKK.....', '.....KwwwK....', '...KKwwKKwK...',
                                         '..KwwwwK.KwkK.', '..KwwwwK..KyyK', '.KwswwcK...KyK',
                                         '.KswccsK....K.', 'KcKsKKK.......']
FAR_STEP_LEGS = ['KK..l..l....', '...l....lo..', '...l.....o..', '..ol........']

# in flight the bill leads, the neck is drawn back into a pouch under the head, the legs trail
FLY = ['......................KKK......',
       '.....................KwwwKK....',
       '.....................KwkwyyyyyK',
       '..............KKKK....KswKKKKK.',
       '.........KKKKKwwwwKK...KwK.....',
       '.......KKwwwwwwwwwwwKKKwwK.....',
       '......KccwwwwwwwwwccwwwwK......',
       '.....KKssssssssssssssKKK.......',
       '...llKKKKKKKKKKKKKKKK..........',
       'llll...........................',
       'oo.............................']
WINGS = {
    'up': (['.........KK....', '.......KKwwK...', '......KwwwwK...', '.....KwwwwcK...',
            '....KswwwwcK...', '....KswwwwwcK..', '.....KswwwwwwK.', '......KswwwwwwK',
            '.......KsccwwwK', '........KsccwwK'], 7, 0),
    'raised': (['KKKK.........', 'KwwwwKKK.....', '.KswwwwwwKK..', '..KswwwwwwwK.',
                '...KKsswwwwwK', '.....KKcccwwK'], 7, 6),
    'level': (['.KKKKKKKKK......', 'KswwwwwwwwwwwKK.', '.KKsssccccwwwwwK'], 4, 10),
    'down': (['..KsccwwwwwK', '..KswwwwwwK.', '.KswwwwwK...', '.KswwwcK....', 'KswwwcK.....',
              'KswwKK......', 'KsKK........', 'KK..........'], 7, 14),
}
MID = ['.............KK...',
       '............KwkKK.',
       '............KwwyyK',
       '......KKKKK..KwKK.',
       '....KKwwwwwKKwwK..',
       '...KccwwwwwwwwK...',
       '.llKKsssssssKKK...',
       'oo..KKKKKKKK......']
MID_WINGS = {
    'up': (['......KK..', '....KKwwK.', '...KwwwwK.', '..KswwwcK.', '...KswwwwK', '....KsccwK'], 2, 0),
    'raised': (['KKKK.....', 'KwwwwKK..', '.KswwwwK.', '...KKccwK'], 3, 3),
    'level': (['.KKKKKKK...', 'KswwwwwwwKK', '.KKsccwwwwK'], 2, 6),
    'down': (['..KscwwwK', '.KswwwwK.', '.KswwcK..', 'KswKK....', 'KK.......'], 4, 9),
}
BEAT = ('up', 'raised', 'level', 'down')


def upright_on(poses, left, width):
    """The stooped bird reaches further, so every pose starts on the same column."""
    return [drawn(['.' * left + row.ljust(width, '.') for row in rows], INKS) for rows in poses]


def standing():
    """Still, the head a pixel down, stooped to the water and stepping."""
    upright = HEAD + BODY + LEGS
    dipped = ['.' * 18] + HEAD[:5] + HEAD[6:] + BODY + LEGS
    stepping = HEAD + BODY + STEP_LEGS

    return upright_on((upright, dipped, STOOPED + LEGS, stepping), 4, 26)


def standing_far():
    upright = FAR_HEAD + FAR_BODY + FAR_LEGS
    stepping = FAR_HEAD + FAR_BODY + FAR_STEP_LEGS

    return upright_on((upright, FAR_STOOPED + FAR_LEGS, stepping), 2, 14)


def beat(body, wings, size, top):
    shown = drawn(body, INKS)
    out = []
    for name in BEAT:
        rows, x, y = wings[name]
        out.append(placed(size, [(shown, 0, top), (drawn(rows, INKS), x, y)]))

    return out


def flying():
    return beat(FLY, WINGS, (31, 22), 7)


def flying_mid():
    return beat(MID, MID_WINGS, (18, 14), 3)
