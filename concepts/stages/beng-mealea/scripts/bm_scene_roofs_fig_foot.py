"""The foot of the giant fig, root by root: the painting stops on one row, so from under its legs down each
root is drawn whole, out of the sun and into the gallery's shade, each at its own height. Places are the
picture's own (bm_scene_roofs_fig.py), whose rows are the screen's."""
import numpy as np

from bm_inks import LEAF
from bm_kit_matter import noise, ramp
from bm_scene_roofs_roots import COLD_ROOT, way

BARK = ramp('#20394f', '#36526a', '#5b6f78', '#8c8270', '#bd9b68', '#e6c17a', '#fde6a8')
# where the sun lets go of a root, and what lies in the wood's own shade behind the others
LEAVING = ramp('#1c364e', '#34546a', '#5b7078', '#8b9086', '#bfb390', '#e6d6a4')
BEHIND = ramp('#1a3147', '#213a50', '#2b465d', '#3a566c', '#51697a')

# the rows between which the painting's shade is let go between two roots: [left, right, the row its edge
# is highest on, how far down it reaches along the roots beside it]
ARCHES = (
    (40, 50, 103, 14), (50, 58, 112, 9), (58, 69, 104, 13), (69, 78, 116, 8), (78, 88, 108, 12), (88, 104, 100, 12),
    (124, 133, 104, 8), (133, 140, 110, 11), (140, 150, 105, 14), (150, 161, 113, 9), (161, 170, 108, 13), (170, 186, 104, 8),
)
# [its way down, how thick at its head and its end, the row the sun lets go of it on], the farther ones first
FARTHER = (
    ([(62, 90), (58, 109), (55, 119), (56, 127)], (4, 1), 150), ([(70, 88), (66, 112), (63, 124), (64, 133)], (5, 1), 150),
    ([(88, 86), (86, 110), (83, 119), (84, 131)], (5, 1), 150), ([(91, 82), (92, 110), (90, 121)], (4, 1), 150),
    ([(147, 88), (147, 112), (144, 123), (145, 137)], (5, 1), 150), ([(155, 84), (156, 110), (158, 120), (157, 129)], (6, 1), 150),
    ([(160, 84), (165, 112), (164, 124), (166, 134)], (6, 1), 150),
)
NEARER = (
    ([(94, 84), (95, 100), (93, 114), (95, 127), (94, 139)], (3, 1), 137), ([(60, 95), (61, 109), (59, 122), (61, 138), (60, 169)], (3, 1.2), 145),
    ([(53, 97), (52, 107), (54, 119), (52, 131), (53, 141)], (3, 1), 139), ([(82, 104), (85, 114), (83, 126), (86, 139), (85, 158)], (3.4, 1.2), 148),
    ([(77, 113), (78, 124), (76, 136), (77, 150)], (2.6, 1), 136), ([(166, 95), (171, 108), (172, 120), (176, 131), (175, 144)], (3, 1), 141),
    ([(158, 88), (162, 104), (160, 118), (163, 131), (162, 147)], (3.6, 1), 135), ([(168, 104), (166, 117), (169, 130), (168, 143), (171, 162)], (3, 1), 147),
    ([(148, 97), (150, 110), (151, 124), (152, 140), (153, 172)], (4, 1.2), 144), ([(137, 97), (133, 107), (129, 118), (131, 131), (130, 145)], (3.6, 1), 138),
    ([(51, 98), (47, 111), (47, 124), (45, 138), (43, 161)], (3.4, 1.1), 143), ([(52, 94), (49, 106), (43, 119), (39, 130), (38, 147)], (4.4, 1.1), 136),
)
# the two he runs between, which stand on the gallery's floor
LEGS = (
    ([(79, 94), (78, 104), (76, 110), (73, 116), (70, 123), (69, 131), (70, 143), (68, 160), (69, 184)], (5, 6.6), 142),
    ([(142, 88), (142, 100), (141, 109), (139, 118), (139, 130), (138, 143), (140, 161), (139, 184)], (4.6, 6.4), 149),
)


