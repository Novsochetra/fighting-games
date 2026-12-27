"""The rice sacks of this road, whole and burst, drawn by hand in one tan cloth: lit by the low sun at the right, tied
with a red cord, and the burst one torn open at its foot, its rice run out before it.
"""
from pk_people_lib import closed_line, picture
from pk_props_lib import ink

LINE = ink('241612')
INKS = {'K': LINE, 'a': ink('4d3827'), 'b': ink('6f5438'), 'c': ink('95744a'), 'd': ink('b99561'), 'e': ink('d6b881'), 'f': ink('ecd8a8'),
        'r': ink('5e2c20'), 'R': ink('94472c'), 'm': ink('35231a'), 'n': ink('553c28'), 'w': ink('e9dcb4'), 'h': ink('fbf3d6'), 'y': ink('b9a57c')}

WHOLE = """
.......KK..KK.K.......
......KedKKeeKeK......
......KcedcedcdK......
.......KcdbdecK.......
........KcbdcK........
.......KrRRRRRK.......
.......KrrRRRRK.......
......KbcbdcdddK......
.....KbccdbddeddK.....
....KbbccddcdeeedK....
...KabbccddddeeeedK...
..KabbcccdddeeffeeK...
..KabbccdcddeffffeeK..
.KaabbccddddeefffeeK..
.KaabbcccdddeeefeeedK.
.KaabbcccddddeeeeeddK.
KaaabbcccdddddeeeeddK.
KaaabbccccdddddeedddcK
KaaabbcccccddddddddccK
KaaabbbccccdddddddcccK
KaaaabbbcccccddddccccK
.KaaabbbbcccccccccccbK
.KaaaabbbbbcccccccbbK.
..KaaaaabbbbbbbbbbbaK.
...KKaaaaaaaaaaaaaKK..
.....KKKKKKKKKKKKK....
"""

BURST = """
.................KKKKKKK..............
.............KKKKddeeeedKKK...........
..........KKKccddeefffeeeddKK.........
........KKabccdddeeefffeeedddKK...KK..
.......KdKabbccdddeeeeeeeddddcKK.KeeK.
......KdnmKabbccddddeeedddddccRrKedcK.
......KcnmmKabbcccddddddddccccRrcdedK.
.....KKdnmmKaabbcccccddddccccbRRdbcdK.
....wwhwnmmmKaabbbcccccccccbbbRrKdcdK.
..wwhhhwwnmmKaaabbbbbbbbbbbbbaKK.KdcK.
.wwhhwwwwywnKaaaaaaaaaaaaaaaaKK...KK..
.ywwwywwwwywyKKKKKKKKKKKKKKKK.........
"""


def sack():
    return picture(WHOLE, INKS)


def torn_sack():
    """Its rice lies in the open, so the line that goes about the cloth goes about the heap as well."""
    burst = picture(BURST, INKS)
    closed_line(burst, LINE)

    return burst
