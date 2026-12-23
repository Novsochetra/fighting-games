"""What hangs over the squeeze and what holds it up: the vault that slid there (bm_scene_pass_vault.py) and the raiders'
prop. The game draws the prop over the zone's own light (`fx/pass-shade`), so that is laid on here.

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 bm_scene_pass_fallen.py
"""
import numpy as np
from PIL import Image

import bm_props_gives as gives
from bm_art import save
from bm_props_matter import painted as in_ink
from bm_props_sun import in_the_light_of
from bm_scene_hoist_light import hard_light, tone_at, unplummed
from bm_scene_pass_amber import in_amber
from bm_scene_pass_jammed import jammed
from bm_scene_pass_light import TONES, UNDER_SLID
from bm_scene_pass_relit import laid_under
from bm_scene_pass_things import alone
from bm_scene_pass_tones import turned
from bm_scene_pass_vault import seen, vault

FOLDER = 'backdrops/beng-mealea/dress'
# how many rows of the prop are the block it holds, from where on along its foot the lamp finds its lip, and how light
# its end is before the lamp is on it
BLOCK, LIP_FROM, END = 15, 0.5, np.array((60, 82, 98.))


def in_the_gloom(image, level, lamp=None, reach=30):
    """A picture as deep in the zone's gloom as `level`, darker at its right and under it; a lamp at `lamp` in its own
    pixels lights it as one thing (bm_scene_pass_things.py)."""
    pixels = np.asarray(image.convert('RGBA')).copy()
    tall, wide = pixels.shape[:2]
    y, x = np.mgrid[0:tall, 0:wide].astype(float)
    lit = unplummed(hard_light(pixels[..., :3].astype(float), tone_at(level + 0.7 - 1.1 * x / wide - 0.6 * y / tall)))
    if lamp:
        lit = in_amber(lit, alone(lit, pixels[..., 3] > 0, lamp, reach, most=0))

    pixels[..., :3] = np.where(pixels[..., 3:] > 0, lit.round(), 0)

    return Image.fromarray(pixels)


def propped(image, level, lamp, reach):
    """The prop as `in_the_gloom` has it, but for the block on it: that is lit on its right end and on what of its lower
    lip is beside that, two rows in copper and gold, and its cool front keeps its moss."""
    out = np.asarray(in_the_gloom(image, level, lamp, reach)).copy()
    cool = np.asarray(in_the_gloom(image, level)).astype(float)[:BLOCK]
    solid = cool[..., 3] > 0
    from_right, from_foot = (np.cumsum(solid[turned], axis)[turned] for axis, turned in ((1, np.s_[:, ::-1]), (0, np.s_[::-1])))
    along = np.arange(solid.shape[1])[None] > solid.shape[1] * LIP_FROM
    step = np.select([from_right == 2, from_right == 3, (from_foot == 2) & along, (from_right == 4) | (from_foot == 3) & along], (6, 5, 4, 3), 0)
    lit = in_amber(np.maximum(cool[..., :3], END * (step[..., None] > 0)), step, glows=True)
    out[:BLOCK][solid, :3] = lit.round()[solid]

    return Image.fromarray(out)


def in_slate(drawing):
    return Image.fromarray(turned(np.asarray(in_ink(in_the_light_of(drawing, 'pass'), 'pass'))))


def slid():
    """The heap itself, so much paler that the one tone the zone's gloom has over it leaves its own colours."""
    pixels = seen(jammed(vault()[0]))
    pixels[..., :3] = laid_under(TONES[UNDER_SLID], pixels[..., :3])

    return Image.fromarray(pixels.astype(np.uint8))


PIECES = {
    'pass-prop': lambda: propped(in_slate(gives.timber_prop()), 4.4, (47, 13), 58),
    'pass-prop-down': lambda: in_the_gloom(in_slate(gives.timber_prop_fallen()), 3.8),
    'pass-prop-stone': lambda: in_the_gloom(in_slate(gives.prop_stone()), 3.8),
    'pass-slid': slid,
}
if __name__ == '__main__':
    for name, draw in PIECES.items():
        print(save(draw(), f'{FOLDER}/{name}.png', most=400, soft=True))
