"""The three raiders' paintings cut into the pieces their frames are put together from. Every polygon
is in the painting's own coordinates; what a piece hid is painted in from what lies beside it."""
import numpy as np

from sp_raiders_painting import copy_over, inside, painting, piece, rect, without_glare

DARK = (30, 20, 28, 255)
CLOTH = (24, 20, 34, 255)


def fill(art, polygon, colour, over_clear=False):
    where = inside(polygon)
    if not over_clear:
        where &= art[..., 3] > 0

    art[where] = colour


HOD_HEAD = [(404, 158), (478, 158), (478, 118), (530, 78), (622, 78), (660, 118), (660, 176), (648, 264), (606, 270),
            (584, 262), (556, 244), (516, 214), (504, 232), (472, 214), (456, 240), (404, 218)]
HOD_ARM = [(264, 208), (330, 204), (336, 300), (350, 290), (372, 256), (420, 252), (440, 280), (446, 380), (404, 392),
           (300, 376), (250, 344), (250, 268), (262, 240)]
HOD_BODY = [(436, 236), (478, 212), (512, 206), (560, 232), (604, 250), (650, 262), (700, 300), (700, 420), (884, 380),
            (890, 540), (700, 540), (650, 540), (690, 604), (660, 618), (640, 642), (600, 650), (560, 650), (470, 636),
            (400, 612), (356, 608), (310, 600), (320, 566), (392, 470), (462, 370), (476, 300), (462, 262), (436, 250)]
HOD_BASKET = [(100, 16), (484, 16), (484, 236), (520, 330), (440, 640), (330, 660), (100, 660)]
HOD_LEGS = [(340, 590), (720, 590), (900, 1016), (180, 1016)]


def hodman():
    art = painting('sp-hodman_00001_.png')

    basket = piece(art, HOD_BASKET)
    # what the arm hid: bricks over the rim, the rim itself, the wicker under it
    copy_over(basket, (248, 176, 344, 240), (-96, 0))
    copy_over(basket, (344, 176, 440, 240), (-192, 0))
    copy_over(basket, (440, 176, 488, 240), (-248, 0))
    copy_over(basket, (248, 240, 336, 296), (-88, 0))
    copy_over(basket, (336, 240, 440, 296), (-176, 0))
    copy_over(basket, (240, 296, 336, 408), (0, 112))
    basket[piece(basket, HOD_BODY)[..., 3] > 0] = DARK
    fill(basket, rect(336, 296, 540, 660), DARK)
    fill(basket, rect(440, 224, 540, 660), DARK)

    legs = piece(art, HOD_LEGS)
    fill(legs, rect(340, 590, 720, 656), CLOTH)

    return {'basket': basket, 'body': piece(art, HOD_BODY, less=[HOD_ARM]), 'head': piece(art, HOD_HEAD),
            'hold': piece(art, HOD_ARM), 'legs': legs, 'spilt': piece(basket, rect(100, 236, 340, 660))}


SHORE_HEAD = [(230, 48), (308, 48), (322, 80), (330, 38), (462, 36), (472, 112), (458, 150), (446, 200), (398, 200),
              (366, 190), (350, 166), (330, 148), (318, 118), (290, 136), (230, 136)]
SHORE_ARM = [(196, 206), (244, 206), (272, 230), (290, 262), (290, 322), (272, 372), (240, 394), (244, 440), (258, 482),
             (302, 520), (314, 590), (314, 610), (280, 620), (208, 612), (196, 560), (190, 520), (160, 480), (126, 450),
             (110, 400), (118, 356), (134, 296), (158, 256), (174, 224)]
SHORE_HELD = [(520, 232), (700, 340), (1010, 340), (1010, 580), (496, 580), (496, 404), (536, 404), (536, 300)]
SHORE_LEGS = [(174, 640), (210, 604), (600, 604), (660, 1016), (60, 1016), (60, 720), (174, 700)]
SHORE_TIP = [(696, 340), (1010, 340), (1010, 530), (696, 530)]


def shore_beam(art):
    """the whole timber: the length by its iron band, and two more lengths of it behind that one, each
    as far down as the timber slopes"""
    beam = piece(art, SHORE_TIP)
    wood = beam[40:70, 88:107].copy()
    for back, down in ((19, 3), (38, 6), (57, 9)):
        beam[40 + down:70 + down, 88 - back:107 - back] = wood

    return beam


