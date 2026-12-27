"""Which stones of `wall-face-2` every wall of the painted screen is laid of: (stone, column, row), `-` before a stone's
number for one turned over. Whoever moves a stone keeps the joints at one to three pixels: `pk_wall_painted_check.py` names
every place where the dark between them is five pixels wide."""

GREAT = [
    # its foot, partly behind the stair and the raiders' load
    (15, -90, 182), (16, -58, 181), (67, -32, 181), (38, -11, 181), (4, 8, 169), (40, -92, 168), (33, -48, 167), (32, -5, 167),
    (43, -89, 150), (74, -47, 148), (12, 14, 152), (25, 31, 150),
    (16, -92, 138), (45, -92, 121), (46, -66, 135), (53, -50, 138), (1, -75, 121), (37, -54, 122),
    (69, -40, 123), (36, -3, 121),
    (52, -25, 107), (-65, -8, 106), (57, 9, 105), (-41, 34, 104),
    (70, -20, 98), (29, -6, 94), (14, 21, 93),
    (-44, -22, 79), (15, 19, 80), (38, -21, 64), (-41, -2, 61),
]
STUMP = [(69, 161, 86), (35, 197, 87), (65, 197, 97)]

# before the tunnel. Under the copings, down to the row the game's raiders leap from: 136, beside the hole 144 and 152
ROOF = [
    (15, 139, 126), (-40, 173, 126), (47, 217, 126),
    (17, 271, 134), (38, 284, 133), (20, 302, 131), (37, 323, 125), (47, 347, 125), (67, 371, 124),
]
# what stands to the left of the door
JAMB = [(25, 139, 139), (71, 139, 161), (1, 140, 181)]
# the rampart's right end, course by course in and out by a pixel or two; `None` is the cracked block of `wall-edges-3`
PIER = [(5, 391, 119), (None, 393, 146), (14, 389, 165), (66, 385, 178)]

# the breach right of the pier, under its four walks: the last stones of each course go into the gate's old face
BREACH = [
    (34, 499, 158), (49, 450, 202), (11, 466, 183), (25, 516, 184), (52, 542, 189), (-14, 417, 215), (68, 517, 205),
    (15, 519, 219), (46, 537, 169),
]
# one that has come down on its second walk
FALLEN = (45, 450, 177)

# the tunnel's far wall, as `pk_wall_painted_find.py` found it, but for its broken top in the hole
FAR = [
    (8, 140, 185), (15, 171, 185), (67, 203, 185), (8, 223, 185),
    (46, 140, 171), (45, 155, 171), (53, 172, 170), (38, 184, 170), (37, 202, 171), (68, 226, 173),
    (15, 140, 159), (64, 172, 157), (67, 215, 159), (35, 235, 163),
    (40, 140, 146), (34, 184, 145), (40, 213, 146),
    (29, 140, 136), (8, 140, 124), (35, 168, 136), (67, 171, 124), (16, 188, 133), (56, 192, 124), (25, 213, 127),
    # behind the lamp, the smallest: none of them is lit from end to end
    (29, 255, 187), (38, 254, 172), (64, 273, 173), (70, 284, 186), (17, 298, 186), (57, 284, 170), (67, 311, 185),
    (-37, 308, 170), (5, 332, 171), (8, 362, 185), (46, 362, 171), (1, 376, 171),
    (-16, 257, 161), (53, 256, 148), (65, 268, 147), (20, 284, 149), (70, 307, 162), (53, 307, 149), (37, 321, 157),
    (29, 317, 147), (68, 345, 159), (64, 366, 158), (67, 344, 146), (53, 365, 146), (38, 378, 146), (35, 377, 161),
    # behind the pier
    (52, 395, 146), (17, 396, 162),
    (71, 283, 129), (16, 310, 136), (56, 310, 127), (-71, 336, 128), (25, 361, 126), (12, 384, 131),
    # its broken top in the hole: a step down from the left, a small one in the middle, a step up to the sunk coping
    (12, 239, 118), (53, 253, 125), (45, 265, 122), (35, 237, 137), (-29, 256, 138),
]
