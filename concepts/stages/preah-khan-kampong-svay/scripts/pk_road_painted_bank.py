"""The stonework east of the bridge, of whole painted stones with sandstone on all that is walked on: the fallen piece of the bridge in
the stream's bed (`road/painted-fallen`), the lone pier (`road/painted-pier`) and the bank that the kiln stands on, with the
painted mouth of its fire (`road/painted-bank`).

    ~/flux3-env/bin/python pk_road_painted_bank.py
"""
import numpy as np

from pk_road_painted_earth import earth
from pk_road_painted_hollow import SHADE_AT
from pk_road_painted_masonry import ROOM, built, laid, walled
from pk_road_painted_own import off_the_key
from pk_road_painted_stones import NOON, toned
from pk_wall_painted_cut import lay_on, solid
from pk_wall_painted_save import save
from pk_wall_painted_stones import grown

FALLEN = ((860, 160, 966, 212), (
    ('b45', 'brown', 930, 193), ('p3', 'sand', 862, 192), ('s78', 'wine', 896, 189, -1), ('s76', 'umber', 896, 173, -3),
    ('w12', 'rust', 926, 184), ('p1', 'rust', 877, 184), ('p7', 'sand', 895, 160),
), (), ((898, 166, 926, 200), (882, 188, 948, 202)))
PIER = ((943, 136, 994, 206), (
    ('l20', 'umber', 947, 147), ('p12', 'wine', 950, 154), ('p11', 'sand', 968, 154), ('p13', 'umber', 950, 166), ('p14', 'rust', 961, 166),
    ('p17', 'brown', 950, 181), ('p15', 'umber', 971, 181), ('p16', 'rust', 950, 195), ('p18', 'umber', 961, 195), ('p10', 'sand', 944, 136, 3),
), (), ((948, 144, 988, 152), (951, 152, 985, 206)))
BANK = ((990, 144, 1152, 216), (
    ('s60', 'umber', 992, 188, 1), ('s70', 'wine', 993, 204, 2), ('w15', 'rust', 1025, 156), ('s58', 'umber', 1025, 169), ('s69', 'wine', 1026, 187, 0, -3),
    ('p29', 'brown', 1026, 199, 1), ('p8', 'umber', 1039, 183), ('p24', 'rust', 1056, 198), ('38', 'umber', 1057, 212),
    ('w16', 'rust', 1077, 156), ('s18', 'umber', 1116, 156, 2), ('s64', 'wine', 1078, 173), ('b76', 'brown', 1100, 174, -9),
    ('s79', 'umber', 1078, 194), ('s61', 'wine', 1124, 191), ('43', 'rust', 1081, 207), ('44', 'umber', 1123, 207, -12),
    ('12', 'umber', 1137, 170, -4), ('20', 'rust', 1137, 191, -8, -4),
), (('3', 991, 176), ('4', 1023, 144), ('6', 1063, 144), ('-1', 1097, 144, 9), ('7', 1135, 160, -1)),
    ((994, 180, 1152, 216), (1026, 148, 1135, 216), (1134, 164, 1152, 216)))
# where the red earth of the road is behind the last stones: from which column and row on, out of which columns of its own picture, the
# next of which is most like its first
EARTH_AT, EARTH_FROM = (1143, 176), slice(80, 89)
# the mouth in its sheet and its first column and row; what is inside it, its embers with so much more red than green; its frame's
# tones by their light
MOUTH, MOUTH_AT, INSIDE, GLOW = (145, 141, 183, 165), (1038, 157), (slice(1, 20), slice(7, 31)), 74
FRAME_AT = (30, 58, 78, 92, 118, 150)
# the dark inside is no darker than the joints of the wall, and lit by its embers, so not as dim as the hollow
DEEP = ((40, 29, 25), (56, 39, 28), (80, 52, 34), (97, 63, 40), (113, 74, 46), (132, 88, 54), (152, 106, 66))


def mouth():
    piece = off_the_key('road-way-parts', MOUTH)
    out, inside = toned(piece, NOON['umber'], FRAME_AT), piece[INSIDE]
    dark = toned(inside, DEEP, SHADE_AT)
    glow = inside[..., 0] - inside[..., 1] > GLOW
    dark[glow] = inside[glow]
    out[INSIDE] = dark

    return out


def with_earth(on):
    """The earth runs in between the ends of the last stones, each with its joint round it, or it would begin on one straight line."""
    column, row = EARTH_AT
    strip = earth()[:, EARTH_FROM]
    place = (slice(row, row + strip.shape[0]), slice(column, column + strip.shape[1]))
    free = ~grown(solid(on), 1)[place]
    on[place][free] = strip[free]

    return on


def bank():
    (left, top, past, foot), stones, slabs, closed = BANK
    on = walled(with_earth(laid(np.zeros((foot + ROOM, past + ROOM, 4)), stones, slabs)), closed)
    column, row = MOUTH_AT

    return lay_on(on, mouth(), column, row)[top:foot, left:past]


if __name__ == '__main__':
    save('painted-fallen', built(FALLEN), 60, 'road')
    save('painted-pier', built(PIER), 60, 'road')
    save('painted-bank', bank(), 60, 'road')
