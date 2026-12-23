"""Last night's rain still runs off the gallery's roof, out of the gutter's mouth (bm_scene_field_breach.py) into the
temple's own basin, a bowl of lotus petals the priests set there for it. It brims over its lip on the raiders' boards,
which stay wet, and drips through them into the court that sank."""
import numpy as np
from PIL import Image

from bm_inks import WATERS
from bm_props_shapes import grain, ringed
from bm_scene_field_heaps import mossy, shown
from bm_scene_field_tones import HEAP_STONE, NEAR_LEAF

BEATS = 6
# its upper left corner in the zone; the water leaves the gutter on the row `MOUTH` and is caught on `LIP`
AT, SIZE = (1124, 78), (36, 46)
MOUTH, LIP, FLOOR = 80, 106, 120
MIDDLE = 1142
WATER = np.asarray(WATERS['water_moat'])
# half the bowl's width, row by row from its lip down to the foot it stands on
HALVES = (12, 12, 11.4, 11, 10, 8.4, 6.4, 4.6, 4, 4.4, 5.6, 7, 7.6, 7.6, 7.6)
PETAL = 5


def bowl():
    wide, tall = 26, len(HALVES)
    y, x = np.mgrid[0:tall, 0:wide]
    half = np.asarray(HALVES)[:, None]
    across = (x + 0.5 - wide / 2) / half
    round_ = np.interp(across, (-1, -0.7, -0.2, 0.4, 1), (0.1, 0.28, 0.1, -0.12, -0.3))
    out = 0.5 + round_ + grain(wide, tall, (5, 4), 8, 0.08)

    # a petal every five pixels round its belly, a moulding under its lip and one at its foot
    petals = (y > 1) & (y < 7)
    edge = (x + y // 3) % PETAL == 0
    out = np.where(petals, np.where(edge, out - 0.3, out + 0.08), out)

    out[0] = 0.96
    out[1] -= 0.16
    out[7] -= 0.2
    out[11] = np.where(np.abs(across[11]) < 1, out[11] + 0.26, out[11])

    return ringed(np.where(np.abs(across) <= 1, np.clip(out, 0.12, 1), np.nan))


def stand():
    light = np.full(SIZE[::-1], np.nan)
    face = bowl()
    left, top = MIDDLE - 13 - AT[0], LIP - AT[1]
    light[top:top + face.shape[0], left:left + face.shape[1]] = face
    out = shown(light, HEAP_STONE)
    out.alpha_composite(shown(mossy(light, 5, 0.26, 2), NEAR_LEAF))

    return out


def wet(tones, x, y, step):
    row, column = round(y) - AT[1], round(x) - AT[0]
    if 0 <= row < SIZE[1] and 0 <= column < SIZE[0]:
        tones[row, column] = step


def fall(tones, beat):
    """One rope of water, two pixels and three wide by turns, a thread of light running down it."""
    for y in range(MOUTH, LIP):
        pulse = np.sin((y - beat * 3) * 2 * np.pi / 18)
        for across in range(3 if pulse > 0.2 or y < MOUTH + 4 else 2):
            run = (y - beat * 3 + across * 5) % 18
            wet(tones, MIDDLE - 1 + across, y, 7 if run in (7, 8, 9) else 6 if run in (3, 10) else 4 if across < 2 else 3)


def caught(tones, beat):
    """The water in the bowl, level with its lip, a splash where the rope meets it."""
    for x in range(-10, 11):
        wet(tones, MIDDLE + x, LIP, 7 if (x * 3 + beat * 2) % 11 < 3 else 5 if (x + beat) % 5 else 6)

    for side in (-1, 1):
        wet(tones, MIDDLE + side * (3 + beat), LIP, 7)

    for i, (across, up) in enumerate(((-5, 2), (-3, 4), (-2, 6), (2, 5), (4, 3), (6, 2))):
        if (beat + i * 2) % BEATS < 3:
            wet(tones, MIDDLE + across, LIP - up + (beat + i) % 2, 7 if i % 2 else 6)


def brimmed(tones, beat):
    """Over the lip on its left, down the petals in a film, off the belly in drops, and out over the boards."""
    for y in range(LIP + 1, LIP + 7):
        x = MIDDLE - 9 + max(0, y - LIP - 4)
        wet(tones, x, y, 7 if (y - beat) % 5 < 2 else 5)
        wet(tones, x + 1, y, 6 if (y - beat) % 4 == 0 else 4)

    for drop in (0, 3):
        y = LIP + 7 + ((beat + drop) % BEATS) * 1.4
        wet(tones, MIDDLE - 6, y, 7)
        wet(tones, MIDDLE - 6, y - 1, 5)

    for x in range(-15, 9):
        if (x * 2 + beat) % 9 < 5 - abs(x + 4) // 5:
            wet(tones, MIDDLE + x, FLOOR, 7 if (x + beat) % 4 == 0 else 5)

        if abs(x + 5) < 7 and (x - beat) % 5 == 0:
            wet(tones, MIDDLE + x, FLOOR + 1, 6)


def basin(beat):
    out = stand()
    tones = np.full(SIZE[::-1], np.nan)
    for step in (fall, caught, brimmed):
        step(tones, beat)

    solid = ~np.isnan(tones)
    pixels = np.asarray(out).copy()
    pixels[solid, :3] = WATER[np.clip(tones[solid].astype(int), 0, 7)]
    pixels[solid, 3] = 255

    return Image.fromarray(pixels)


BASIN = {f'field-basin-{beat}': lambda beat=beat: basin(beat) for beat in range(BEATS)}
