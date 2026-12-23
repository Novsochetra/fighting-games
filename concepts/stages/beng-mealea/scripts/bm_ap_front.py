"""Her head from the front, as she turns from one side to the other: the painter drew none. It is his three quarters
brought round by hand, so she keeps the face she has: the same fringe from the same parting, her eyes half shut, the
near half of her as he drew it, and the far one with its eye, its cheek in the shade and its curtain of hair as broad
as they are seen from there. Read as the maps of bm_ap_faces."""
import numpy as np

from bm_ap_inks import CLEAR, FACE_INKS, HAIR_INKS

INK = {**dict(zip('01234567', HAIR_INKS)), **dict(zip('abcdef', FACE_INKS)), '.': CLEAR}
# the middle of her face is this pixel of the map
MIDDLE = (26, 34)
FRONT = [
    '...........000000000000000000000000', '..........066662222222222202112332220', '.........66644322222221112023211133222',
    '.......66522223222211122332023222123320', '.......532222222111222332220223322112320',
    '......62222222212222332222202222322212120', '......222222211222332222211102222322212120',
    '.....32222221222232222211222011222322131220', '....622222223332322211122233222122232223120',
    '...66222222226333221222233222322122322223120', '...66624233262222311223332220232122232123120',
    '...65664633622222111232222230cb02122231234120', '..025666665622223312222222310edb0124432425420',
    '..62226666646223602262222330aeeb0314542445420', '..6332466664666660362566333aceeedb04544445440',
    '..422256666466660065266523ccaffeedb05444254420', '.03222522663666604622225cecaffeedbb04444143420',
    '.0322242266332230222222cecbfffeedcb01432123120', '0632223226322221022222220ccafffeeedcb032123120',
    '06322232262222201222222cecafffeeeedcb032123210', '06222242262223301122221ceeafffeeeeedcb32123210',
    '062222422622223011222cdebbfffeeeeeedcb32123210', '02221242262222201122bceeaeeffeeeeeedcb32123210',
    '0222124236222220123bceebeeeffeeeeeeddc02123210', '0222124336222220122100001eeefeee10000dcb023210',
    '0222124336222201203100bb001eeec001bb00cb023210', '0212124145222201200cccccbbceeecdbbcccccb023210',
    '02121231543222020ccaaaaabbceeecebbaaaabb02.210', '01121231642222010cbdddddbceeeeccdddddccb02.2.0',
    '.112124164222230c000000000ceeecb0000000b0..2', '..121.4164222220cc0ee10001ececce10001ecb0',
    '..121.4164.22220ccdee12421ececcec12421bb0', '...21.4164...220ccccbbbbbbceeedcbbbbbbcb0',
    '...2...16.....20cddeeeeeeeeeeecdeeeeedcb0', '.......16......0cdeeeeeeeeeeeecdeeeeedcb0',
    '.......1.......0cdeefffeeeeeeecdeeeeedcb0', '...............0cdefffffeeeeefcdeeeeedcb0',
    '...............0cdefffffeeeeefbdeeeeedcb0', '................0cdeffffeeedfeabeeeedcb0',
    '................0cdeffffeeec3c3beeeedcb0', '................0ccdeffeeeeecbcdeeedcb0',
    '................0ccdeeeeeeeeeeeeeeedcb0', '.................0cddeeeeecbbbbceedcb0',
    '.................0ccddeeea333333bedcb0', '..................0cddeeeeabccbaedcb0', '...................0cddeeeecbbceddcb0',
    '....................0ccddeeeccdddcb0', '.....................0ccddeedddccb0', '......................00ccdddccb00',
    '........................00cccc00', '..........................0000',
]
# where her flower lies from there
FLOWER = (-18, -17)
# clear rows over it, for the round of her skull (bm_ap_round)
ABOVE = 4


def front():
    """Her head from the front without the flower, and where in it the middle of her face is."""
    grid = np.full((len(FRONT) + ABOVE, max(map(len, FRONT))), CLEAR)
    for y, row in enumerate(FRONT, start=ABOVE):
        for x, letter in enumerate(row):
            grid[y, x] = INK[letter]

    return grid, (MIDDLE[0], MIDDLE[1] + ABOVE)
