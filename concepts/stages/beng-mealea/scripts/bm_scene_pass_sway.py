"""What moves in the hoist's hall by itself: the roots that hang down its shaft, let sway a pixel or two at
their tips.

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 bm_scene_pass_sway.py
"""
import numpy as np
from PIL import Image

from bm_art import save
from bm_inks import ROOT, in_light
from bm_scene_hoist_light import hard_light, tone_at, unplummed
from bm_scene_pass_light import shade
from bm_scene_pass_parts import LEFT
from bm_scene_pass_ring import IN_ZONE, RING_LEFT, RING_TALL, corbels, gripping
from bm_scene_pass_roots import curtain
from bm_scene_pass_stone import INKS, painted

FOLDER = 'backdrops/beng-mealea/fx'
FRAMES = 4
# (its size, its strands: from, how far down, how thick; the seed, how far its tips swing)
HANGING = ((58, 104), ((9, 66, 2), (27, 98, 4), (47, 82, 3)), 33, 2.6)
# the zone's column their picture starts on (beng-mealea-passages-water.js)
IN_THE_HALL = 1001


def lit_as_the_wall():
    """The zone's own light where they hang."""
    wide, tall = HANGING[0]

    return np.asarray(shade())[:tall, IN_THE_HALL - LEFT:IN_THE_HALL - LEFT + wide, :3].astype(float)


def hanging(inks=INKS, out_of=None, tones=None):
    """The roots in one light, out from under the stones whose feet are `out_of`, or out of nothing yet."""
    size, strands, seed, reach = HANGING
    drawing = curtain(*size, strands, seed, hairs=5)
    if out_of is not None:
        gripping(drawing, strands, out_of, IN_THE_HALL - IN_ZONE - RING_LEFT, seed)

    pixels = np.asarray(painted(drawing, inks)).copy()
    tones = tone_at(np.full(pixels.shape[:2], 5.4)) if tones is None else tones
    lit = unplummed(hard_light(pixels[..., :3].astype(float), tones))
    pixels[..., :3] = np.where(pixels[..., 3:] > 0, lit.round(), 0)

    return pixels, reach


def swung(pixels, reach, turn):
    """Every row gone aside as far as it hangs free: nothing at the top, `reach` at the tips."""
    out = np.zeros_like(pixels)
    tall = pixels.shape[0]
    for row in range(tall):
        aside = round(reach * np.sin(turn * 2 * np.pi / FRAMES) * (row / tall) ** 1.4)
        out[row] = np.roll(pixels[row], aside, 0)

    return Image.fromarray(out)


if __name__ == '__main__':
    _, feet = corbels()
    pixels, reach = hanging(out_of=feet + RING_TALL // 2, tones=lit_as_the_wall())
    # the same up in the shaft, in the court's light
    above, _ = hanging({**INKS, 'root': in_light(ROOT, 'heap')})
    for frame in range(FRAMES):
        print(save(swung(pixels, reach, frame), f'{FOLDER}/pass-hang-{frame}.png', most=60))
        print(save(swung(above, reach, frame), f'backdrops/beng-mealea/ride/hoist-hang-{frame}.png', most=60))
