"""Where the vault has a gap over the store: seen from the hoist it was a plain slot of wall between two dark roofs. The
broken ends of three of its stones reach into it from both sides, and roots come down between them. In the colours that
are seen (`under_shade`), as dark as the vault they belong to.

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 bm_scene_pass_gap.py
"""
import numpy as np
from PIL import Image

from bm_art import save
from bm_kit_matter import ramp
from bm_props_lines import grow
from bm_props_matter import blank
from bm_scene_pass_jammed import Stone, faced
from bm_scene_pass_relit import under_shade
from bm_scene_pass_road import SLID_OVER

# its corner in the zone and its size: the gap is from 836 to 868
SPOT, SIZE = (830, 0), (44, 46)
STONES = (
    Stone((31, 6), (30, 13), 9, 'slate', 0.3), Stone((7, 13), (27, 13), -13, 'slate', 0.34, 0.1), Stone((36, 21), (24, 12), 16, 'slate', 0.36, -0.1),
    Stone((6, 28), (21, 11), 11, 'slate', 0.38),
)
ROOTS = ((((20, -2), (18, 10), (22, 21), (19, 33), (21, 44)), (3, 1)), (((25, 6), (28, 18), (25, 29)), (2, 1)), (((12, 8), (15, 20), (13, 31), (16, 38)), (2, 1)))
VAULT = ramp('#0a1022', '#14213f', '#1d3059', '#2b4673', '#426592', '#6489ab')
ROOT = ramp('#141a24', '#34363a', '#5b5850', '#857d6a')


def gap():
    wide, tall = SIZE
    out = np.zeros((tall, wide, 4))
    for i, stone in enumerate(STONES):
        stone.middle = stone.middle[0], stone.middle[1] - SLID_OVER
        light, inside = faced(stone, (tall, wide), 171 + 11 * i)
        shade = np.logical_or.reduce([np.roll(inside, way, (0, 1)) for way in ((1, 0), (2, 0), (0, 1), (0, -1), (-1, 0))]) & ~inside
        shade[[0, 1, -1]], shade[:, [0, -1]] = False, False
        out[shade] = (*VAULT[0], 255)
        steps = (np.nan_to_num(light) * (len(VAULT) - 1)).round().astype(int).clip(0, len(VAULT) - 1)
        out[inside, :3], out[inside, 3] = VAULT[steps[inside]], 255

    roots = blank(wide, tall)
    for i, (points, thick) in enumerate(ROOTS):
        grow(roots, points, thick, 40 + i, base=0.56)

    mine = ~np.isnan(roots.light)
    steps = (np.nan_to_num(roots.light) * (len(ROOT) - 1)).round().astype(int).clip(0, len(ROOT) - 1)
    out[mine, :3], out[mine, 3] = ROOT[steps[mine]], 255
    solid = out[..., 3] > 0
    out[solid, :3] = under_shade(SPOT, out[..., :3])[solid]

    return Image.fromarray(out.round().clip(0, 255).astype(np.uint8))


if __name__ == '__main__':
    print(save(gap(), 'backdrops/beng-mealea/dress/pass-gap.png', soft=True))
