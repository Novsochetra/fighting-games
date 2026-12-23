"""What the villagers left for the spirits of the place: small, whole, and nobody's to break."""
import numpy as np

from bm_props_bits import cord
from bm_props_flowers import garland
from bm_props_matter import blank, drawn, lay, put
from bm_props_parts import shaded
from bm_props_shapes import stone, turned
from bm_props_wood import board, upright


STICKS = (6, 9, 12)


def smoke(out, x, top, beat):
    """One thread of incense smoke, drifting with the beat."""
    for step in range(top):
        column = round(x + np.sin((step + beat * 4) / 3.2) * (0.4 + step / 9))
        if (step + beat) % 5 < 4 and 0 <= column < out.width:
            y = top - 1 - step
            out.light[y, column], out.ink[y, column] = 0.95 - step / top * 0.4, 'iron'

    return out


def incense(beat=0):
    """Three sticks in a tin of ash."""
    out = blank(18, 30)
    tin = turned([6, 6.6, 6, 6, 6, 5.6, 5], 3, base=0.6)
    for i, x in enumerate(STICKS):
        top = 13 + (i % 2) * 2
        cord(out, (x, top), (x, 24), 'rust_cloth', 0.6)
        out.light[top, x], out.ink[top, x] = 0.7, 'flame'
        if i != 1:
            smoke(out, x, top, beat + i)

    put(out, tin, 'bronze', 9 - tin.shape[1] // 2, 23)

    return out


ROOF = ('......kk......', '.....khok.....',
        '....khhook....', '...khoomok....', '..khhoommok...', '.khooommmdok..', 'khhooommmddok.', 'kkkkkkkkkkkkkk')
WOOD = dict(k=('new_timber', 0.05), h=('krama', 0.9), o=('krama', 0.66), m=('krama', 0.5), d=('krama', 0.36))


def spirit_house():
    """A little roofed house on a post, a light inside it and flowers under its eaves."""
    out = blank(24, 46)
    put(out, upright(board, 6, 18, 5, base=0.54), 'new_timber', 9, 28)
    put(out, stone(16, 5, 6, base=0.5, wear=0), 'stone', 4, 41)
    put(out, board(24, 5, 7, base=0.66), 'new_timber', 0, 25)
    put(out, stone(16, 13, 8, base=0.44, corner=0, wear=0), 'rust_cloth', 4, 13)
    out.light[16:25, 9:15], out.ink[16:25, 9:15] = 0.44, 'lamp'
    out.light[17:21, 10:14] = 0.62
    for x in (5, 17):
        put(out, upright(board, 3, 13, x, base=0.66), 'new_timber', x - 1, 13)

    lay(out, drawn(ROOF, WOOD), 5, 1)
    put(out, board(24, 5, 9, base=0.62), 'krama', 0, 8)

    return garland(out, (4, 14), (20, 14), 3, 3.4)


# one hand of bananas on its side, every finger bent out of the one stalk, their tips still green
HAND = ('.........kk..', '........kssk.', '....kkkkhssk.', '..kkhhhhyysk.', '.khhyyyyydkk.', 'gyydkkkkhhyk.', '.kkkhhhhyydk.', '.ghhyyyyddkk.',
        '..kkkkkhhydk.', '...ghhyyydk..', '....kkkkkk...')
HAND_INKS = dict(k=('marigold', 0.0), h=('marigold', 1.0), y=('marigold', 0.8), d=('marigold', 0.55), g=('leaf', 0.6), s=('earth', 0.42))


def tray():
    """A hand of bananas, a green coconut and incense on a footed bowl."""
    out = blank(25, 30)
    for x in (11, 14, 17):
        cord(out, (x, 1 + x % 2), (x, 12), 'rust_cloth', 0.6)
        out.light[1 + x % 2, x], out.ink[1 + x % 2, x] = 0.7, 'flame'

    nut = turned([2, 4, 5, 5.8, 6, 5.8, 5, 4], 4, base=0.56, gloss=0.2)
    put(out, nut, 'leaf', 12, 9)
    put(out, np.array([[0.95, 0.9, 0.8]]), 'lotus', 16, 9)
    lay(out, drawn(HAND, HAND_INKS), 0, 7)
    foot = turned([10.6, 11.4, 10.6, 8.6, 5, 3.4, 3, 3, 3.6, 5, 6.6, 7.6, 7.6], 6, base=0.58, gloss=0.1)
    put(out, foot, 'bronze', 1, 17)
    out.light[18, 3:22] = 0.95

    return shaded(out, (2, 20, 23, 21), 0.14)


# rice steamed in a folded leaf: three faces, a strip of palm tied round, the rice showing where one is open
CAKE = ('....kk....', '...khok...', '..khhomk..', '..khoomk..', '.khhoommk.', '.ksrsrsrk.', 'khhooommdk', 'khooommmdk', '.kkkkkkkk.')
OPENED = ('...ww....', '..wwwr...', '.kwwwrk..', 'khkwrkok.', 'hhokkoomk', 'khooommdk', '.kkkkkkk.')
CAKE_INKS = dict(k=('leaf', 0.06), h=('leaf', 0.78), o=('leaf', 0.6), m=('leaf', 0.44), d=('leaf', 0.3), s=('straw', 0.9), r=('straw', 0.5),
                 w=('lotus', 0.95))
# the tray they are on, edge on, woven of palm so that green cakes stand off green ground
TRAY = ('khhhhhhhhhhhhhhhhhhhhhhhhhhhhk', 'kolololololololololololololok.', '.kkmmmmmmmmmmmmmmmmmmmmmmkkk..')
TRAY_INKS = dict(k=('rope', 0.0), h=('rope', 0.96), l=('rope', 0.74), o=('rope', 0.5), m=('rope', 0.34))


def rice_cakes():
    """Two tied up, one opened for whoever comes, on a flat tray."""
    out = blank(30, 14)
    lay(out, drawn(TRAY, TRAY_INKS), 0, 11)
    lay(out, drawn(CAKE, CAKE_INKS), 10, 2)
    lay(out, drawn(CAKE, CAKE_INKS), 1, 3)

    return lay(out, drawn(OPENED, CAKE_INKS), 20, 5)
