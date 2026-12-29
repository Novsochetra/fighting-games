"""Small bats in warm umber with tan faces: one that hangs and wakes by the painting's steps, the
knot of them that sits on a cover, six beats of the wing and the scatter. None is ever hit.
"""
from pb_life_tools import changed, drawn, on_canvas, placed

INKS = {'K': (28, 16, 16), 'd': (62, 38, 34), 'm': (94, 58, 44), 'l': (132, 86, 60),
        'f': (206, 154, 100), 'p': (162, 100, 70), 'e': (255, 232, 150)}

# hanging by its feet, wrapped in its wings, its nose peeping out below
WRAPPED = ['..K...K..',
           '..d...d..',
           '..KK.KK..',
           '.KmlKmdK.',
           '.KmlmKdK.',
           'KmmdlmKdK',
           'KmdmlKmdK',
           'KmdmKlmdK',
           '.KmKflKK.',
           '.KdKfeK..',
           '..K.KK...']
BREATH = WRAPPED[:4] + ['KmmlmKddK', 'KmmdlmKdK', 'KmddmlKdK', 'KmdmKlmdK', '.KmKflKK.'] + WRAPPED[9:]
# the head comes out, ears first
PEEK = ['..K...K..',
        '..d...d..',
        '..KK.KK..',
        '.KmlKmdK.',
        'KmlKdKmdK',
        'KmKpKKpKK',
        'KmKpfKfpK',
        'KmKKffKKK',
        '.KKfeffeK',
        '..KKfKfK.',
        '....KKK..']
HALF = ['......K...K......',
        '......d...d......',
        '......KK.KK......',
        '.......KmK.......',
        '...K...KmK...K...',
        '..KlKKpKKKpKKlK..',
        '.KlmmKpfKfpKmmlK.',
        'KldmdKfffffKdmdlK',
        'KdKdKKefffeKKdKdK',
        'K..K..KflfK..K..K',
        '.......KKK.......']
WAKING = (WRAPPED, BREATH, WRAPPED, BREATH, PEEK, HALF, PEEK, WRAPPED)

# sitting on a cover, wings folded, ears up
SITTING = ['.K.....K.',
           'KpK...KpK',
           'KpfKKKfpK',
           '.KfffffK.',
           'KKKfffKKK',
           'KmKfKfKmK',
           'KmdKlKdmK',
           'KmdlflmdK',
           'KmdKlKdmK',
           '.KK.d.KK.']
BLINK = changed(SITTING, {(2, 4): 'm', (6, 4): 'm'})
STRETCH = ['....K.....K..',
           'K..KpK...KpK.',
           'KK.KpfKKKfpK.',
           'KlK.KfffffK..',
           'KlmKKKfffKKK.',
           'KdmlmKfKfKmK.',
           'KdKmmdKlKdmK.',
           'K.KKmdlflmdK.',
           '....KdKlKdmK.',
           '.....KK.d.KK.']

# front on, six beats: high, up, level, down, low and gathering
FLAPS = [['K...........K',
          'KK.........KK',
          'KmK..K.K..KmK',
          'KmlK.KpK.KlmK',
          '.KmlKfefKlmK.',
          '..KKKflfKKK..',
          '.....KfK.....',
          '......K......'],
         ['.............',
          '.....K.K.....',
          'KKK..KpK..KKK',
          'KmlKKfefKKlmK',
          '.KdmlflflmdK.',
          '..KK.KfK.KK..',
          '......K......'],
         ['.............',
          '.....K.K.....',
          '.....KpK.....',
          'KKKKKfefKKKKK',
          'KlllllflllllK',
          'KdKdKKfKKdKdK',
          'K.....K.....K'],
         ['.............',
          '.....K.K.....',
          '.....KpK.....',
          '..KKKfefKKK..',
          '.KmllKflKllmK',
          'KmdKK.f.KKdmK',
          'KdK.......KdK',
          'KK.........KK'],
         ['.............',
          '.....K.K.....',
          '.....KpK.....',
          '...KKfefKK...',
          '..KmlKflKlmK.',
          '..KmKKfKKmK..',
          '..KdK.K.KdK..',
          '..KK.....KK..'],
         ['.............',
          '.....K.K.....',
          '.K...KpK...K.',
          'KmKKKfefKKKmK',
          'KmdmKflfKmdmK',
          '.KKK.KfK.KKK.',
          '......K......']]


def waking():
    """One bat's eight beats on one canvas, hung by its feet."""
    return on_canvas([drawn(rows, INKS) for rows in WAKING], hung=True)


def colony(places, size, start=0):
    """Bats at (x, y) along one roost, each on its own beat."""
    beats = waking()

    return [placed(size, [(beats[(beat + start + index * 3) % len(beats)], x, y)
                          for index, (x, y) in enumerate(places)]) for beat in range(len(beats))]


def colonies():
    return {
        'cv-bat-one': colony(((0, 0),), (17, 11)),
        'cv-bat-pair': colony(((0, 0), (10, 2)), (27, 13), 2),
        'cv-bat-row': colony(((0, 1), (9, 0), (19, 3), (28, 1)), (45, 14), 1),
        'cv-bat-bunch': colony(((0, 0), (8, 0), (16, 0), (4, 6), (12, 7), (22, 2), (29, 0)), (46, 18), 5),
    }


def cluster():
    """Three on the cover: still, one blinks, one stretches its wing."""
    sitting, blink, stretch = (drawn(rows, INKS) for rows in (SITTING, BLINK, STRETCH))
    out = []
    for left, right in ((sitting, sitting), (blink, sitting), (sitting, stretch)):
        wide = right.width - sitting.width
        out.append(placed((25, 13), [(left, 0, 3), (right, 16 - wide, 2), (sitting, 8, 0)]))

    return out


def flaps():
    return [placed((13, 9), [(drawn(rows, INKS), 0, 0)]) for rows in FLAPS]


def burst(beat, spread):
    """`beat` of the eight the scatter plays once, on a 60 x 48 canvas from the knot's place."""
    wings = flaps()
    out = []
    for index, (across, up) in enumerate(spread):
        x = round(24 + across * beat / 7)
        y = round(35 - up * beat / 7)
        out.append((wings[(beat + index * 2) % len(wings)], x, y))

    return placed((60, 48), out)


SPREAD = ((-23, 16), (-12, 30), (2, 34), (14, 26), (23, 12), (-6, 9))


def scatter():
    return [burst(beat, SPREAD) for beat in range(8)]
