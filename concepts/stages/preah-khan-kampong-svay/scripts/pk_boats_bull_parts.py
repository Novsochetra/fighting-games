"""The bull cut into parts, all on one canvas: his body without legs and head, one hind leg, one
foreleg, tail, bell, head, ear, tusk and trunk. Numbers are pixels of one cell of the ChatGPT picture.
"""
import numpy as np

from pk_boats_lib import LINE, blank, cut, keyed, lined, mask_of, over, swept

SIZE = (290, 190)
# where the cell of the picture lies on our canvas: room over his head for the lifted trunk
SHIFT = (8, 34)
CELL = (254, 170)
SOLES = 146

HIND = [(39, 74), (45, 62), (60, 58), (68, 58), (69, 86), (79, 87), (83, 95), (83, 107), (81, 113), (80, 122), (81, 131),
        (88, 140), (88, 147), (60, 147), (62, 132), (62, 121), (58, 113), (50, 103), (43, 95), (39, 84)]
FORE = [(134, 60), (140, 56), (146, 66), (151, 76), (153, 88), (151, 98), (147, 108), (142, 118), (136, 128), (132, 134),
        (135, 140), (135, 147), (108, 147), (108, 140), (113, 131), (117, 119), (120, 108), (121, 97), (125, 88), (134, 86)]
TAIL = [(49, 50), (43, 62), (38, 72), (35, 82), (32, 92), (28, 101), (22, 108), (14, 116), (5, 116), (8, 98), (20, 96), (24, 88), (27, 70),
        (32, 60), (40, 51)]
BELL = [(164, 87), (170, 86), (172, 92), (174, 100), (176, 104), (170, 107), (164, 107), (159, 104), (161, 96), (163, 91)]
# the braid his bell hangs from, down from behind his ear
CORD = [(144, 58), (150, 60), (159, 74), (168, 83), (171, 88), (170, 93), (160, 93), (151, 82), (145, 70)]
EAR = [(152, 34), (162, 31), (172, 34), (177, 38), (178, 48), (174, 58), (174, 70), (171, 81), (164, 77), (152, 66), (139, 60), (139, 56),
       (143, 46), (146, 40)]
HEAD = [(152, 36), (164, 29), (172, 25), (188, 25), (212, 40), (222, 74), (222, 84), (190, 84), (184, 79), (172, 79), (168, 82), (160, 74),
        (150, 62)]
TUSK = [(195, 78), (201, 77), (206, 86), (214, 93), (222, 95), (234, 94), (234, 101), (218, 101), (208, 97), (200, 89)]
TRUNK = [(199, 60), (216, 60), (219, 84), (219, 132), (214, 142), (198, 142), (195, 134), (198, 128), (206, 128), (205, 120),
         (201, 104), (199, 96), (199, 84)]
CLOTH = [(60, 27), (74, 27), (74, 30), (129, 30), (129, 27), (143, 27), (143, 30), (156, 30), (156, 47), (133, 47), (133, 85), (70, 85),
         (70, 55), (62, 54), (62, 47), (49, 47), (47, 30), (60, 30)]
UNDER = [(39, 72), (46, 56), (56, 50), (138, 46), (146, 40), (160, 33), (184, 32), (196, 46), (190, 74), (172, 84), (171, 94), (167, 101), (158, 105), (148, 107), (138, 109), (126, 111), (90, 111), (78, 110), (66, 107),
         (54, 104), (46, 99), (41, 88), (39, 78)]


def cell(image, column, row):
    width, height = CELL
    part = image[row * height:(row + 1) * height, column * width:(column + 1) * width]
    # the lower two walkers stand one row higher in the picture than the upper two
    drop = 1 if row else 0
    out = blank(*SIZE)

    return over(out, part, SHIFT[0], SHIFT[1] + drop)


def placed(polygon, dy=0):
    return [(x + SHIFT[0], y + SHIFT[1] + dy) for x, y in polygon]


def mask(polygon, dy=0):
    return mask_of((SIZE[1], SIZE[0]), placed(polygon, dy))


