"""The morning's light on the causeway's own plane: the shade every standing thing and every step throws
down to its right, the shaft of light behind the gate, and the first gold on the road.
Run: PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python np_zone_causeway_light.py"""
import numpy as np
from PIL import Image, ImageDraw

from np_art import save

TOP, FOOT = 112, 204
LINE = 172
# the picture's left edge, on ground that lies on the road's line
LEFT = 20
# what lies in shade: water and drowned stone deep jade, the paving its own darker honey, never grey
JADE, HONEY = (14, 62, 66), (98, 74, 42)
# (left, right, the row it stands on, how far its shade falls to the right) of what stands on the walk
CASTS = [(157, 173, 136, 3), (188, 242, 136, 12), (304, 313, 136, 2), (413, 425, 120, 4), (447, 460, 120, 2),
         (496, 560, 120, 4), (562, 578, 120, 5), (556, 596, 120, 14), (656, 690, 120, 8), (912, 936, 136, 4),
         (944, 967, 128, 10), (979, 1001, 128, 0), (999, 1050, 128, 6)]
# a step down to the right leaves the tread under it in shade: (its edge, the tread's row, how far)
STEPS = [(156, 136, 16), (316, 160, 14)]
# what the arches throw on the water under them: (left, right, row, deep)
UNDER = [(184, 246, 172, 9), (272, 296, 172, 8), (562, 676, 172, 11), (1072, 1100, 174, 7), (396, 460, 184, 8),
         (350, 380, 184, 7)]
# the boardwalk's two halves over the drowned embankment, and the row of the light between its planks
DECKS = [(700, 764), (812, 844)]
SLITS = 13


def casts(draw):
    """A cast lies thickest along the foot of what throws it and thins down the paving's edge."""
    for left, right, row, reach in CASTS:
        for down, alpha in enumerate((172, 150, 138, 112, 92, 66, 38)):
            draw.line([(left + 1 + down // 2 - LEFT, row - TOP + down), (right + reach - down * 2 - LEFT, row - TOP + down)],
                      fill=(*HONEY, alpha))

    for edge, row, reach in STEPS:
        for down in range(8):
            draw.line([(edge - LEFT, row - TOP + down), (edge + reach - down - LEFT, row - TOP + down)],
                      fill=(*HONEY, 140 if down < 3 else 104 if down < 6 else 56))


def under(draw, chance):
    """Level strokes, whole at the top, parting toward the light below."""
    for left, right, row, deep in UNDER:
        for down in range(deep):
            share = down / deep
            alpha = 132 if share < 0.4 else 96 if share < 0.75 else 52
            x = left + down * 2 - int(chance.integers(0, 4))
            while x < right + down * 2:
                run = int(chance.integers(12, 30))
                draw.line([(x - LEFT, row - TOP + down), (min(x + run, right + down * 2) - LEFT, row - TOP + down)],
                          fill=(*JADE, alpha))
                x += run + (0 if share < 0.4 else int(chance.integers(2, 7)))


def under_planks(draw):
    """The boardwalk's own shade on the water and the kerb it stands on, a slit of light let through
    between one plank and the next, slanting down to the right."""
    for left, right in DECKS:
        for down in range(18):
            row = 171 + down
            alpha = 128 if down < 11 else 92 if down < 15 else 48
            for x in range(left + 3 + down // 2, right + 6 + down // 2):
                if (x - down // 2 - left) % SLITS not in (0, 1):
                    draw.point((x - LEFT, row - TOP), fill=(*JADE, alpha))


def shadows():
    out = Image.new('RGBA', (1152 - LEFT, FOOT - TOP))
    draw = ImageDraw.Draw(out)
    casts(draw)
    under(draw, np.random.default_rng(3))
    under_planks(draw)

    return out


def shaft(floor, wide=46, lean=0.42):
    """A beam from the top of the screen to the row `floor` it lights, and paler on under the line."""
    high = 216
    reach = int(wide + high * lean) + 8
    rows, columns = np.mgrid[0:high, 0:reach]
    along = columns - rows * lean
    body = (along >= 0) & (along < wide)
    core = (along >= wide * 0.24) & (along < wide * 0.74)
    heart = (along >= wide * 0.38) & (along < wide * 0.56)

    fade = np.round(np.clip((rows - 34) / 60, 0, 1) * 5) / 5
    strength = (body * 24 + core * 26 + heart * 22) * fade
    deep = rows >= LINE
    strength[deep] *= np.clip(1 - (rows[deep] - LINE) / 44, 0, 1)
    # where it strikes the stone, the cap warms
    patch = body & (rows >= floor) & (rows < floor + 5)
    strength[patch] = np.where(core[patch], 128, 76)

    out = np.zeros((high, reach, 4), np.uint8)
    out[..., :3] = (255, 242, 190)
    out[deep, :3] = (200, 250, 224)
    out[..., 3] = np.round(strength).astype(np.uint8)

    return Image.fromarray(out)


# where the first gold of the morning lies on the road, (zone offset, how much of it): the weir has it
# all, the last quay stands in clear light
DAWN = [(-150, 0), (0, 26), (170, 26), (380, 13), (580, 0)]


def dawn():
    left = DAWN[0][0]
    columns = np.arange(DAWN[-1][0] - left)
    out = np.zeros((216, len(columns), 4), np.uint8)
    out[..., :3] = (226, 168, 88)
    out[..., 3] = np.interp(columns + left, [at for at, _ in DAWN], [share for _, share in DAWN]).round()

    return Image.fromarray(out)


if __name__ == '__main__':
    print(save(shadows(), 'dress/cw-shadows.png'))
    print(save(dawn(), 'dress/cw-dawn.png').name)
    print(save(shaft(120), 'dress/cw-beam-span.png').name)
