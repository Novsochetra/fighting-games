"""One board in his hand from pose to pose. The painter drew it anew in every picture, its paint a little
further there, and from frame to frame it would seem to boil. So where it stands upright its place is
taken by one of the painter's boards, that of p-walk-c.png, or by a worn one of p-board.png, and the foot
or the fingers before it stay before it. Where it leans it stays as it was painted, whole at every stage
of its wear: no picture of a worn board leans as his does, and none is bent to fit.
"""
from dataclasses import dataclass
from functools import lru_cache

import numpy as np
from PIL import Image, ImageDraw

from np_prow_cut import cut, without_crumbs
from np_prow_inks import INKS
from np_prow_poses import BEATS, POSES

# what one sees through a board that has split open: the sheet's darkest ink
GAP = (*INKS[INKS.sum(1).argmin()].tolist(), 255)
# how far a worn board stands back towards him, to cover the most of the whole one: it is wider
BACK = {'cracked': 1, 'split': 2}


@dataclass(frozen=True)
class Upright:
    # the board's left edge in the painting, what of him is before it, outlined in the painting, how
    # far over the ground it hangs, in the sheet's pixels, or, where all of him is before it, the outlines
    # of the board itself
    left: float
    before: tuple = ()
    lift: int = 0
    under: tuple = ()


def moved(outline, right, down):
    return tuple((x + right, y + down) for x, y in outline)


# the foot he steps out with
STEP = ((230, 494), (230, 410), (254, 410), (254, 433), (260, 448), (266, 460), (268, 466), (290, 466), (304, 469),
        (304, 476), (307, 477), (307, 494))
# the board as he holds it in his swing, outlined in the painting: all else of the picture is he, before it
ASIDE = (((170, 335), (150, 400), (150, 456), (169, 456), (170, 462), (170, 480), (168, 484), (152, 486), (154, 510), (158, 530),
          (162, 556), (162, 575), (166, 590), (170, 605), (174, 620), (178, 635), (181, 644), (184, 645), (184, 658), (240, 660),
          (240, 335)),)
WINDUP = (((412, 335), (394, 400), (396, 456), (417, 456), (419, 466), (418, 480), (415, 484), (402, 485), (402, 500), (410, 511),
           (416, 520), (426, 532), (436, 548), (440, 555), (442, 562), (441, 570), (435, 580), (433, 588), (426, 596), (419, 598),
           (416, 610), (412, 620), (411, 628), (420, 640), (426, 644), (437, 646), (438, 658), (483, 660), (483, 335)),)
HIGHEST = (((668, 335), (648, 390), (638, 436), (641, 446), (654, 448), (655, 455), (655, 470), (650, 475), (643, 476), (641, 480),
            (648, 495), (655, 515), (660, 524), (667, 542), (669, 550), (669, 567), (662, 580), (655, 592), (646, 597), (640, 608),
            (634, 622), (634, 630), (644, 640), (659, 643), (661, 655), (702, 655), (702, 335)),)
BLOW = (((930, 350), (915, 400), (899, 440), (900, 451), (912, 452), (932, 457), (952, 461), (966, 467), (975, 464), (975, 350)),
        ((910, 483), (925, 482), (940, 484), (944, 488), (962, 488), (967, 484), (980, 486), (980, 657), (913, 657), (912, 651),
         (904, 650), (904, 642), (893, 640), (883, 631), (881, 625), (886, 610), (895, 599), (903, 597), (910, 578), (914, 570),
         (914, 555), (905, 542), (895, 533), (881, 528), (881, 505), (893, 503), (903, 504), (908, 500)))
AFTER = (((1205, 345), (1185, 400), (1174, 440), (1174, 463), (1190, 466), (1192, 470), (1189, 490), (1185, 493), (1170, 495),
          (1169, 530), (1176, 538), (1181, 546), (1182, 552), (1200, 563), (1220, 573), (1236, 582), (1256, 582), (1256, 345)),
         ((1187, 577), (1196, 589), (1208, 601), (1224, 617), (1216, 640), (1212, 658), (1189, 658), (1188, 644), (1176, 640),
          (1168, 625), (1170, 612), (1172, 600), (1180, 598), (1184, 590), (1184, 580)))
BACK_AGAIN = (((1450, 335), (1430, 400), (1431, 456), (1447, 457), (1449, 462), (1449, 480), (1446, 485), (1433, 486), (1436, 520),
               (1440, 540), (1445, 552), (1445, 575), (1450, 600), (1456, 620), (1463, 640), (1465, 645), (1465, 658), (1525, 660),
               (1525, 335)),)
UP = (((330, 315), (305, 400), (293, 470), (296, 485), (320, 487), (327, 492), (327, 522), (322, 528), (300, 530), (303, 560),
       (308, 585), (315, 590), (328, 608), (337, 624), (340, 632), (340, 645), (335, 665), (334, 688), (330, 694), (321, 698),
       (322, 712), (328, 740), (331, 760), (344, 766), (347, 770), (347, 787), (430, 790), (430, 315)),)
