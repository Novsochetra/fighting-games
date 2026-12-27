"""The numbers of the Outer Wall's left end, offsets -150 to 300: the landing over the sluice, the stair, the old gate and the
yard, the raiders' load. Every first column here is an offset of the zone; a column of the painted screen is 330 less."""

# what the ground kit fills there: (first offset, past the last, row of its top, row under its foot)
MASSES = [(-150, -132, 112, 232), (-132, -100, 104, 232), (-100, -68, 120, 232), (-68, -52, 112, 232), (-52, -36, 120, 232),
          (-36, -20, 128, 232), (-20, -4, 136, 232), (-4, 44, 144, 232), (44, 60, 152, 232), (60, 76, 160, 232),
          (76, 108, 184, 232), (108, 288, 192, 232)]

# the long wall: (stone of `wall-face-2`, its first offset, its first row), `-` before a stone's number for one turned over. Left of
# the gate its broken top hides the pale row of the baray's far picture, right of it the wall ends stone by stone
LONG = [
    (26, -42, 87, 0, -1), (8, -5, 90, 1, 2), (-20, -60, 102, 0, 3), (9, -43, 105), (28, 10, 106, 7, 2), (41, 122, 108),
    (-59, -13, 127, 0, 4), (10, 102, 122, 0, 0, True), (-11, 154, 126, -5, -2), (23, 185, 142, 3, 0), (61, 117, 145, 2, 4),
    (-4, 171, 167, -5, 3), (14, 119, 169, 15, 1), (16, 122, 182, 5, 0), (67, 154, 182, -4, 0),
]
# small ones behind them, where a joint is wide
LONG_CHINKS = [(65, -24, 126), (53, 146, 132)]
# how much of the light its colours were painted in still falls on a stone, by the row of its middle: under its top it stands
# back behind the stair
LIGHT_BY_ROW = ((92, 125), (0.8, 0.35))
# moss in its joints: (name, mirrored, offset, row)
LONG_MOSS = [('wide', False, 20, 125), ('short', True, 200, 160)]

# the gate: its first offset and row, and past its last ones
GATE, GATE_PAST = (52, 108), (132, 192)
# the wall's own stones that shut it, between the jambs and behind the shelf
SHUT = [(-72, 65, 119), (71, 87, 119), (-20, 71, 137), (25, 93, 139), (5, 69, 160), (23, 99, 161, 0, 7)]
# the step that lies against its left jamb: first offset and row
STEP_AT_THE_GATE = (44, 152)
# the middle of the four flames before its stones, and how far their light is seen on those
FLAMES, FLAMES_REACH = (93, 152), (24, 18)
# the half of the crown on its lintel: first offset and row
CROWN = (92, 74)

# the walks of the landing, the stair and the yard: (first offset, row, copings with their colour)
STAIR = [
    (-150, 112, (('w', 'grey'),)), (-134, 104, (('f', 'sand'),)), (-100, 120, (('g', 'sand'),)), (-68, 112, (('w', 'sand'),)),
    (-52, 120, (('y', 'sand'),)), (-36, 128, (('-w', 'sand'),)), (-20, 136, (('u', 'sand'),)),
    (-4, 144, (('l', 'sand'), ('z', 'grey'))), (44, 152, (('w', 'sand'),)), (60, 160, (('y', 'sand'),)),
    (76, 184, (('g', 'sand'),)),
]
YARD = (108, 192, (('f', 'sand'), ('q', 'grey'), ('o', 'sand')))
# the face under the landing and the stair, from below. Its first stones reach into the old wall of the landing, course by course
FACE = [
    (68, -150, 223, 5, -4), (11, -46, 212, -8, 1), (-47, -161, 205, 2, -1), (32, -135, 205, 1, 2), (-3, -123, 209, 5, 3),
    (5, -79, 208, 3, -1), (49, -5, 209, -14, 0), (36, 48, 198, -3, 0), (71, -74, 186, -2, 3), (4, -49, 183, 5, 4),
    (39, 3, 183, 9, 0), (6, -174, 172, -2, 5), (57, -73, 171, 4, -1), (25, 48, 173, 5, 4, True), (33, -45, 167, -3, 2),
    (1, 44, 164, -3, -5), (-10, -5, 157, -2, 4), (-45, -176, 144, -1, 1), (-60, -159, 141, 2, -2), (58, -98, 144, 6, 1),
    (43, -44, 148, -1, 2), (44, -102, 133, -4, -4), (65, -54, 130, 1, 3), (70, -36, 139, 2, 0), (45, -67, 124, -3, 3),
    (-51, -168, 118, 3, 0),
]
FACE_CHINKS = [(35, -180, 159), (17, -101, 164), (70, -5, 176), (64, 39, 171), (32, 43, 192)]
# the old road's stones in the yard's earth
ROAD = [(-54, 120, 209), (28, 168, 206), (-25, 214, 211), (16, 250, 210)]
# (name, mirrored, offset of its left, row of its foot)
YARD_GREEN = [('tuft', False, 208, 193)]

# the sluice under the landing: its frame's first offset and row, and the small stones behind it
SLUICE = (-120, 170)
IN_THE_SLUICE = [(8, -112, 197), (67, -96, 197), (38, -111, 183), (1, -93, 182)]

# the ledge over the yard: the middle of its deck, and what it lies on
LEDGE = (140, 144, (('r', 'sand'), ('u', 'sand')))
DECK_MIDDLE, LEDGE_STANDS_ON = 164, []
LEDGE_LIGHT = 0.8

# the earth of `wall-scene-d` that lies on from the painted ground's first column to the left: its box, and that offset
EARTH_BOX, EARTH_PAST = (18, 194, 222, 216), 288

# the raiders' load, 227 to 298: the sledge, and the blocks from below, (name, offset, row, columns wider, how much light it has), and
# the offset past the lowest ones. The turns of its rope: offset and first row of each, down to the sledge. What is behind it
SLEDGE = (227, 180)
LOAD, LOAD_PAST = [
    ('plain', 229, 159, 3, 0.84), ('chipped', 260, 160, 0, 0.84), ('a', 228, 147, -8, 0.92), ('d', 249, 147, 2, 0.92),
    ('roped', 228, 131, 0, 1), ('r', 267, 132, 0, 1),
], 288
ROPES, ROPES_PAST = ((233, 132), (258, 132), (279, 132)), 184
BEHIND = [(44, 261, 178)]
LOAD_CROWN, SLEDGE_MIDDLE = (262, 97), 262
