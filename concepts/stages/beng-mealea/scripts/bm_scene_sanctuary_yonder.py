"""The tallest tree of the far ring, whose crown goes out of the picture over the hollow: hazy, a tone or two off the
sky behind it, and never one round shape. Clumps of leaves of many sizes with the sky between them, and the pale
stem goes up into its forks and is lost behind the leaves."""
import numpy as np
from PIL import Image

from bm_art import without_specks
from bm_kit_heap_light import patchy
from bm_kit_matter import paint, ramp
from bm_scene_field_roots import limb

LEAVES = ramp('#133f52', '#174c5f', '#1c5a6c', '#24697b', '#347e8b')
BARK = ramp('#1f5a6b', '#2a6b79', '#387e89', '#4f9799', '#74b3aa')
SIZE = (170, 200)
# its left column and upper row on the screen
AT = (76, -14)
# (x, row, half its width) on the screen
STEM = [(161, 158, 8.5), (160, 132, 6), (160, 100, 5), (158, 72, 4.6), (156, 52, 4.2)]
FORKS = [
    [(157, 58, 3.6), (148, 40, 2.8), (136, 28, 2), (122, 20, 1.2)], [(158, 56, 3.4), (168, 38, 2.6), (182, 27, 1.9), (198, 22, 1.1)],
    [(156, 50, 2.8), (155, 32, 2.2), (150, 14, 1.4)], [(172, 35, 1.8), (178, 42, 1.3), (190, 44, 0.8)], [(142, 34, 1.6), (130, 38, 1.2), (118, 38, 0.7)],
]
# clumps: (x, row, half its width, half its height), the hindmost first
BEHIND = [
    (150, 6, 40, 13), (196, 10, 26, 12), (112, 12, 24, 12), (130, 30, 17, 8), (182, 24, 18, 8), (203, 20, 14, 8), (100, 30, 14, 7),
]
BEFORE = [
    (120, 21, 15, 7), (143, 19, 15, 8), (166, 15, 17, 9), (196, 21, 15, 7), (200, 29, 11, 6), (106, 37, 14, 6), (124, 43, 12, 5), (188, 46, 13, 5),
    (197, 40, 9, 5), (138, 47, 8, 4), (212, 20, 11, 5), (92, 33, 9, 5), (182, 10, 16, 7), (170, 29, 7, 4), (150, 32, 8, 4),
]


def clumps(places, seed, light):
    """Every clump is ragged at its edge, lit along its upper left, and dark underneath where the next hangs."""
    width, height = SIZE
    y, x = np.mgrid[:height, :width].astype(float)
    tones = np.full((height, width), np.nan)
    for i, (column, row, half, tall) in enumerate(places):
        across, down = (x - (column - AT[0])) / half, (y - (row - AT[1])) / tall
        rough = patchy(SIZE, (4, 3), seed + i) * 0.34 + patchy(SIZE, (9, 5), seed + 50 + i) * 0.26
        inside = np.hypot(across, down) + rough < 1
        # flat underneath, as leaves hang in tiers
        inside &= down < 0.62 + rough * 0.7
        turned = -across * 0.5 - down * 0.9 + rough * 0.9
        step = np.select([turned > 0.72, turned > 0.3, turned > -0.25], [3, 2, 1], 0) + light
        tones = np.where(inside, step, tones)

    return tones


def yonder():
    width, height = SIZE
    out = Image.fromarray(paint(clumps(BEHIND, 11, 0), LEAVES))
    shaded = np.full((height, width), np.nan)
    moved = lambda points: [(x - AT[0], row - AT[1], half) for x, row, half in points]
    for i, points in enumerate(FORKS):
        limb(shaded, moved(points), 21 + i, 0.5, contrast=0.3, grain=0.06, ink=0.1)

    limb(shaded, moved(STEM), 30, 0.56, contrast=0.36, grain=0.12, ink=0.1)
    # paler the lower it stands, in the mist's own light
    rows = np.arange(height)[:, None] + AT[1]
    shaded = shaded + np.clip((rows - 60) / 90, -0.5, 1) * 0.14
    out.alpha_composite(Image.fromarray(paint(shaded * (len(BARK) - 1), BARK)))
    out.alpha_composite(Image.fromarray(paint(clumps(BEFORE, 71, 0.6), LEAVES)))

    return without_specks(out, 5)
