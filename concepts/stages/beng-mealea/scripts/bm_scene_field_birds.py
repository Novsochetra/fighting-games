"""The Rubble Field's own birds, letter by letter: a pair of hornbills that beat their way through the gold air
between the giants, small and so far into the haze that no bill of theirs is taken for a thing thrown, and the drongo with his two long tail wires who sits on whatever is highest."""
import numpy as np
from PIL import Image, ImageDraw

from bm_inks import HAZE, INDIGO, IRON, MARIGOLD, OLD_TIMBER
from bm_life_dove_rows import DEEP, LEVEL, LOWERED, RAISED, RECOVERED, SPREAD
from bm_life_grid import grid, key, parted, placed, ringed
from bm_scene_field_tones import DARK_BARK, FAR_TRUNK, GIANT

# d and w dark feathers, W their sheen, h and m the white bar of the wing, T and t the tail, n the neck, y and Y
# the bill and the casque on it, e the eye
hazed = lambda ink, share: tuple(np.round(np.asarray(ink) * (1 - share) + np.array(HAZE['field']) * share))
HORNBILL = key(
    d=GIANT[1], w=GIANT[2], W=GIANT[4], h=FAR_TRUNK[6], m=FAR_TRUNK[3], T=FAR_TRUNK[5], t=GIANT[2],
    n=hazed(MARIGOLD[4], 0.5), y=hazed(MARIGOLD[2], 0.42), Y=hazed(MARIGOLD[4], 0.34), e=GIANT[0], k=GIANT[0],
)
FAR = {**HORNBILL, 'W': HORNBILL['w'], 'w': HORNBILL['d'], 'h': HORNBILL['m']}
BODY = '''
    ....................YYy....
    ..................kkkYYy...
    TTTtTTTddwwwwwwnnnkeYYYYYy.
    TTtTTTTddwwwwwwwnnnkyyyyyyy
    .TTtTT.ddddwwwwww....kk.yy.
    .........ddddddd...........
'''
FLIGHT = (28, 24)
# a beat: the wing, its left upper corner, how much further forward the far one is, how the body rides on it
BEATS = (
    (RAISED, (7, 1), 4, 2), (SPREAD, (5, 5), 4, 1), (LEVEL, (5, 8), 3, 0), (LOWERED, (10, 11), 3, 0), (DEEP, (11, 11), 3, 0),
    (RECOVERED, (4, 3), 2, 1),
)


def hornbill(wing, spot, ahead, rise):
    x, y = spot
    bird = placed((28, 21), [(grid(wing, FAR), x + ahead, y), (grid(BODY, HORNBILL), 0, 9)])
    bird = parted(bird, grid(wing, HORNBILL), spot, HORNBILL['d'])

    return placed(FLIGHT, [(bird, 0, rise)])


DRONGO = key(b=INDIGO[0], B=INDIGO[1], s=INDIGO[3], e=OLD_TIMBER[6], k=IRON[0], w=IRON[2])
SITS = (
    '''
    ........b.......
    .......bBb......
    ......bBBebk....
    ......bsBBbkk...
    .....bBsBb......
    ....bBBsBb......
    ...bBBsBb.......
    ..bBBBBb........
    .bBBbbk.k.......
    bBb.............
    ''',
    '''
    ................
    ........b.......
    .......bBb......
    ......bBBebk....
    ......bsBBbkk...
    ....bBBsBb......
    ...bBBsBb.......
    bbbBBBBb........
    BBBbbbk.k.......
    ''',
    '''
    .......b........
    ......bBb.......
    ....kbeBBb......
    ...kkbBBsb......
    ......bBsBb.....
    ....bBBsBb......
    ...bBBsBb.......
    ..bBBBBb........
    .bBBbbk.k.......
    bBb.............
    ''',
)


# the two wires of his tail, a racket at the end of each, as (column, row) from the bird's upper left corner: they trail
# behind him, and swing as he flicks it
WIRES = (
    (((1, 9), (-2, 12), (-6, 14)), ((2, 10), (0, 14), (-3, 18))), (((0, 8), (-3, 10), (-7, 11)), ((1, 9), (-2, 13), (-5, 16))),
    (((1, 9), (-1, 13), (-4, 17)), ((2, 10), (2, 15), (0, 20))),
)
LEGS, PLACE = (7, 9), (10, 0)


def drongo(text, wires):
    bird = placed((28, 24), [(ringed(grid(text, DRONGO), DARK_BARK[0], INDIGO[2]), *PLACE)])
    draw = ImageDraw.Draw(bird)
    for way in wires:
        places = [(x + PLACE[0], y) for x, y in way]
        draw.line(places, fill=(*DRONGO['B'], 255))
        x, y = places[-1]
        draw.rectangle((x - 1, y, x, y + 2), fill=(*DRONGO['b'], 255))

    # he stands clear of his perch
    for x in LEGS:
        draw.line([(x + PLACE[0], 10), (x + PLACE[0], 13)], fill=(*DRONGO['k'], 255))
        draw.point((x + PLACE[0] + 1, 13), fill=(*DRONGO['k'], 255))

    return bird


BIRDS = {
    **{f'field-hornbill-{i}': lambda beat=beat: hornbill(*beat) for i, beat in enumerate(BEATS)},
    **{f'field-drongo-{i}': lambda text=text, wires=wires: drongo(text, wires)
       for i, (text, wires) in enumerate(zip(SITS, WIRES))},
    # the one on the lookout's cane, turned about: his tail hangs clear of the krama
    **{f'field-drongo-west-{i}': lambda text=text, wires=wires: drongo(text, wires).transpose(Image.Transpose.FLIP_LEFT_RIGHT)
       for i, (text, wires) in enumerate(zip(SITS, WIRES))},
}
