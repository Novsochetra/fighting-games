"""The passages' own props, decks and falling stones from the first blue of their stone to the slate the
kit and the wall are laid in, step for step. A picture already in it is left as it is.

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 bm_scene_pass_tones.py
"""
import numpy as np
from PIL import Image

from bm_inks import ODD_STONE, STONE
from bm_kit_pass_inks import DAMP, SLATE
from bm_save import drawn_as

NAMES = (
    'dress/pass-*', 'dress/hide-fallen-gable', 'dress/hide-crib', 'dress/hide-crates', 'dress/stone-*', 'dress/prop-*',
    'decks/pillar-stub-*', 'decks/plank-walk-*',
)
# a step lighter than the wall behind: a thing that stands before it, or falls, is seen first
LIFT = 0.16


def lifted(ramp):
    return (ramp + (np.vstack([ramp[1:], ramp[-1:]]) - ramp) * LIFT).round()


STEPS = [(STONE['pass'], lifted(SLATE)), (ODD_STONE['pass'], lifted(DAMP))]


def turned(pixels):
    out = pixels.copy()
    for old, new in STEPS:
        for before, after in zip(old, new):
            out[(pixels[..., :3] == before).all(-1) & (pixels[..., 3] > 0), :3] = after

    return out


if __name__ == '__main__':
    for path in sorted({path for name in NAMES for path in drawn_as(f'backdrops/beng-mealea/{name}.png')}):
        pixels = np.asarray(Image.open(path).convert('RGBA'))
        after = turned(pixels)
        if (after != pixels).any():
            Image.fromarray(after).save(path, optimize=True)
            print(path.name)
