"""The three jars of the raiders' oil store, each from another house (see `pd_zone_cave_rack.py`)."""
import numpy as np

from pd_kit_matter import noise, ramp

FRAME, TALL = 48, 30
BROWN = ramp('#2a1611', '#46251a', '#673624', '#8a4c30', '#b06c44')
OCHRE = ramp('#2e2216', '#4c3822', '#6e5232', '#927045', '#b8935e')
GREY = ramp('#23262a', '#3a3f42', '#565c5c', '#767c78', '#9aa098')
CLOTH = ramp('#4a3a30', '#77614c', '#a48a6a', '#cbb38c')
COOL, WARM = np.array((132, 158, 178)), np.array((240, 168, 92))

# each jar: (its middle, its foot, how it leans, its clay, its half width by the share of its height, how tall)
NECKED = ((10, 24), 0, BROWN, [(0, 3.5), (0.07, 3.5), (0.1, 2.0), (0.22, 2.4), (0.36, 5.4), (0.52, 6.2), (0.8, 4.4), (1, 3.0)], 21)
LEANING = ((24, 24), 13, OCHRE, [(0, 2.8), (0.12, 3.0), (0.34, 5.6), (0.6, 5.9), (0.86, 4.2), (1, 3.4)], 16)
CORDED = ((38, 24), 0, GREY, [(0, 3.6), (0.08, 3.8), (0.16, 3.2), (0.38, 6.0), (0.62, 5.6), (1, 3.4)], 14)
# the cord's first row on that jar; it sags a little toward its middle
CORD = 14


def jar(pixels, look, seed):
    (middle, foot), lean, clay, profile, tall = look
    turn = np.radians(lean)
    y, x = np.mgrid[0:TALL, 0:FRAME].astype(float)
    across = (x - middle) * np.cos(turn) - (foot - y) * np.sin(turn)
    down = tall - ((foot - y) * np.cos(turn) + (x - middle) * np.sin(turn))
    half = np.interp(down / tall, *zip(*profile))
    inside = (np.abs(across) <= half) & (down >= 0) & (down <= tall)
    side = across / np.maximum(half, 1)
    tones = 2.9 - np.abs(side + 0.25) * 1.9 - down / tall * 0.9 + noise((FRAME, TALL), (4, 3), seed) * 0.45
    pixels[inside, :3] = clay[np.clip(np.round(tones), 0, 4).astype(int)][inside]
    pixels[inside, 3] = 255
    for toward, light, most in ((-1, COOL, 0.4), (1, WARM, 0.55)):
        share = np.clip((side * toward - 0.45) / 0.35, 0, 1) * most * np.clip(1.5 - down / tall * 1.3, 0, 1)
        share = np.where(inside & (down > 1), np.round(share * 6) / 6, 0)[..., None]
        pixels[..., :3] = pixels[..., :3] * (1 - share) + light * share
    pixels[inside & (down < 1.2), :3] = clay[4]

    return pixels


def cloth(pixels, look):
    """A rag over the leaning jar's mouth, a cord round it, its corners let down."""
    (middle, foot), lean, _, _, tall = look
    turn = np.radians(lean)
    x, y = round(middle + np.sin(turn) * tall), round(foot - np.cos(turn) * tall)
    for row, first, last, tone in ((-2, -2, 2, 3), (-1, -4, 3, 3), (0, -4, 4, 2), (1, -4, 4, 0), (2, -5, -3, 1), (2, 2, 5, 2), (3, -5, -4, 1), (3, 4, 5, 1)):
        for column in range(first, last + 1):
            pixels[y + row, x + column] = (*CLOTH[max(tone - (column > 2), 0)], 255)

    return pixels


def corded(pixels, look):
    """Two turns of cord round the jar's shoulder, dark where they go round its side."""
    middle = look[0][0]
    for x in range(middle - 7, middle + 8):
        for row, tone in ((0, 2), (1, 0)):
            y = CORD + row + (abs(x - middle) < 4)
            if pixels[y, x, 3] > 0:
                pixels[y, x, :3] = CLOTH[max(tone - (x % 3 == 0) - (abs(x - middle) > 4), 0)]

    return pixels
