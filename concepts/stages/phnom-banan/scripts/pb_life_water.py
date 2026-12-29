"""Frogs, the crab, the dragonfly and the river fish, all facing right."""
from pb_life_tools import changed, drawn, on_canvas, placed

# river frog: olive back, cream throat, gold eye
FROG_INKS = {'K': (28, 32, 18), 'd': (74, 92, 30), 'g': (122, 140, 36), 'l': (176, 188, 66),
             'c': (240, 214, 140), 'e': (255, 196, 48)}
# cave frog: the same shape in umber
CAVE_FROG_INKS = {'K': (36, 22, 16), 'd': (100, 62, 34), 'g': (148, 100, 54), 'l': (192, 142, 82),
                  'c': (236, 206, 150), 'e': (255, 206, 90)}

FROG = ['.....KKK...',
        '....KleKK..',
        '..KKgllllK.',
        '.KgdgggKKKK',
        'KgKKKgccccK',
        'KlllgKKgKK.',
        '.KKKKK.KlK.']
# the throat fills under the chin, then the head lifts with it
THROAT_SMALL = changed(FROG, {(8, 5): 'c', (9, 5): 'K'})
THROAT_BIG = changed(THROAT_SMALL, {(7, 5): 'c', (9, 5): 'c', (10, 5): 'K', (10, 3): 'c', (6, 5): 'c',
                                    (6, 6): 'K'})
CALLING = ['.....KKK...',
           '....KleKK..',
           '..KKgllllK.',
           '.KgdggKKKcK',
           'KgKKKgccccc',
           'KlllgKccccK',
           '.KKKKKKKKK.']

# crab: tan shell, eyes on stalks, orange claws held up, three legs a side
CRAB_INKS = {'K': (62, 30, 20), 'o': (232, 112, 40), 'y': (250, 160, 66), 'h': (254, 218, 150),
             't': (224, 166, 98), 's': (170, 104, 56), 'e': (26, 16, 14), 'w': (255, 240, 200)}
CRAB = ['.yy.....yy.',
        'oK.......Ko',
        'ooK.e.e.Koo',
        '.ooKsKsKoo.',
        '..tKhhhKt..',
        '.tKhhhhhKt.',
        'tKtttttttKt',
        't.KsssssK.t',
        's.s.....s.s']
CRAB_STEP = ['...........',
             '.yy.....yy.',
             'oK..e.e..Ko',
             'ooK.s.s.Koo',
             '.ooKhhhKoo.',
             '.tKhhhhhKt.',
             'tKtttttttKt',
             't.KsssssK.t',
             '.s.s...s.s.']

# dragonfly: rust-red body, big eye, two pairs of pale wings that beat four ways
FLY_INKS = {'r': (214, 66, 34), 'q': (118, 30, 22), 'h': (244, 128, 52), 'k': (38, 20, 18),
            'w': (232, 244, 244), 'W': (156, 188, 206)}
FLY_BODY = ['........hr.',
            'qrqrqrrhrkr',
            '......kkrr.',
            '.....k.k...']
FLY_WINGS = [(['ww..ww', 'wWw.wWw', '.wWw.Ww', '..wWwWw', '...wWW.'], 1, 0),
             (['wwww....', '.wWWwwww', '...wwWWw', '......Ww'], 0, 2),
             (['wwwwww.', 'WWWWWwww', '.wwwwwWW'], 0, 3),
             (['....wWW', '..wWWww', '.wWww..', 'www....'], 1, 6)]


def dragonfly():
    body = drawn(FLY_BODY, FLY_INKS)

    return [placed((11, 11), [(drawn(rows, FLY_INKS), x, y), (body, 0, 5)]) for rows, x, y in FLY_WINGS]


# river fish: silver flank, blue-grey back in a scale pattern, yellow eye
FISH_INKS = {'K': (24, 42, 50), 'b': (52, 96, 124), 's': (128, 170, 184), 'w': (232, 240, 230),
             'y': (250, 206, 76), 't': (100, 134, 148), 'k': (12, 18, 22)}
LEAP = {
    'up': ['......KKKK.',
           '.....KbbyKK',
           '....KbbbswK',
           '...KbbsswK.',
           '..KbbsswwK.',
           '..KbswwwK..',
           '..KbwwKK...',
           'KtKbKK.....',
           '.KttK......',
           '..KtK......'],
    'level': ['.....KK.....',
              'KK..KbbbKK..',
              'KtKbbbbsbbK.',
              '.Ktsbsbsbsyk',
              'KtKwwwwwwwK.',
              'KK..KtKKtK..'],
    'tip': ['KK.........',
            'KttK.......',
            '.KtbKKK....',
            '.KKbbbbKK..',
            'KtKKssbbbK.',
            'KK..KwssbyK',
            '.....KKwwwK',
            '.......KKK.'],
    'down': ['..KtK......',
             '.KttK......',
             'KtKbKK.....',
             '..KbbbKK...',
             '..KwbbbbK..',
             '...KwsbbbK.',
             '....KwsbbbK',
             '.....KwwsyK',
             '......KwwwK',
             '.......KKK.'],
}
LEAP_ORDER = ('up', 'level', 'tip', 'down')


def fish(name):
    return drawn(LEAP[name], FISH_INKS)


def leap_frames():
    """Centred on one canvas, so the arc alone moves the fish."""
    out = []
    for name in LEAP_ORDER:
        one = fish(name)
        out.append(placed((13, 11), [(one, (13 - one.width) // 2, (11 - one.height) // 2)]))

    return out


def fish_leap_piece():
    """The dressing's own leap: fourteen frames on its old canvas, the fish gone for the last eight."""
    path = [('up', 6, 19), ('up', 8, 10), ('level', 11, 6), ('level', 14, 7), ('tip', 18, 11),
            ('down', 21, 19)]
    frames = [placed((34, 29), [(fish(name), x, min(y, 29 - fish(name).height))]) for name, x, y in path]

    return frames + [placed((34, 29), []) for _ in range(8)]


def frogs():
    river = [drawn(rows, FROG_INKS) for rows in (FROG, THROAT_SMALL, THROAT_BIG, CALLING)]
    cave = [drawn(rows, CAVE_FROG_INKS) for rows in (FROG, THROAT_BIG)]
    rest, swollen = cave

    return on_canvas(river), [rest, rest, rest, swollen, rest, swollen]


def crabs():
    return [drawn(CRAB, CRAB_INKS), drawn(CRAB_STEP, CRAB_INKS)]
