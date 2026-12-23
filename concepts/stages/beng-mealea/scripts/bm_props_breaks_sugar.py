"""Palm sugar in its pots, whole and broken, one of the camps' breakables (bm_props_breaks_camp.py)."""
from bm_props_bits import heap, shards, torn
from bm_props_breaks import FRAME
from bm_props_matter import blank, drawn, lay
from bm_props_parts import girt, jar

# a tall-necked pot, wide in the shoulder, and the small one that goes with it
SUGAR_POT = [4.4, 5.2, 4.2, 4, 4.6, 6.6, 8.2, 9, 9.3, 9.3, 9, 8.5, 7.8, 7, 6.2, 5.6, 5.4]
SUGAR_CUP = [3, 3.8, 2.8, 3.4, 4.6, 5.2, 5.2, 4.8, 4, 3.4]
# a cloth over its mouth, tied round the neck, its corners hanging
LID = ('...kkkkk...', '.kkhhoomkk.', 'khhooooommk', 'kohroorormk', '.kmkkkkkmk.', '.kk.....kdk', '.........kk')
LID_INKS = dict(k=('krama', 0.0), h=('lotus', 0.86), o=('lotus', 0.7), m=('lotus', 0.5), d=('krama', 0.4), r=('krama', 0.62))


def sugar_pots():
    """A great pot of palm sugar under its cloth, the small one it is sold by beside it, leaned on it."""
    out = blank(28, 24)
    great, small = jar(SUGAR_POT, 6, base=0.58, gloss=0.26), jar(SUGAR_CUP, 9, base=0.68, gloss=0.2)
    lay(out, great, 0, 24 - great.height)
    lay(out, drawn(LID, LID_INKS), great.width // 2 - 5, 24 - great.height - 4)
    girt(out, 24 - great.height + 3, great.width // 2 - 4, great.width // 2 + 4, 'rope', thick=1)
    lay(out, small, 16, 24 - small.height)

    return out


def sugar_pots_broken():
    out = blank(*FRAME)
    lay(out, torn(jar(SUGAR_POT, 8, base=0.52, gloss=0.2), 7, 5, 4), 8, 13)
    lay(out, heap(18, 6, 3, 'marigold', base=0.44), 25, 24)
    for x, y in ((28, 21), (34, 23), (22, 25)):
        cake = drawn(('.kkkkk.', 'khhhhmk', 'kmmmmdk', '.kkkkk.'), dict(k=('rope', 0), h=('rope', 0.95), m=('rope', 0.66), d=('rope', 0.4)))
        lay(out, cake, x, y)

    return shards(out, ((0, 1), (1, 38), (2, 17)), 29)
