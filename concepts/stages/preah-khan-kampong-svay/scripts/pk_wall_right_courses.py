"""Which stones of `wall-face-2` the walls of the right end are laid of: (stone, world column, row), and how many columns wider
and rows higher where one is not as painted; `-` before a stone's number for one turned over. The columns here are the road's
own; `on_screen` makes those of the sheets of them."""

# the first column of the painted sheets is this one of the road
WORLD = 3918


def on_screen(stones):
    return [(number, column - WORLD, *more) for number, column, *more in stones]


# the gate's face: what stands to the left of the door from the parapet down, then to its right and under its sill
GATE = [
    (20, 4447, 114, 0, 1), (26, 4448, 134, -4, 1), (47, 4449, 155, -2, 0), (53, 4447, 169, 1, 1),
    (62, 4482, 126), (24, 4471, 154), (35, 4527, 178, 0, 1),
    (28, 4477, 188), (57, 4520, 188), (1, 4511, 206, 4, 2),
    (56, 4447, 183), (72, 4456, 205, 1, 0), (58, 4478, 209, -6, 0), (31, 4524, 222), (29, 4443, 224),
    (20, 4642, 124), (23, 4642, 145, 0, 2), (5, 4641, 170, -8, -3), (26, 4634, 204, 8, 0),
    (48, 4537, 201, 6, 0),
]
# small ones in its wide joints
GATE_CHINKS = [(17, 4478, 124), (32, 4471, 201)]

# the short passage behind the door, round the small one
PASSAGE = [
    (8, 4556, 135), (16, 4587, 136), (29, 4613, 137),
    (65, 4559, 148), (46, 4560, 164), (70, 4561, 178),
    (12, 4611, 147), (1, 4610, 166), (35, 4609, 181),
]

# the far wall of the hall behind the roof, until that falls. What is under it is the scene's own
HALL = [(69, 4648, 112), (-39, 4685, 113), (5, 4722, 111)]

# the wall the road stops at: every second course of it goes on over the hall, whole stones, as where a wall is broken off
END = [
    (-15, 4748, 111), (-62, 4781, 109),
    (-11, 4726, 124), (-74, 4776, 136),
    (38, 4741, 145), (-12, 4760, 142), (-51, 4772, 155),
    (43, 4730, 162),
    (-25, 4743, 180), (10, 4768, 180, 18, 2, True),
    (-13, 4728, 202), (-66, 4798, 203),
    (14, 4743, 221), (40, 4778, 220),
]
