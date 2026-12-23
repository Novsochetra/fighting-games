"""What the Thorn Bearer's shove leaves in the air: streaks that dart on from between the thorns, light over steel so they
stand out against pale stone too, and the dust his hind foot kicks up behind him."""
import numpy as np

from bm_raider_inks import CLEAR
from bm_raider_thornman_parts import STAGE

KEY = dict(s='steel', w='cream', l='skin_light')
BROAD = '''
.......wwwwww......
..ssswwwwwwwwww....
sssswwwwwwwwwwwwwww
...sssssssswww.....
'''
SLIM = '''
.....wwwwwww....
.sswwwwwwwwwwww.
...ssssssww.....
'''
LOW = '''
...wwwwwwww
sssswww....
'''
PUFF = '''
..w......ww......
.......wwwww.....
...ww..wwwwwl....
..wwww.wwllwl.w..
..wwlwl.lllwww...
w..wllwwwllwwww..
.wwwwllwwwwwllww.
wwwllllllwwllllwl
.llll.lllllll.ll.
'''
# the same dust as he stands still: it hangs where he kicked it, thinner and higher
WISPS = '''
....ww...........
..wwwwl....ww....
...ll.....wwwl...
w..........ll..w.
..ww..w..........
.wwwl...wwl..ww..
..ll.....l..wwwl.
.............ll..
'''
# where each has its left top pixel as the hurdle is at the end of his arms
DARTS = ((SLIM, 45, 57), (BROAD, 43, 45), (SLIM, 43, 32), (BROAD, 41, 18), (LOW, 40, 4))


def in_the_air(*drawings):
    light = STAGE.empty()
    for drawing in drawings:
        drawn = STAGE.painted(*drawing, KEY)
        light = np.where(drawn != CLEAR, drawn, light)

    return light


def left_behind():
    return in_the_air(*DARTS, (PUFF, -46, 8))


def hanging():
    return in_the_air((WISPS, -56, 11))
