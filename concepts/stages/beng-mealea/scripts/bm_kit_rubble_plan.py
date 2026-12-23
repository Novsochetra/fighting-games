"""Where things lie on the field's road, by hand, in the world's own columns and rows."""

# the ochre stones, a few at a time as they fell: (column, row, how far round it)
OCHRE = (
    (2936, 212, 18), (3052, 218, 22), (3178, 204, 20), (3310, 210, 22), (3416, 180, 19), (3566, 172, 18), (3612, 212, 20), (3760, 210, 22),
    (2560, 186, 18), (2690, 204, 20),
)
# a root, from where it goes in to where it comes out: ((column, row), (column, row), how thick)
ROOTS_AT = (
    ((3084, 186), (3140, 232), 4.6), ((3300, 184), (3342, 226), 3.8), ((3338, 140), (3376, 206), 5.2), ((3404, 152), (3424, 214), 3.6),
    ((3570, 154), (3582, 196), 3.6), ((3700, 201), (3722, 226), 3), ((2516, 170), (2540, 214), 4),
)
# ferns in the joints under a walk line: (column, row of its foot, kind, how light)
FERNS_AT = (
    (2912, 206, 0, 3.6), (2990, 214, 3, 3.3), (3126, 200, 1, 3.7), (3262, 206, 2, 3.4), (3388, 164, 3, 3.8), (3478, 214, 1, 3.4), (3582, 168, 0, 3.7),
    (3700, 214, 2, 3.4), (3790, 198, 3, 3.6), (2618, 184, 1, 3.6), (2738, 206, 0, 3.4),
)
# drifts of fallen leaves, against the end of a block or in a dip of the floor: (column, the walk line's row, kind)
DRIFTS = (
    (2898, 184, 0), (3022, 200, 2), (3108, 184, 1), (3356, 136, 3), (3446, 152, 1), (3530, 200, 0), (3642, 200, 2), (3730, 200, 3), (2541, 160, 0),
    (2714, 184, 2),
)
