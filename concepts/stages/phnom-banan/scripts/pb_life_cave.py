"""The tokay gecko, the blind fish and the cave cricket. The tokay clings to the rock on its left,
fourteen pixels of blue-grey with orange spots; the fish is cream, never pink.
"""
from pb_life_tools import changed, drawn, on_canvas

GECKO_INKS = {'K': (26, 34, 44), 'd': (72, 108, 122), 'b': (120, 160, 170), 'c': (190, 214, 204),
              'o': (242, 134, 36), 'y': (252, 196, 60), 'k': (14, 14, 16), 'r': (190, 62, 36),
              'p': (250, 172, 92)}
GECKO = ['.....KKKK...',
         '....KcbbyKK.',
         '....KbobkbcK',
         '.K..KbbbcccK',
         'KoKKKdbbKKK.',
         '.KbbdobbK...',
         '..KKKbbbKoK.',
         '....KobdbbK.',
         '...KbbbKKK..',
         '.KKbdoK.....',
         'KoKKbbK.....',
         '....KobK....',
         '....KbbK.KK.',
         '.....KdbKbbK',
         '......KobdoK',
         '.......KKKK.']
# the throat swells under the jaw, then the mouth opens over it
THROAT = changed(GECKO, {(8, 4): 'p', (9, 4): 'p', (10, 4): 'p', (8, 5): 'K', (9, 5): 'p',
                         (10, 5): 'K', (11, 4): 'K', (9, 6): 'K', (10, 6): '.'})
CALL = changed(THROAT, {(9, 2): 'b', (10, 2): 'K', (11, 2): 'K', (8, 3): 'r', (9, 3): 'r', (10, 3): 'K',
                        (10, 1): 'b', (11, 1): 'K', (8, 2): 'k'})
# only the tail's curl moves
CURL = GECKO[:12] + ['....KbbK....', '.....KdbKKK.', '......KobdbK', '.......KKKoK']
UNCURL = GECKO[:12] + ['....KbbK..K.', '.....KdbKKoK', '......KobdbK', '.......KKKK.']

# blind fish: no eyes, two barbels, a cream that stays away from pink
FISH_INKS = {'K': (116, 96, 70), 'w': (252, 246, 214), 'c': (232, 216, 174), 's': (190, 172, 128),
             'g': (222, 160, 96)}
FISH = [['.......KK....',
         'KK...KKccKK..',
         'KwKKKwwwwwwK.',
         '.KccccwwwgwwK',
         'KsKKKcccccsK.',
         'KK..KsKKsKsK.',
         '.........s.s.'],
        ['.......KK....',
         '.....KKccKK..',
         'KKKKKwwwwwwK.',
         'KwccccwwwgwwK',
         'KKKKKcccccsK.',
         '....KsKKsKsK.',
         '........s..s.'],
        ['.......KK....',
         'KK...KKccKK..',
         'KsKKKwwwwwwK.',
         '.KccccwwwgwwK',
         'KwKKKcccccsK.',
         'KK..KsKKsKsK.',
         '.........s.s.'],
        ['.......KK....',
         '.KK..KKccKK..',
         '.KsKKwwwwwwK.',
         '..KcccwwwgwwK',
         '.KwKKcccccsK.',
         '.KK.KsKKsKsK.',
         '........s..s.']]

# cave cricket: long bent hind legs and feelers longer than its body
CRICKET_INKS = {'K': (42, 24, 16), 'd': (108, 66, 34), 'm': (160, 104, 52), 'l': (206, 150, 80),
                'f': (186, 134, 78), 'e': (20, 12, 10)}
CRICKET = ['.............fff',
           '....K......ff...',
           '...KlK....f.....',
           '...KmKK..f..fff.',
           '..KmKlmKKfff....',
           '..KdKmmmmKlK....',
           '.KmmddmdmmmeK...',
           '.dKdmKmmKKKlK...',
           'd..d..d..d..d...',
           'd.dd..d.d...dd..']
FEEL = ['................',
        '....K........fff',
        '...KlK.....ff...',
        '...KmKK...f.....',
        '..KmKlmKKf..ffff'] + CRICKET[5:]
FEEL_LOW = CRICKET[:1] + ['....K...........', '...KlK.....ffff.', '...KmKK...f.....',
                          '..KmKlmKKf....ff'] + ['..KdKmmmmKlKfff.'] + CRICKET[6:]


def geckos():
    return [drawn(rows, GECKO_INKS) for rows in (GECKO, THROAT, THROAT, CALL)]


def clinging():
    """The cave's own gecko: still, its tail curling now and then."""
    rows = (GECKO, GECKO, GECKO, GECKO, CURL, UNCURL)

    return [drawn(one, GECKO_INKS) for one in rows]


def blind_fish():
    return on_canvas([drawn(rows, FISH_INKS) for rows in FISH])


def crickets():
    return [drawn(rows, CRICKET_INKS) for rows in (CRICKET, FEEL, CRICKET, FEEL_LOW)]
