"""The mesa in the Ravine's gorge that the old city's highest roof stands on (`sp_zone_ravine_roof.py`), in place of
the painted one there: out of the same painting (`sp_zone_ravine_gorge.py`), one mesa's sunlit side and another's
shaded one, both turned round so that the sun is on its left like everything else's, down to the valley's floor.
"""
import numpy as np
from PIL import Image, ImageDraw

from sp_art import snapped
from sp_layers_west_kit import seam_between

SCENE = 'sp-scene-ravine'
SKY = np.array([236, 236, 220], float)
# (columns, first row) of the painting that each side is, and the line it stands out over, from its cap down
LIT = (68, 205), 22, [(68, 24), (101, 25), (102, 41), (113, 50), (127, 57), (147, 60), (149, 84), (162, 99), (180, 106), (205, 112)]
SHADED = (175, 269), 31, [(269, 34), (243, 36), (242, 48), (222, 60), (211, 63), (211, 75), (203, 84), (188, 93), (175, 97)]
TALL, OVERLAP = 74, 14
# (left, top, right, bottom) of what the painting has standing before them, and the clean rock laid there
NEARER = [(66, 38, 78, 60), (68, 57, 118, 108), (224, 78, 243, 110), (246, 62, 270, 124)]
FACE, FACE_WIDE, FACE_TALL = (213, 64), 11, 27
CREAM = (117, 30)
HEAT, SHARE = np.array([214, 230, 226], float), 0.14
# where it goes in the painting: its left edge and first row, and the rim before it: (first column, last row over it)
AT, RIM = (107, 25), [(250, 66), (290, 62)]
PLAIN = [np.array(tone, float) for tone in ((226, 214, 186), (206, 208, 190), (176, 198, 200))]


def shaded_face(values, x, y):
    """one clean stretch of the painted cliff said again, slipping along at every bed"""
    left, top = FACE
    rock = values[top + (y - top) % FACE_TALL, left + (x + y // 7 * 5) % FACE_WIDE]
    # its buttresses, each with a side turned from the sky's light, a little aside at every bed
    across = (x + (0, 1, 1, 2, 1, 0)[y // 6 % 6]) % 23
    shares = {0: 1.1, 1: 1.1, 8: 0.84, 9: 0.84, 10: 0.88, 14: 1.1, 19: 0.84, 20: 0.84, 21: 0.88, 22: 0.88}

    return rock * shares.get(across, 1.0)


def cleaned():
    values = snapped(SCENE)[0].astype(float)
    clean, chance = values.copy(), np.random.default_rng(3)
    end, step = CREAM
    for left, top, right, bottom in NEARER:
        lit_from = end - 20
        for y in range(top, bottom):
            # the last lit buttress gives way to the shaded face bed by bed
            lit_from += int(chance.integers(-2, 3)) if y % 4 == 0 else 0
            for x in range(left, right):
                if bottom < NEARER[1][1] + 4:
                    # its upper scree runs on
                    clean[y, x] = values[y, x + 13]
                elif left == NEARER[1][0] and x >= lit_from:
                    clean[y, x] = values[y, x + step]
                else:
                    clean[y, x] = shaded_face(values, x, y)

    return clean


def side(values, part):
    (left, right), top, line = part
    mask = Image.new('L', (values.shape[1], values.shape[0]))
    ImageDraw.Draw(mask).polygon([*line, (line[-1][0], values.shape[0]), (line[0][0], values.shape[0])], fill=255)
    solid = np.asarray(mask).copy()
    solid[np.sqrt(((values - SKY) ** 2).sum(axis=2)) < 44] = 0
    solid[top + 26:][np.asarray(mask)[top + 26:] > 0] = 255
    out = np.dstack([values, solid])[top:top + TALL, left:right]

    return out[:, ::-1]


def run_out(values, chance):
    """no level line where it meets the plain: shelves of it run out into the light, thinner and thinner"""
    tall, wide = values.shape[:2]
    for y in range(tall - 14, tall):
        sunk = (y - tall + 14) / 14
        x = 0
        while x < wide:
            long = int(chance.integers(8, 34))
            if chance.random() < 0.15 + 0.85 * sunk:
                tone = PLAIN[int(chance.integers(0, 2)) if x < wide * 0.55 else int(chance.integers(1, 3))]
                spot = values[y, x:x + long]
                spot[spot[:, 3] > 0, :3] = tone
                if chance.random() < sunk - 0.3:
                    spot[...] = 0

            x += long


def mesa():
    """its cap on row 8"""
    values = cleaned()
    lit, shaded = side(values, LIT), side(values, SHADED)
    seam = seam_between(lit[:, -OVERLAP:], shaded[:, :OVERLAP])
    keep = np.arange(OVERLAP)[None] < seam[:, None]
    middle = np.where(keep[..., None], lit[:, -OVERLAP:], shaded[:, :OVERLAP])
    out = np.concatenate([lit[:, :-OVERLAP], middle, shaded[:, OVERLAP:]], axis=1)
    out[..., :3] = out[..., :3] * (1 - SHARE) + HEAT * SHARE
    run_out(out, np.random.default_rng(6))

    return out


def nearer(values):
    """scrub, dry grass and the red rims, which stand before the far rock"""
    light, red, blue = values[..., :3].mean(axis=2), values[..., 0], values[..., 2]

    return (light < 112) | (red - blue > 98) | (abs(red - blue) < 26) & (light < 178)


def laid_in(values, sky):
    """put in the painting behind all that is nearer; `sky` is where nothing was painted"""
    rock = mesa()
    left, top = AT
    right, foot = min(left + rock.shape[1], values.shape[1]), top + rock.shape[0]
    here = rock[:, :right - left]
    shown = (here[..., 3] > 0) & (sky[top:foot, left:right] | ~nearer(values[top:foot, left:right]))
    for column, row in RIM:
        shown[row - top:, column - left:] = False

    values[top:foot, left:right][shown] = here[shown][:, :3]
    sky[top:foot, left:right] &= ~shown


def run_on(values, box, first):
    """the mesa and the light scree under it in the place of what stands in the box, down to the dark slope there;
    `first` is the column of the painting's own first one"""
    rock = mesa()
    left, top, right, bottom = box
    for x in range(left, right):
        for y in range(top, round(bottom - (x - left) * 0.29)):
            row, column = y - AT[1], x - first - AT[0]
            seen = row < rock.shape[0] and rock[row, column, 3] > 0
            values[y, x, :3] = rock[row, column, :3] if seen else values[y, x - (right - left) - y % 5, :3]