OVER = (((818, 322), (790, 380), (768, 440), (760, 480), (760, 500), (784, 502), (787, 508), (786, 530), (780, 540), (752, 545),
         (749, 560), (749, 602), (760, 610), (772, 623), (775, 632), (771, 655), (769, 680), (766, 690), (752, 696), (747, 715),
         (748, 745), (752, 758), (764, 766), (775, 772), (775, 787), (890, 790), (890, 322)),)
LOW = (((1325, 318), (1305, 370), (1290, 405), (1287, 420), (1286, 443), (1282, 446), (1282, 468), (1275, 472), (1270, 490),
        (1258, 492), (1255, 510), (1285, 512), (1288, 520), (1287, 545), (1280, 552), (1254, 555), (1254, 562), (1265, 568),
        (1272, 573), (1283, 595), (1296, 620), (1312, 638), (1319, 650), (1322, 670), (1340, 683), (1352, 682), (1390, 600),
        (1390, 318)),
       ((1253, 647), (1267, 650), (1275, 667), (1284, 676), (1303, 682), (1323, 702), (1300, 752), (1292, 785), (1257, 785),
        (1254, 772), (1243, 765), (1233, 755), (1231, 735), (1234, 700), (1244, 693), (1250, 690), (1252, 660)))

UPRIGHT = {
    **{f'idle{place + 1}': Upright(310 + 488 * place) for place in range(3)},
    **{f'walk{4 * row + column + 1}': Upright(243 + 384 * column, () if column else (moved(STEP, 0, 512 * row),))
       for row in range(2) for column in range(4)},
    'aside': Upright(152, under=ASIDE), 'windup': Upright(396, under=WINDUP), 'highest': Upright(636, under=HIGHEST),
    'upright': Upright(294, under=UP), 'over': Upright(750, under=OVER), 'blow': Upright(887, under=BLOW),
    'low': Upright(1240, under=LOW), 'after': Upright(1170, under=AFTER), 'back': Upright(1432, under=BACK_AGAIN),
    'crouch': Upright(147), 'lean': Upright(400), 'run1': Upright(678), 'run2': Upright(944),
    'run3': Upright(1203, (((1190, 600), (1206, 603), (1212, 605), (1213, 612), (1204, 618), (1190, 624)),)),
    'skid': Upright(1443, (((1436, 651), (1436, 630), (1448, 630), (1462, 634), (1470, 640), (1477, 646), (1477, 651)),)),
    'heave': Upright(870, (((866, 432), (889, 432), (892, 437), (891, 456), (887, 461), (866, 461)),)),
    'rise': Upright(1143, (((1140, 431), (1160, 431), (1163, 437), (1163, 456), (1160, 461), (1140, 461)),)),
    'planted': Upright(1420), 'braced': Upright(467), 'leap': Upright(1148, lift=3), 'land': Upright(1430),
}


@lru_cache(maxsize=None)
def pose(name):
    beat = tuple(POSES[one] for one in BEATS.get(name, (name,)))

    return cut(POSES[name], name, beat)


def trimmed(name):
    picture = pose(name)[0]

    return picture.crop(picture.getbbox())


@lru_cache(maxsize=None)
def board(stage=None):
    """The upright board; where a worn one has split open or lost a chip the whole one's place is dark."""
    whole = trimmed('stands')

    return over_gaps(whole, trimmed(stage), BACK[stage]) if stage else whole


def over_gaps(whole, worn, back=0):
    """A worn picture of the board that covers the whole one everywhere, both standing on one line."""
    out = Image.new('RGBA', (max(whole.width + back, worn.width), max(whole.height, worn.height)))
    dark = np.asarray(whole).copy()
    dark[dark[..., 3] > 0] = GAP
    out.paste(Image.fromarray(dark), (back, out.height - whole.height))
    out.alpha_composite(worn, (0, out.height - worn.height))

    return out


def in_cells(name, outline):
    """Which cells of the cut pose have their middle inside an outline given in the painting."""
    figure, _, first = pose(name)
    mask = Image.new('1', (max(x for x, _ in outline) + 1, max(y for _, y in outline) + 1))
    ImageDraw.Draw(mask).polygon(outline, fill=1)
    inside = np.pad(np.asarray(mask), ((0, 1), (0, 1)))
    columns, rows = (np.clip((np.arange(size) + 0.5) * POSES[name].step + begin, -1, most - 1).round().astype(int)
                     for size, begin, most in zip(figure.size, first, inside.shape[::-1]))

    return inside[np.ix_(rows, columns)]


def held(name):
    """The pose without its own board, the board's left edge from the spot, and what of him is before it."""
    figure, (ahead, floor), _ = pose(name)
    where = UPRIGHT[name]
    pixels = np.asarray(figure).copy()
    front = np.zeros_like(pixels)
    for outline in where.before:
        inside = in_cells(name, outline)
        front[inside] = pixels[inside]

    left = round((where.left - POSES[name].at[0]) / POSES[name].step) + ahead
    if where.under:
        for outline in where.under:
            pixels[in_cells(name, outline)] = 0

        return Image.new('RGBA', figure.size), left - ahead, without_crumbs(Image.fromarray(pixels))

    pixels[:, left + board().width // 2 :] = 0
    pixels[: max(0, floor - board().height), left:] = 0

    return Image.fromarray(pixels), left - ahead, Image.fromarray(front)
