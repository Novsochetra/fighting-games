"""The common myna: brown body, black head, yellow bill and eye patch, a white flash on the wing."""
from pb_life_tools import drawn, placed

INKS = {'K': (20, 14, 16), 'h': (48, 36, 32), 'd': (80, 48, 36), 'm': (122, 78, 50),
        'l': (164, 112, 74), 'w': (248, 240, 220), 'y': (252, 198, 36), 'o': (200, 134, 24)}

SIT = ['.......KKKK...',
       '......KhhhhK..',
       '......KhyKyyyK',
       '......KhhhhKoo',
       '....KKmhhhhK..',
       '..KKmmllmmmK..',
       '.KdmwwmmmmmK..',
       'KdddddwwmmK...',
       'KdKKKKmmmK....',
       'K.....y.y.....',
       '.....yo.yo....']
CALL = SIT[:1] + ['......KhhhhKyy', '......KhyKhKK.', '......KhhhhKyK'] + SIT[4:]
PECK = ['..............',
        '..............',
        '..............',
        '..KKKKKKK.....',
        '.KdmmllmmKKK..',
        'KdmwwmmmmhhhK.',
        'KKddwwmmhhyKhK',
        '.KKKdddmmhhhyy',
        '....KKmmKKKKoK',
        '......y.y...y.',
        '.....yo.yo....']

BODY = ['..........KKK...',
        '.........KhhhK..',
        '....KKKKKhyKyyyK',
        'KKKKdmmmmhhhhKo.',
        'KddddmllmmhKK...',
        '.KKKKKKmmKK.....',
        '......yo........']
WINGS = {
    'up': (['KK.......', 'KdK......', 'KmdKK....', '.KdmdK...', '..KwwmK..', '..KwwwmK.',
            '...KmmmmK', '....KmmmK'], 2, 0),
    'raised': (['KKKK......', 'KddmmKK...', '.KKmwwmmK.', '...KKwwmmK', '.....KKmmK'], 1, 4),
    'level': (['.KKKKKKK..', 'KddmwwmmmK', '.KKKmmmmmK'], 1, 7),
    'down': (['....KmmmmK', '...KmwwmK.', '..KmwwmK..', '.KdmmKK...', 'KddKK.....', 'KK........'], 2, 10),
}
BEAT = ('up', 'raised', 'level', 'down')


def sits():
    return [drawn(rows, INKS) for rows in (SIT, CALL, PECK)]


def flying():
    """Two beats of four, as the flush on a cover plays its eight frames once through."""
    body = drawn(BODY, INKS)
    out = []
    for name in BEAT * 2:
        rows, x, y = WINGS[name]
        out.append(placed((17, 16), [(body, 0, 6), (drawn(rows, INKS), x, y)]))

    return out