def let_go(tree):
    """The painting without the shade that ends on its last row: between two roots it goes up in an arch, and
    the farther roots come down out of it."""
    pixels = np.asarray(tree).copy()
    y, x = np.mgrid[0:pixels.shape[0], 0:pixels.shape[1]]
    ragged = noise(pixels.shape[1::-1], (3, 5), 19) * 2
    lost = np.zeros(x.shape, bool)
    for left, right, head, deep in ARCHES:
        near = np.abs((x - left) / (right - left) * 2 - 1)
        lost |= (x >= left) & (x < right) & (y > head + near ** 2 * deep + ragged)

    pixels[lost] = 0
    out = np.zeros_like(pixels)
    for number, (points, widths, turn) in enumerate(FARTHER):
        grown(out, points, widths, turn, number, BEHIND)

    there = pixels[..., 3] > 0
    out[there] = pixels[there]

    return out


def grown(pixels, points, widths, turn, seed, tones=None):
    """One root, whole: gold to the row `turn`, then a few rows of what is left of the light, then cold."""
    rows, middles = way(points)
    random = np.random.default_rng(seed)
    drift = np.convolve(random.uniform(-1, 1, len(rows) + 8), np.ones(9) / 9, 'valid')[: len(rows)] * 1.8
    for i, (row, middle) in enumerate(zip(rows, middles + drift)):
        across = widths[0] + (widths[1] - widths[0]) * (i / (len(rows) - 1)) ** 0.8
        # a thin one comes out of the wood and does not start on it
        across = min(across, 1 + i / 3) if widths[0] < 4 else across
        left, wide = int(round(middle - across / 2)), max(1, int(round(across)))
        for x in range(left, left + wide):
            place = (x - left + 0.5) / wide
            light = 0.98 - place * 0.98 if wide > 2 else 0.74 - 0.45 * (x - left)
            light += 0.13 * np.sin(row * 0.5 + x * 0.9 + seed) - (0.12 if (row + seed) % 11 == 0 else 0)
            # the light leaves its far side first
            far = row - turn + place * 4
            here = tones if tones is not None else BARK if far < 0 else LEAVING if far < 6 else COLD_ROOT
            pixels[row, x] = (*here[int(np.clip(round(light * (len(here) - 1)), 0, len(here) - 1))], 255)


# the creeper on the left leg: where its stem goes over the wood, and its leaves [x, row, which, turned]
STEM = ((73, 140), (71, 145), (67, 149), (66, 151)), ((72, 155), (70, 160), (66, 164), (65, 167)), ((70, 170), (69, 173))
LEAVES = ((73, 138, 0, 1), (68, 145, 1, -1), (64, 149, 2, -1), (72, 152, 2, 1), (71, 158, 1, 1), (63, 163, 0, -1), (69, 167, 1, 1), (67, 173, 2, -1))
SHAPES = (('.43.', '4432', '3321', '.21.'), ('.43', '432', '.21'), ('43', '32'))


def creeper(pixels, stems=STEM, leaves=LEAVES):
    """A few uneven leaves round the leg, the wood between them, each with its own bit of shade under it."""
    green = LEAF['pass']
    for points in stems:
        for (x, row), (to, last) in zip(points, points[1:]):
            for part in np.linspace(0, 1, 9):
                pixels[int(row + (last - row) * part), int(round(x + (to - x) * part))] = (*green[1], 255)

    for x, row, which, turned in leaves:
        shape = SHAPES[which]
        spots = [(row + down, x + (across if turned > 0 else len(line) - 1 - across), int(tone))
                 for down, line in enumerate(shape) for across, tone in enumerate(line) if tone != '.']
        for down, across, _ in spots:
            if pixels[down + 1, min(across + 1, pixels.shape[1] - 1), 3]:
                pixels[down + 1, min(across + 1, pixels.shape[1] - 1), :3] = COLD_ROOT[0]

        for down, across, tone in spots:
            pixels[down, across] = (*green[tone], 255)
