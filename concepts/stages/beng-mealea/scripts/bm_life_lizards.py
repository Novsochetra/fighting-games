"""The monitor lizard on her block: still, tasting the air, crawling."""
import numpy as np
from PIL import Image

from bm_inks import EARTH, IRON, KRAMA, LOTUS, MARIGOLD, ROOT, STRAW
from bm_life_grid import grid, key, placed, ringed

MONITOR = key(**{
    '1': EARTH[0], '2': EARTH[1], '3': EARTH[2], '4': STRAW[3], '5': STRAW[4], 'h': EARTH[3], 'H': EARTH[4], 'b': ROOT[2],
    'c': LOTUS[1], 'e': MARIGOLD[4], 't': KRAMA[2],
})
LONG = (54, 17)

# the light lies along her back; under it bands of yellow scales, and a paler belly
TRUNK = '''
    ............................HHHh....
    ...........HHHHHHh.......hHH3e1HHhh.
    ...HHHHHHHHh4h34hhHHh.hHHh333h3333hH
    HhHhh4h33h34h33h43h4hhHHhh4333322222
    .3h34h33h53h33h53h33h43h43bbbbbbbb..
    ...34334334334h33433433433bb........
    .....3bb333333333bb33333b...........
    .........bbbbbbbbbbb................
'''
TAILS = (
    '''
    ................
    ............hHhh
    .......hh4hhh4h3
    ..hhhh4333343322
    h333222.........
    ''',
    '''
    hh..............
    .h3hh.......hHhh
    ..3h34h33h43h4h3
    ....222222222222
    ................
    ''',
    '''
    ................
    ............hHhh
    hhh343h34h3h4h33
    ..22222222222222
    ................
    ''',
)
# one leg through a step, its hip over the fourth column: far ahead, under her, pushing off, lifted and bent
LEG = (
    '..3333....|....3333..|......333.|.......ccc',
    '..3333....|...333....|...333....|...3ccc...',
    '..3333....|.3333.....|333.......|3cc.......',
    '..3333....|...3333...|...333cc..|..........',
)
AHEAD, UNDER, BEHIND, LIFTED = range(4)
STANDS = (BEHIND, AHEAD, UNDER, UNDER)
TONGUES = ('', 'tt', 'tt.t|..t.|...t')
def leg(pose, tones):
    return grid(LEG[pose].replace('|', '\n'), {'3': MONITOR[tones[0]], 'c': MONITOR[tones[1]]})


def swayed(picture, phase):
    """The wave that runs through her from her head to the tip of her tail as she goes: her shoulders and
    her hips rise in turn, and the tail carries it on, wider and wider."""
    pixels = np.asarray(picture)
    out = np.zeros_like(pixels)
    for column in range(pixels.shape[1]):
        back = (picture.width - 1 - column) / picture.width
        slide = round((0.85 + 1.6 * max(0, back - 0.62) / 0.38) * np.sin(phase - back * 7.6))
        out[:, column] = np.roll(pixels[:, column], slide, axis=0)

    return Image.fromarray(levelled(out))


def levelled(pixels):
    """No single column stands out of her back, or lies in it."""
    top = (pixels[..., 3] > 0).argmax(axis=0)
    for column in range(1, pixels.shape[1] - 1):
        left, here, right = top[column - 1:column + 2]
        if here < min(left, right):
            pixels[here, column] = 0
        elif here > max(left, right):
            pixels[here - 1, column] = pixels[here, column]

    return pixels


def monitor(tail, legs, tongue=0, lift=0, phase=None):
    """Tail, trunk and four legs, `legs` in the order near hind, near fore, far hind, far fore."""
    trunk = placed((50, 17), [(grid(TAILS[tail], MONITOR), 0, 5), (grid(TRUNK, MONITOR), 12, 4 - lift)])
    trunk = trunk if phase is None else swayed(trunk, phase)
    spots = ((18, '3c'), (32, '3c'), (22, '22'), (35, '22'))
    near_hind, near_fore, far_hind, far_fore = [(leg(pose, tones), x, 10) for pose, (x, tones) in zip(legs, spots)]
    beast = ringed(placed((50, 15), [far_hind, far_fore, (trunk, 0, 0), near_hind, near_fore]), IRON[0], EARTH[1])
    if tongue:
        beast = placed(LONG, [(beast, 0, 0), (grid(TONGUES[tongue].replace('|', '\n'), MONITOR), 49, 7 - lift)])

    return placed(LONG, [(beast, 0, 0)])


def pictures():
    still = [monitor(0, STANDS), monitor(0, STANDS, lift=1), monitor(0, STANDS, 1), monitor(0, STANDS, 2)]
    # each fore leg goes with the hind leg of the other side
    crawl = [monitor(2, [(step + part) % 4 for part in (2, 0, 0, 2)], phase=step * np.pi / 2) for step in range(4)]

    return {'monitor': still, 'monitor-crawl': crawl}
