"""What lies on the log raft of the Old Moat's ferry: a small coil at one end, the ferryman's water jar and a great coil of
spare rope at the other. Called by sp_zone_raft_logs.py.
"""
ROPE = [(226, 196, 138), (172, 136, 88), (98, 74, 52)]
# the ferryman's water jar, row by row from its lip: (its first and last column from the middle, tones left to right)
JAR = [(-3, 3, 0), (-2, 2, 2), (-2, 2, 1), (-4, 4, 0), (-5, 5, 0), (-6, 6, 0), (-6, 6, 1), (-6, 6, 1), (-6, 6, 1), (-5, 5, 1), (-5, 5, 2), (-4, 4, 2), (-3, 3, 2)]
CLAY = [(238, 188, 124), (206, 136, 84), (164, 96, 64), (112, 68, 56), (62, 62, 72)]


def put(out, x, y, colour):
    if 0 <= y < out.shape[0] and 0 <= x < out.shape[1]:
        out[y, x] = (*colour, 255)


def coil(out, x, y):
    for dx, height in enumerate((2, 3, 4, 4, 4, 3, 2)):
        for dy in range(height):
            put(out, x + dx, y - dy, ROPE[(dx + dy) % 3])


def jar(out, middle, walk):
    for row, (first, last, deep) in enumerate(JAR):
        y = walk - len(JAR) + row
        for x in range(first, last + 1):
            across = (x - first) / (last - first)
            tone = deep * 0.6 + across * 3.2 + (0.8 if across < 0.12 else 0) - (0.9 if 0.15 < across < 0.35 and row < 8 else 0)
            put(out, middle + x, y, CLAY[max(0, min(4, round(tone)))])

    # a band of cord round its neck, and the coconut dipper on its lip
    for x in range(-2, 3):
        put(out, middle + x, walk - len(JAR) + 2, ROPE[abs(x) % 2 + (x > 0)])

    for x, y, tone in ((2, -1, 3), (3, -1, 4), (3, 0, 4), (4, -2, 2), (5, -3, 2), (6, -4, 1)):
        put(out, middle + x, walk - len(JAR) + y, CLAY[tone])


def great_coil(out, middle, walk):
    # spare rope laid down in rings, its end over the side of the heap
    for row, half in enumerate((3, 5, 6, 7, 7, 6)):
        for x in range(-half, half + 1):
            twist = (x + row * 2) % 4
            tone = 2 if twist == 3 or x == half else 0 if twist < 2 and x < half * 0.4 else 1
            put(out, middle + x, walk - 6 + row, ROPE[tone])

    for x in (-1, 0, 1):
        put(out, middle + x, walk - 6, ROPE[2])

    for i in range(5):
        put(out, middle - 8 - i, walk - 1 - (i % 3 == 1), ROPE[i % 2])