def belly_skin(image):
    """The dark skin between his girths, its rows kept: what shows where a leg has swung away."""
    x, y = SHIFT[0] + 97, SHIFT[1] + 87
    patch = image[y:y + 20, x:x + 14]
    rows = np.clip(np.arange(SIZE[1]) - y, 0, 19)[:, None]
    columns = np.random.default_rng(4).integers(0, 14, (SIZE[1], SIZE[0] // 2 + 1)).repeat(2, 1)[:, :SIZE[0]]

    return patch[rows, columns]


def body_of(image):
    """What shows as a leg swings: his own skin, darker the lower it is, and the belly between."""
    out = blank(*SIZE)
    under = mask(UNDER)
    out[under] = belly_skin(image)[under]
    kept = under & (image[..., 3] > 0)
    for part in (BELL, EAR, HEAD, TUSK, TRUNK):
        kept &= ~mask(part, 1)
    out[kept] = image[kept]
    rows = np.repeat(np.arange(SIZE[1])[:, None] - SHIFT[1], SIZE[0], 1)
    girths = mask([(86, 84), (97, 84), (97, 112), (86, 112)]) | mask([(112, 84), (123, 84), (123, 112), (112, 112)])
    in_shade = kept & ~girths & ~mask([(97, 84), (112, 84), (112, 112), (97, 112)]) & (rows > 82)
    depth = np.clip((rows - 82) / 12, 0, 1)[..., None]
    sunk = out[..., :3] * (1 - depth) + (out[..., :3] * 0.15 + belly_skin(image)[..., :3] * 0.7) * depth
    out[in_shade, :3] = sunk[in_shade].astype(np.uint8)
    dark = mask([(123, 84), (133, 84), (133, 109), (123, 109)])
    out[dark] = belly_skin(image)[dark]
    lined(out, rows < 60)
    above = (rows < 84) & (image[..., 3] > 0)
    for part in (TAIL, EAR, HEAD, TUSK, TRUNK):
        above &= ~mask(part, 1)
    out[above] = image[above]

    return swept(out, 40)


def cradle(image):
    """The timber on his back and his cloth, the two bars drawn on to their ends behind the ear."""
    out = cut(image, mask(CLOTH, 1) & ~mask(EAR, 1))
    left, top = SHIFT[0], SHIFT[1] + 1
    for x in range(142, 172):
        out[top + 30:top + 47, left + x] = image[top + 30:top + 47, left + x - 52]
    out[top + 47:top + 56, left + 60:left + 62] = 0

    return out


def ivory(image):
    """The tusk by its colour, with one pixel of outline and none of the trunk's shade under it."""
    near = mask(TUSK, 1)
    bright = near & (image[..., 0] > 165) & (image[..., 1] > 112) & (image[..., 2] > 50)
    grown = bright.copy()
    for axis, step in ((0, 1), (0, -1), (1, 1), (1, -1)):
        grown |= np.roll(bright, step, axis)
    out = cut(image, grown & near)
    out[grown & near & ~bright] = LINE

    return swept(out, 30)


def braid(image):
    """The braid by its colour, with its dark line, so that it hangs over whichever foreleg is under it."""
    near = mask(CORD, 1)
    red, blue = image[..., 0].astype(int), image[..., 2].astype(int)
    grown = near & (red > 120) & (red - blue > 66)
    bright = grown.copy()
    for axis, step in ((0, 1), (0, -1), (1, 1), (1, -1)):
        grown |= np.roll(bright, step, axis)
    out = cut(image, grown & near)
    out[grown & near & ~bright] = LINE

    return swept(out, 30)


def under_tusk(trunk, whole):
    """The trunk where the tusk lay over it, from the skin a little further down it."""
    bare = whole & (trunk[..., 3] == 0)
    for y, x in sorted(zip(*np.nonzero(bare)), reverse=True):
        if SHIFT[1] + 76 < y < SHIFT[1] + 104 and SHIFT[0] + 200 < x < SHIFT[0] + 218:
            trunk[y, x] = trunk[y + 12, x]

    return trunk


def parts():
    image = keyed('pk-elephant')
    first, third = cell(image, 0, 0), cell(image, 0, 1)

    trunk = cut(first, mask(TRUNK) & ~mask(TUSK))

    return {
        'body': body_of(third),
        'cloth': cradle(third),
        'hind': cut(third, mask(HIND, 1)),
        'fore': cut(first, mask(FORE)),
        'tail': cut(third, mask(TAIL, 1)),
        'bell': cut(third, mask(BELL, 1)),
        'cord': braid(third),
        'ear': cut(third, mask(EAR, 1)),
        'head': swept(cut(third, mask(HEAD, 1) & ~mask(EAR, 1)), 40),
        'tusk': ivory(third),
        'trunk': swept(under_tusk(trunk, mask(TRUNK)), 30),
        'whole': third,
    }
