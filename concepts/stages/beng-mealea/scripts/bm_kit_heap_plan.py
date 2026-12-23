"""Where things lie on the heap's two roads, by hand, in the world's own columns and rows: the court runs from
7080 to 7464, the heap under the fallen roof from 5632 to 5760."""

# (its middle's column and row, half its width and height, its lean): the slabs the court is looked at for
PLACED = (
    (7130, 198, 27, 12, 0.21), (7098, 176, 21, 11, -0.3), (7196, 208, 30, 12, -0.12), (7268, 203, 25, 13, 0.16), (7338, 209, 29, 12, -0.2),
    (7392, 186, 26, 13, 0.24), (7436, 206, 24, 12, -0.14), (5660, 186, 26, 13, -0.2), (5712, 183, 23, 10, 0.1), (5736, 207, 27, 12, -0.12),
)
# loads of the bluer stone: (column, row, how far round it)
BLUE = (
    (7090, 206, 26), (7172, 212, 25), (7232, 196, 21), (7322, 214, 19), (7372, 200, 27), (7424, 172, 22), (7462, 204, 22), (7020, 190, 30),
    (5648, 206, 24), (5700, 160, 20), (5744, 190, 20), (5520, 190, 30), (5560, 90, 34), (5500, 40, 30), (5610, 30, 26),
    (6950, 230, 30), (7520, 180, 34), (7600, 220, 34), (7700, 190, 30),
)
# the warm ones, where the lamps stand
WARM = ((7152, 190, 14), (7252, 190, 14), (7288, 188, 13), (7350, 172, 13))
ROOTS_AT = (
    ((7112, 170), (7150, 224), 3.4), ((7356, 170), (7332, 222), 3.6), ((5650, 154), (5668, 214), 3.4), ((5724, 178), (5750, 218), 2.6),
)
# dry grass that grows out of a joint and bends over the edge: (column, the walk line's row, how many blades, how
# long, which way)
STRAW_AT = (
    (7103, 168, 5, 9, 1), (7168, 184, 3, 6, -1), (7241, 184, 6, 8, 1), (7322, 184, 4, 10, -1), (7387, 152, 3, 6, 1), (7452, 152, 6, 9, -1),
    (5644, 152, 4, 8, -1), (5706, 160, 5, 7, 1),
)
