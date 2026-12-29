"""The hill's long-tailed macaques, twenty two pixels high in warm brown, after chatgpt/macaque:
one head drawn once and set on each body, so the face stays the same in every pose.
"""
from pb_life_tools import changed, drawn, on_canvas, placed

INKS = {'K': (36, 18, 12), 'd': (94, 50, 28), 'm': (134, 76, 36), 'l': (172, 104, 50),
        's': (204, 138, 76), 't': (240, 192, 134), 'e': (22, 10, 6), 'Y': (252, 206, 46),
        'o': (198, 132, 22)}

HEAD = ['...KKKKK...',
        '..KsssssK..',
        '.KslllllsK.',
        '.KlltttlttK',
        'KKKltettetK',
        'KtKltettetK',
        'KKKlttttttK',
        '..KmttdddtK',
        '...KKttttK.',
        '.....KKKK..']
BLINK = changed(HEAD, {(5, 4): 't', (8, 4): 't'})

SIT = ['....................'] * 5 + [
    '.KKK................',
    'KsllK...............',
    'KlKKlK..............',
    'KK.KlK......KK......',
    '....lK....KKllKK....',
    '....lK...KsllllmK...',
    '...KlK..KsllllmttK..',
    '...Kl..KslllllmttK..',
    '..KlK..KsllmmllmtK..',
    '..KlK.KslmKKmlmKlK..',
    '..KlK.KllKlllmKlK...',
    '..KlK.KlKllllKmlK...',
    '..KlK.KlKllllKmlK...',
    '..KmlKKllKlllKmlK...',
    '...KllKmllKKKmKttKK.',
    '....KKKmmKtttKKttttK',
    '.......KKKKKKKKKKKKK']
# the arm up to scratch behind the ear, in two beats
SCRATCH = {(10, 6): 'K', (11, 6): 'K', (9, 7): 'K', (10, 7): 'm', (11, 7): 't', (12, 7): 'K',
           (9, 8): 'K', (10, 8): 'm', (11, 8): 'K', (9, 9): 'K', (10, 9): 'm', (11, 9): 'm',
           (10, 10): 'K', (11, 10): 'm', (12, 10): 'm', (11, 11): 'K', (12, 11): 'm', (15, 11): 't'}
# the banana held to the mouth, peel hanging
BANANA = ['....K', '...YK', '..YYK', '.YYoK', 'YYoK.', 'oKK..']
ARM = ['...KK', '.KKmt', 'KmmmK', 'KKKK.']

WALK_ONE = ['..KKKK.....................',
            '.Kssll.....................',
            'KlK..lK....................',
            'KK....KK...................',
            '......lK...................',
            '.....KlK...................',
            '.....lK....................',
            '.....lK..KKKKKKK...........',
            '.....lK.KsssssssKKK........',
            '.....lKKslllllllllsK.......',
            '.....KllllllmmlmllllK......',
            '......KllmmKsmmllllsK......',
            '......KllmKKssllmKllK......',
            '......sllmKKKKKmllKKmK.....',
            '.....Kllmddd.KllK.KmmK.....',
            '....KllmKKdd..dlK..KmlK....',
            '...sllKK..KdK..KlK..KKmlK..',
            '..KllK....KdK..KlK....KttK.',
            '..KlK.....KlKK.KlKK....KKK.',
            '..KtttK...KttK.KtttK.......',
            '..KKKKK...KKKK.KKKKK.......']
WALK_TWO = ['..KKKK.....................',
            '.Ksllls....................',
            'KlKKKKls...................',
            'KK....Kl...................',
            '......Kl...................',
            '......Kl...................',
            '.....KlK...................',
            '.....KlK.KKKKKKKK..........',
            '.....KlKKsssssssssKK.......',
            '.....KlKsllllllllllsK......',
            '......KlllllmmlmllllK......',
            '......KllmmKsssmlllsK......',
            '.......lllmKKKsdlKllK......',
            '.......lllmKKKddKllsK......',
            '......KllmKddK.KmllsK......',
            '.....KsllmKKdK..KllsK......',
            '....KslmKK.ddK..dllsK......',
            '...KtsmK...ddK...KllK......',
            '...KttK....ddK...KlsK......',
            '...KtK.....KdK...KtttKK....',
            '...KKK.....KKKK..KKKKKK....']
