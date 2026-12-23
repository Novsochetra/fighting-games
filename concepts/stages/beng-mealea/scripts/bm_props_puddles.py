"""Water left lying in the worn places of a floor, seen edge on: it fills the hollows between two paving
stones, so its foot is as uneven as they are, and it holds a smear of the light that stands over it."""
import numpy as np

from bm_props_matter import blank

WATER = dict(moat='water_moat', field='water_moat', heap='water_blue', **{'pass': 'water_flood'})
# how deep the water is, column by column: a step at each joint of the paving, a sliver at both ends
DEPTHS = {
    28: '1223344455554443444433322211',
    42: '112233344445555544333344455555444433332221',
}
# what stands over it: (ink, light, its columns, how far down it reaches), by zone and width
SMEARS = {
    ('moat', 28): ('water_moat', 0.86, (8, 11), 4),
    ('field', 28): ('water_moat', 0.8, (7, 9), 3),
    ('field', 42): ('water_moat', 0.8, (28, 31), 4),
    ('pass', 28): ('water_flood', 0.84, (9, 12), 4),
    ('pass', 42): ('lamp', 0.62, (12, 15), 5),
    ('heap', 28): ('water_blue', 0.72, (17, 19), 4),
}
# per frame: where the long glint starts, the short one's column, how wide the drip's ring has opened
BEATS = ((0, 0, 0), (1, 0, 1), (0, 1, 2))


def water(width, zone):
    """The still water: bright along its top, its body calm, a dark lip under it."""
    out = blank(width, 5)
    for x, depth in enumerate(map(int, DEPTHS[width])):
        out.ink[:depth, x] = WATER[zone]
        out.light[:depth, x] = np.array([0.66, 0.52, 0.42, 0.32, 0.26])[:depth]
        out.light[depth - 1, x] = 0.12 if depth > 1 else 0.36

    ink, light, (left, right), long = SMEARS[zone, width]
    for x in range(left, right):
        for y in range(1, min(long, int(DEPTHS[width][x]) - 1)):
            if (x + y) % 3:
                out.ink[y, x], out.light[y, x] = ink, light - 0.1 * y

    return out


def glint(out, row, left, long, light=1.0):
    solid = ~np.isnan(out.light[row, left:left + long])
    out.light[row, left:left + long][solid] = light

    return out


def puddle(width, zone):
    """Three frames: one glint shifts and one ring opens, the rest lies still."""
    frames = []
    for shift, second, ring in BEATS:
        out = glint(water(width, zone), 0, width // 6 + shift, 8)
        glint(out, 1, width // 6 + 5 + shift, 3, 0.7)
        glint(out, 1, width * 3 // 4 + second, 3, 0.86)
        middle = width * 5 // 9
        if ring:
            for x in (middle - ring * 2, middle + ring * 2):
                glint(out, 1, x, 1 + ring // 2, 0.78)
        else:
            glint(out, 0, middle, 1, 1.0)

        frames.append(out)

    return frames
