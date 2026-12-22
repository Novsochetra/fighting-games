"""The white wagtail on the masons' stage: black cap and bib, white face, grey back, its long tail never still, and two
beats of its wings for when somebody comes near."""
import numpy as np
from PIL import Image

INKS = {'k': (28, 27, 32), 'K': (52, 52, 60), 'g': (104, 112, 120), 'G': (140, 149, 154), 'w': (226, 226, 214), 'W': (190, 192, 184),
        's': (150, 150, 146), 'l': (46, 38, 34)}
WIDE, TALL = 21, 14
# it looks to the right; the tail is its own piece, so that it can bob: [rows from the rump, one for each frame]
BODY = (
    '....kkk..',
    '...kkkwk.',
    '...kgwwwkk',
    '..GggkkW.',
    '.GggKkWw.',
    'gGKKwwww.',
    '.KwKswws.',
    '..ssssW..',
    '...l.l...',
    '...l.ll..',
)
BODY_AT = (9, 4)
TAILS = {
    'level': ((9, 9), (8, 9), (7, 10), (6, 10), (5, 10), (4, 11), (3, 11)),
    'down': ((9, 9), (8, 10), (7, 10), (6, 11), (5, 12), (4, 12), (3, 13)),
    'up': ((9, 9), (8, 9), (7, 9), (6, 8), (5, 8), (4, 8), (3, 7)),
}
FLIGHT = {
    'raised': (
        '......KG.......',
        '.....KGw.......',
        '.....KGwk......',
        '.....gGw.kkk...',
        '....ggGGkkwwk..',
        'kKKkgggkKwwwwkk',
        'www.wwwwwwwW...',
        '......sWWs.....',
    ),
    'beaten': (
        '.........kkk...',
        '....gGggkkwwk..',
        'kKKkgGgkKwwwwkk',
        'www.wKGgwwwW...',
        '.....KGwWs.....',
        '.....KGw.......',
        '......Kw.......',
        '......K........',
    ),
}


def drawn(rows, left, top):
    pixels = np.zeros((TALL, WIDE, 4), np.uint8)
    for down, line in enumerate(rows):
        for across, mark in enumerate(line):
            if mark != '.':
                pixels[top + down, left + across] = (*INKS[mark], 255)

    return pixels


def stood(tail):
    pixels = drawn(BODY, *BODY_AT)
    for i, (x, row) in enumerate(TAILS[tail]):
        pixels[row, x] = (*INKS['k' if i else 'K'], 255)
        if row + 1 < TALL and pixels[row + 1, x, 3] == 0:
            pixels[row + 1, x] = (*INKS['w' if i > 1 else 'g'], 255)

    return Image.fromarray(pixels)


def raised(picture, by=2):
    """A tell is drawn three rows down into its cover: this one's feet are to stand on it."""
    out = Image.new('RGBA', (picture.width, picture.height + by))
    out.paste(picture)

    return out


def wagtail():
    perched = [stood(tail) for tail in ('level', 'down', 'up')]
    beats = [Image.fromarray(drawn(FLIGHT[beat], 3, top)) for beat, top in (('raised', 2), ('beaten', 4))]

    pictures = perched + beats
    # its mate on the raiders' heap looks the other way, down the road he comes by
    mate = [raised(picture.transpose(Image.Transpose.FLIP_LEFT_RIGHT)) for picture in pictures]

    return {f'{name}-{i}': picture for name, of in (('wagtail', pictures), ('wagtail-mate', mate)) for i, picture in enumerate(of)}