def shorer():
    art = painting('sp-shorer_00001_.png')

    body = piece(art, rect(56, 140, 536, 840), less=[SHORE_ARM, SHORE_HEAD, [(172, 700), (240, 612), (296, 612),
                                                                          (296, 850), (56, 850), (56, 700)]])
    body[inside([(498, 560), (540, 560), (540, 850), (498, 850)])] = 0
    body[inside([(496, 396), (540, 396), (540, 580), (496, 580)])] = 0
    # the side of his vest and his belt, behind the arm
    fill(body, [(170, 204), (292, 204), (292, 500), (226, 500), (216, 420), (190, 300)], (58, 30, 28, 255), True)
    copy_over(body, (240, 232, 296, 440), (56, 0))
    fill(body, [(168, 496), (292, 486), (292, 640), (176, 640)], CLOTH, True)
    copy_over(body, (240, 472, 296, 520), (72, 0))
    copy_over(body, (184, 480, 240, 520), (128, 0))
    fill(body, rect(168, 568, 300, 588), (150, 88, 44, 255), True)
    fill(body, rect(168, 588, 300, 600), (72, 38, 28, 255), True)

    legs = piece(art, SHORE_LEGS)
    fill(legs, rect(290, 600, 500, 830), CLOTH)

    return {'head': piece(art, SHORE_HEAD), 'arm': without_glare(piece(art, SHORE_ARM)), 'body': body, 'beam': shore_beam(art),
            'held': piece(art, SHORE_HELD), 'legs': legs, 'seat': piece(legs, [(168, 604), (420, 604), (420, 760), (168, 760)]),
            'hand': piece(art, [(556, 484), (664, 484), (664, 562), (556, 566)])}


HAUL_HEAD = [(424, 98), (518, 94), (522, 62), (560, 40), (622, 42), (676, 88), (676, 132), (668, 190), (650, 242),
             (600, 240), (574, 216), (540, 206), (518, 180), (514, 130), (480, 128), (424, 120)]
HAUL_NEAR = [(318, 178), (400, 178), (412, 240), (392, 300), (332, 328), (300, 332), (296, 362), (258, 356), (256, 384),
             (246, 412), (260, 440), (244, 468), (262, 492), (270, 540), (258, 584), (206, 588), (156, 560), (164, 480),
             (130, 446), (130, 420), (168, 406), (160, 330), (178, 284), (196, 250), (240, 238), (280, 214)]
HAUL_FAR = [(600, 228), (642, 290), (654, 400), (674, 460), (744, 508), (804, 600), (800, 640), (776, 690), (690, 660),
            (630, 580), (580, 500), (562, 470), (566, 440), (590, 420), (598, 330)]
HAUL_HOOK = [(786, 632), (960, 632), (960, 824), (780, 824), (800, 700)]
HAUL_BODY = [(350, 128), (440, 122), (520, 130), (560, 210), (606, 222), (606, 440), (560, 476), (500, 470), (500, 500),
             (560, 520), (520, 590), (430, 600), (370, 580), (340, 592), (268, 592), (268, 420), (296, 330)]
HAUL_LEGS = [(286, 540), (560, 516), (640, 600), (690, 680), (690, 800), (760, 1016), (100, 1016), (286, 700)]
ROPE_ON_LEGS = [(276, 540), (296, 616), (330, 672), (364, 704), (420, 726), (490, 728), (550, 704), (610, 664),
                (660, 624), (720, 600)]


def along(points, reach):
    """where the painting lies within `reach` of a line"""
    ys, xs = np.mgrid[0:128, 0:128] * 8 + 4
    near = np.zeros((128, 128), bool)
    for (x0, y0), (x1, y1) in zip(points, points[1:]):
        dx, dy = x1 - x0, y1 - y0
        t = np.clip(((xs - x0) * dx + (ys - y0) * dy) / (dx * dx + dy * dy), 0, 1)
        near |= np.hypot(xs - x0 - t * dx, ys - y0 - t * dy) < reach

    return near


def hauler():
    art = painting('sp-hauler_00001_.png')
    clean = art.copy()
    rope = along(ROPE_ON_LEGS, 17)
    free = inside(rect(396, 690, 548, 760))
    clean[rope & (clean[..., 3] > 0)] = CLOTH
    clean[rope & free] = 0

    body = piece(art, HAUL_BODY, less=[HAUL_NEAR, HAUL_HEAD])
    fill(body, [(330, 176), (410, 170), (420, 330), (300, 340), (296, 300)], (26, 24, 34, 255), True)
    copy_over(body, (320, 248, 408, 328), (0, 88))
    copy_over(body, (336, 192, 408, 248), (0, 160))

    legs = piece(clean, HAUL_LEGS)
    fill(legs, [(282, 540), (560, 516), (560, 600), (282, 600)], CLOTH)

    return {'head': piece(art, HAUL_HEAD), 'near': piece(art, HAUL_NEAR), 'far': piece(art, HAUL_FAR),
            'hook': piece(art, HAUL_HOOK), 'body': body, 'legs': legs,
            'coil': piece(art, [(384, 128), (500, 128), (508, 300), (470, 448), (384, 440), (440, 320), (430, 200)])}
