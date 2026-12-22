"""What is seen through the north gate, the ravine waiting behind it, small and drawn pixel by pixel: `mo-gate-door` of
sp_zone_moat_bits.py. A far stack of rock over the near step, a lower step across from it, sand going up between the two
into the light, a far mesa under a white sky; every rock lit from the upper left, teal on its other side.

    dress/north-gate.png    the gate as `sp_dress_sets.py` cuts it, and the first of the ravine's dust on it, thicker the
                            lower: the same that lies on the tower behind it (`moat-tower-late`), less of it as it is nearer

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_zone_moat_gate.py
"""
import numpy as np
from PIL import Image

from sp_art import onto, palette_of
from sp_dress_sets import SHOW, grounded, whole_of
from sp_zone_moat_lib import GAME, rgb, stored

VIEW = [
    'wwwwwwwwwwww',
    'wwwwwwwwwwww',
    'wwwwlwwwwwww',
    'wwwllkwwwwww',
    'wwwlkkwwwwww',
    'wwllkkwwwwww',
    'wwlllkwwwwll',
    'ywllkkkyylll',
    'ylllkkkyyllk',
    'yllllkkyylkk',
    'eeeeeeyylllk',
    'oOooOOtyllkk',
    'ooOoOOTyylkk',
    'OOOOOOTyylll',
    'oOoOOtTheeee',
    'OOOOOtTsooOt',
    'OoOOOtThoOOt',
    'OOOOttTsOOtT',
    'oOOOtTshOOtT',
    'OOOttssSOtTT',
    'OOttsssStTTT',
    'ttTsshsSSTTT',
]
TONES = {
    'w': '#fff4da', 'y': '#ffe4b0', 'l': '#ecc494', 'k': '#a9ab98', 'e': '#ffd28e', 'o': '#e2904c', 'O': '#bd6432',
    't': '#5b7674', 'T': '#38535a', 's': '#ffd698', 'S': '#c98f56', 'h': '#fff0c8',
}
DARK = ['#26323a', '#3a2c30', '#54342c', '#7a4428', '#b8682e', '#e89a50', '#ffd498']
# the view's first column and row in the door's opening, and the floor's first row
LEFT, TOP = 2, 8
SILL = TOP + len(VIEW)


def jambs(out):
    """the passage: dark over the head, its left wall in shade, its right one struck by the day"""
    tall, wide = out.shape[:2]
    for y in range(tall):
        near = min(5, max(0, (y - 2) // 5))
        out[y, :LEFT] = [(*rgb(DARK[tone]), 255) for tone in (0 if y < 16 else 1, min(2, near))]
        out[y, wide - 2:] = [(*rgb(DARK[tone]), 255) for tone in (min(5, near), min(3, near))]

    for y in range(TOP):
        out[y, LEFT:wide - 2] = (*rgb(DARK[0 if y < 3 else 1 if y < 6 else 2]), 255)

    # the far lintel's under side catches the sand's light
    out[TOP - 1, LEFT + 1:wide - 3] = (*rgb(DARK[4]), 255)


def floor(out):
    """slabs, the day lying down them in a wedge that widens toward us, a joint in shade after every second row"""
    tall, wide = out.shape[:2]
    for y in range(SILL, tall):
        reach = 2.5 + (y - SILL) * 0.5
        for x in range(LEFT - 1, wide - 1):
            lit = abs(x + 0.5 - wide / 2 + 0.8) < reach
            joint = (y - SILL) % 3 == 2
            out[y, x] = (*rgb(DARK[(4 if joint else 6 if y < SILL + 2 else 5) if lit else 1 if joint else 2]), 255)


def passage(wide, tall):
    out = np.zeros((tall, wide, 4))
    out[..., 3] = 255
    jambs(out)
    floor(out)
    for y, line in enumerate(VIEW):
        for x, mark in enumerate(line):
            out[TOP + y, LEFT + x] = (*rgb(TONES[mark]), 255)

    # the arch's corners
    for x in (LEFT, wide - 3):
        out[TOP, x] = (*rgb(DARK[2]), 255)

    return out


DUST, SHADED_DUST = np.array((230, 190, 140)), np.array((138, 154, 152))
# how much lies on its ridge and at its foot, in steps of a few courses
DUSTY, STEP = (0.04, 0.18), 14


def plain_gate():
    where, look = SHOW['north-gate']

    return grounded(whole_of(*where, **look), where[2], 'north-gate', thick=1.4)


def gate_in_dust():
    values = np.asarray(plain_gate()).astype(np.float64)
    tall = values.shape[0]
    share = np.interp(np.arange(tall) // STEP * STEP, (0, tall), DUSTY)[:, None, None]
    dark = values[..., :3].mean(axis=2, keepdims=True) < 74
    solid = values[..., 3:] > 0
    values[..., :3] += (np.where(dark, SHADED_DUST, DUST) - values[..., :3]) * share * solid
    dusty = Image.fromarray(values.round().astype(np.uint8), 'RGBA')

    return onto(dusty, palette_of([dusty], 32).round())


if __name__ == '__main__':
    stored(gate_in_dust(), GAME / 'dress/north-gate.png')