CROUCH = ['..KKK..................',
          '.KsllsK................',
          'KlKK.KsK...............',
          'KK...KlK...............',
          '.....KlK...............',
          '.....lK................',
          '....KlK................',
          '....KK.................',
          '...KlK....KKKK.........',
          '...Kl...KssssssKK......',
          '...Kl.KslllllllllK.....',
          '...KlKsllKKKlllmKlK....',
          '....lKlllllsdllldlK....',
          '....KKdmllllsKllmdK....',
          '.....KKdKllllKllmK.....',
          '.......KlllKKllKK......',
          '......KlllKKllKK.......',
          '.....KlllKKllKd........',
          '......ttKKKllKKK.......',
          '......KttttKttKss......',
          '.......KKKKKKKKKK......']
LEAP = ['...KKKK...........................',
        '.KsssssKK.........................',
        'KsKKKKKlss.........................',
        'KK......KmK.......................',
        '.........KsK......................',
        '..........KmKKKKK.................',
        '...........KKsssssKK..............',
        '...........sslllllllKK............',
        '..........KsllllllllllK...........',
        '..........slllmllmlllllK..........',
        '.........KllldKssssKlllllKKKKKKKK.',
        '......KKKllldKKKKssKKdlllKKKmmsstt',
        '....KtsllllKKdK......KdllllsKKKKtK',
        '...KtsllKdKKKK.........KKKllttttKK',
        '..KttKKsKK.................KKttK..',
        '.KttK.ssK.....................KK..',
        '.KKK.KlK..........................',
        '.....KK...........................']


def head(rows=HEAD):
    return drawn(rows, INKS)


def seated(face=HEAD, spots=None, drop=0):
    body = drawn(changed(SIT, spots or {}), INKS)

    return placed((20, 22), [(body, 0, 0), (head(face), 9, drop)])


def sits():
    """Looking about, a blink, and two beats of a scratch behind the ear."""
    near = seated(spots=SCRATCH)
    far = seated(spots=SCRATCH | {(11, 7): 'm', (10, 6): 't', (12, 6): 'K'})

    return [seated(), seated(BLINK), near, far]


def holding(raised, face=HEAD):
    arm, banana = drawn(ARM, INKS), drawn(BANANA, INKS)

    return placed((21, 22), [(seated(face), 0, 0), (arm, 13, 11 - raised), (banana, 16, 7 - raised)])


def bananas():
    """Holding it, biting, chewing with the fruit lowered."""
    return [holding(0), holding(1, BLINK), holding(0, BLINK), holding(-2)]


def posed(rows, at, face=HEAD):
    body = drawn(rows, INKS)
    size = (max(body.width, at[0] + 11), body.height)

    return placed(size, [(body, 0, 0), (head(face), *at)])


def walks():
    return on_canvas([posed(WALK_ONE, (15, 4)), posed(WALK_TWO, (15, 4))])


def crouches():
    still = posed(CROUCH, (11, 5))
    looking = posed(CROUCH, (11, 5), BLINK)
    low = posed(CROUCH, (12, 6))
    flick = posed(changed(CROUCH, {(1, 1): '.', (2, 0): '.', (3, 0): 'K', (4, 0): 'K', (1, 2): 'K'}),
                  (11, 5))

    return on_canvas([still, looking, low, flick])


def leap():
    return posed(LEAP, (22, 2))


# the groomer's short arm, out to the other's back
REACH = ['KKKKKK..',
         'mmmmmtK.',
         'KKKKKttK',
         '.....KK.']


def turned_away():
    """The one being groomed: its back to the groomer, its tail tucked out of sight, eyes shut."""
    body = drawn(changed(['......' + row[6:] for row in SIT], {(6, 20): 'K'}), INKS)

    return placed((20, 22), [(body, 0, 0), (head(BLINK), 9, 1)])


def grooming():
    """One behind the other, picking through the fur of its back."""
    groomer, blinking, groomed = seated(), seated(BLINK), turned_away()
    reach = drawn(REACH, INKS)
    out = []
    for left, (dx, dy) in ((groomer, (0, 0)), (groomer, (1, 1)), (blinking, (0, 1)), (groomer, (1, -1))):
        out.append(placed((33, 22), [(groomed, 13, 0), (left, 0, 0), (reach, 15 + dx, 11 + dy)]))

    return out
