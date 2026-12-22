"""The shade under every roof of the Laterite Cut: the lowest rows of the ground over each hollow, the
arch and the spur go dark and cool toward their underside, where the kit's teeth, darker still, take
over. Laid over the road as it is drawn (`road` air), so it falls on the stone alone; the storm's
orange rim stays on every top. Columns are offsets in the zone, rows rows of the screen."""
import numpy as np

from pd_hill_kit import picture_of
from pd_zone_cut_ground import surface

SHADE = (46, 22, 40)
MOST = 0.58
REACH = 14
# `(left, right, underside row)` of each hollow, the arch's steps and the spur's blocks
UNDERSIDES = {
    'cut-under-bench': [(0, 16, 160), (16, 48, 152), (80, 96, 152), (96, 160, 136), (160, 176, 144),
                        (192, 208, 144), (208, 240, 136), (240, 256, 144)],
    'cut-under-arch': [(464, 480, 168), (480, 496, 160), (496, 544, 152), (544, 560, 160), (560, 576, 168)],
    'cut-under-spur': [(624, 656, 88), (656, 704, 96), (704, 736, 88)],
    'cut-under-camp': [(800, 864, 144), (880, 912, 144)],
}
SPUR_TOP = 72
FADE = 8


def top_of(name, x):
    return SPUR_TOP if name == 'cut-under-spur' else surface(x // 16)


def ends_fade(rows, width, seed):
    """How much of the shade each column keeps near the two ends: none at the very end, all 8 in,
    the line between broken stone by stone, so no upright edge shows where the pier begins."""
    rng = np.random.default_rng(seed)
    stones = np.repeat(rng.integers(-3, 4, (rows // 3 + 1, 2)), 3, axis=0)[:rows]
    columns = np.arange(width)[None]
    left = np.clip((columns + 1 + stones[:, :1]) / FADE, 0, 1)
    right = np.clip((width - columns + stones[:, 1:]) / FADE, 0, 1)

    return np.minimum(left, right)


def shade(name):
    """The picture, its left column and its top row."""
    spans = UNDERSIDES[name]
    left, right = spans[0][0], spans[-1][1]
    columns = [(x, under, max(under - REACH, top_of(name, x) + 4)) for first, last, under in spans for x in range(first, last)]
    top = min(start for _, _, start in columns)
    bottom = max(under for _, under, _ in columns)
    pixels = np.zeros((bottom - top, right - left, 4))
    for x, under, start in columns:
        for row in range(start, under):
            share = (row - start + 1) / (under - start)
            pixels[row - top, x - left] = (*SHADE, round(255 * MOST * share ** 1.3))
    pixels[..., 3] = np.round(pixels[..., 3] * ends_fade(bottom - top, right - left, len(name)))

    return picture_of(pixels), left, top


def shades():
    return {name: shade(name)[0] for name in UNDERSIDES}
