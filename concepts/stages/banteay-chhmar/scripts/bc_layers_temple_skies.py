"""The skies of the walk into the dark: pewter with a peach band, steel over rose-gold, deep teal over
bronze, and at totality indigo-teal with burning amber all round. Flat steps, no blend; the place of the
sun (118, 68) stays clear of cloud, as code draws it there.
"""
import numpy as np

from bc_art import pieces
from bc_layers_temple_kit import canvas, flipped, image, lifted, noise, put, ramped, sky
from bc_layers_temple_read import asked

SUN = (118, 68)
PEWTER = [(0, (118, 134, 142)), (12, (130, 145, 151)), (25, (143, 156, 160)), (40, (157, 168, 168)),
          (54, (172, 181, 176)), (67, (190, 194, 181)), (78, (212, 204, 182)), (88, (228, 208, 178)),
          (99, (238, 216, 178)), (112, (224, 210, 184)), (128, (196, 200, 186))]
STEEL = [(0, (60, 82, 106)), (13, (68, 92, 115)), (27, (78, 102, 125)), (41, (91, 115, 134)), (54, (110, 128, 142)),
         (65, (136, 143, 146)), (74, (166, 154, 145)), (82, (194, 168, 144)), (90, (214, 183, 145)),
         (99, (230, 200, 154)), (111, (212, 184, 150))]
TEAL = [(0, (44, 77, 98)), (15, (51, 88, 108)), (30, (60, 100, 117)), (44, (71, 113, 125)), (58, (85, 126, 131)),
        (70, (94, 128, 124)), (80, (120, 140, 124)), (89, (150, 150, 120)), (98, (180, 158, 114)),
        (108, (204, 170, 112))]
TOTAL = [(0, (36, 57, 82)), (18, (41, 65, 89)), (36, (48, 75, 97)), (53, (58, 86, 104)), (67, (76, 98, 106)),
         (78, (112, 110, 98)), (87, (160, 126, 86)), (96, (204, 148, 80)), (105, (234, 176, 90)),
         (115, (248, 202, 114)), (128, (250, 214, 136))]
TEAL, TOTAL = ([(row, lifted([colour], 1.12)[0]) for row, colour in stops] for stops in (TEAL, TOTAL))
# body in shade, body, lit, edge toward the sun
CLOUDS = {
    'gallery': [(142, 156, 160), (166, 177, 176), (196, 200, 188), (224, 220, 198)],
    'yard': [(74, 96, 118), (96, 116, 132), (140, 144, 144), (196, 176, 152)],
    'heart': [(40, 70, 88), (56, 90, 102), (104, 128, 118), (190, 160, 112)],
    'sanctuary': [(36, 58, 78), (58, 78, 88), (132, 106, 80), (232, 168, 88)],
}


def streak(width, tall, ramp, seed):
    """A long thin cloud: flat foot, a low uneven back, ends that run out to a pixel."""
    values = np.zeros((tall, width, 4), np.uint8)
    share = np.sin(np.linspace(0, np.pi, width)) ** 0.7
    back = np.maximum(share * tall * (0.45 + 0.55 * noise(width, 11, seed)), 1).round().astype(int)
    lift = (np.sin(np.linspace(0, np.pi, width)) * 1.6 * noise(width, 31, seed + 1)).round().astype(int)
    for x in range(width):
        foot = tall - lift[x]
        top = max(foot - back[x], 0)
        for y in range(top, foot):
            down = (y - top) / max(back[x], 1)
            tone = 3 if y == top else 2 if down < 0.42 else 1 if down < 0.78 else 0
            values[y, x] = (*ramp[tone], 255)

    return image(values)


def cloud(index, ramp):
    return ramped(pieces(asked('clouds'), smallest=40)[index], ramp, (0.24, 0.55, 0.85))


def clouds(zone, width, marks):
    """`marks`: (x, foot row, number of the lead's cloud or (width, height) of a streak, turned round)."""
    out = canvas(width)
    for index, (x, foot, kind, turned) in enumerate(marks):
        ramp = CLOUDS[zone]
        piece = streak(*kind, ramp, 40 + index) if isinstance(kind, tuple) else cloud(kind, ramp)
        # the layer drifts and comes round, so what crosses one side goes on at the other
        for at in (x, x + width):
            if at >= width:
                continue

            put(out, flipped(piece) if turned else piece, at, foot)

    return out


GALLERY_CLOUDS = [(-40, 40, (150, 9), 0), (176, 30, (120, 7), 0), (214, 58, 4, 0), (244, 60, 5, 1), (330, 88, (170, 8), 0),
                  (382, 46, 0, 0), (440, 74, 1, 0), (520, 96, 3, 1), (12, 92, (90, 6), 0), (210, 98, (110, 6), 0),
                  (470, 28, (130, 8), 0)]
YARD_CLOUDS = [(-30, 34, (170, 10), 0), (190, 52, (190, 9), 0), (20, 96, (140, 7), 0), (216, 88, 0, 0), (300, 100, (150, 7), 0),
               (420, 40, (120, 8), 0), (170, 26, 9, 0), (376, 74, 1, 1), (470, 90, 2, 0)]
HEART_CLOUDS = [(150, 40, (180, 8), 0), (-40, 104, (150, 7), 0), (180, 96, (170, 7), 0), (390, 84, (130, 7), 0), (356, 30, 8, 0),
                (440, 108, (110, 6), 0), (20, 30, (90, 5), 0)]
TOTAL_CLOUDS = [(-50, 92, (180, 8), 0), (150, 86, (200, 9), 0), (60, 102, (170, 7), 0), (250, 100, (190, 8), 0),
                (330, 80, (110, 6), 0), (0, 112, (120, 5), 0), (210, 112, (150, 5), 0)]


def layers():
    glow = (*SUN, 74, 30)

    return {
        'gallery-sky': sky((448, 216), PEWTER, 3, 4, glow), 'gallery-clouds': clouds('gallery', 620, GALLERY_CLOUDS),
        'yard-sky': sky((448, 216), STEEL, 5, 4, (*SUN, 64, 24)), 'yard-clouds': clouds('yard', 600, YARD_CLOUDS),
        'heart-sky': sky((448, 216), TEAL, 7, 4, (*SUN, 52, 20)), 'heart-clouds': clouds('heart', 600, HEART_CLOUDS),
        'sanct-sky': sky((448, 216), TOTAL, 9, 3, (*SUN, 46, 14)), 'sanct-clouds': clouds('sanctuary', 560, TOTAL_CLOUDS),
    }
