"""The second row of pillars behind the hall's, what is seen of the rooms behind the doors, and the roots
that hang down both the holes: at 0.78 of the road's pace, two tones paler than the wall.

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 bm_scene_pass_mid.py
"""
import numpy as np
from PIL import Image

from bm_art import save
from bm_kit_matter import ramp
from bm_props_matter import blank, cropped, lay
from bm_scene_pass_bond import small_stones
from bm_scene_pass_court import court
from bm_scene_pass_roots import curtain
from bm_scene_pass_parts import clear, lipped, overscanned, spread
from bm_scene_pass_rooms import DIM, furnished
from bm_scene_pass_stone import INKS, painted, pilaster, wall
from bm_scene_pass_under import DAYS, undercroft

WIDE, TALL = 1250, 216
AIR = ramp('#1d2f40', '#2a4256', '#38566c', '#486a7f', '#5d8193', '#7c9da9', '#a3bcbf', '#c9d8d1')
DAMP_AIR = ramp('#1e3240', '#2c4753', '#3c5d68', '#4f737a', '#678c8d', '#87a8a1', '#acc4b8', '#d0ddcc')
ROOT_AIR = ramp('#22333f', '#3a4c55', '#5a6a6c', '#838b82', '#aeb1a0', '#d3d3bd')
TONES = {**INKS, 'slate': AIR, 'warm': AIR, 'damp': DAMP_AIR, 'moss': DAMP_AIR, 'root': ROOT_AIR}
PILLARS = (520, 586, 652, 718)
LINTEL = (500, 752)
# (width, height), each (where from, how far down, how thick), the seed, where: down both the holes
ROOTS = (
    ((60, 120), ((10, 70, 4), (44, 92, 3), (24, 112, 6), (52, 60, 3)), 21, 178),
    ((50, 96), ((8, 60, 3), (40, 74, 4), (22, 90, 5)), 24, 1092),
    ((40, 130), ((8, 122, 5), (30, 84, 4)), 27, 1172),
)


def lintel(texture, width):
    beam = spread(texture, width, 22, 210, 128)

    return lipped(beam)


def standing(walled, which):
    """One of the wall's pilasters by itself: the stones beside its shaft left out."""
    out = cropped(pilaster(walled, 'pass-back', which), (0, 38, 26, 180))
    x, y = np.arange(26)[None], np.arange(out.height)[:, None]
    neck = (y > 24) & (y < 113)
    clear(out, neck & ((x < 3) | (x > 22)))
    out.light[neck[:, 0], 22] = 0.1

    return out


def with_undercroft(image):
    """The flooded gallery under the floors, in the plane's own air."""
    pixels = np.asarray(image).copy()
    tones = undercroft(WIDE)
    seen = ~np.isnan(tones)
    level = np.clip(np.nan_to_num(tones).round().astype(int), 0, len(UNDER) - 1)
    pixels[seen, :3], pixels[seen, 3] = UNDER[level][seen], 255
    for middle, half, top, sill in DAYS:
        view = court(2 * half, sill - top, seed=middle, foot=None, tree=0.3, top_leaves=((0.2, 0.0), (0.9, 0.1), (0.1, 0.55)))
        pixels[top:sill, middle - half:middle + half, :3] = DIM[np.clip((view - 0.8).round().astype(int), 0, 5)]

    return Image.fromarray(pixels)


# its air is wetter than the gallery's: blue-green, and never black
UNDER = ramp('#1c3242', '#264557', '#33596c', '#467284', '#62909c', '#8cb4b5', '#bcd6cd', '#dcebdf')


def middle():
    walled = wall('pass-back', base=0.42, bite=0.85)
    masonry = small_stones(base=0.36, bite=0.6)
    out = blank(WIDE, TALL)
    for x in PILLARS:
        lay(out, standing(walled, 2 + x // 2 % 2), x, 38)

    lay(out, lintel(masonry, LINTEL[1] - LINTEL[0]), LINTEL[0], 22)
    for size, strands, seed, x in ROOTS:
        lay(out, curtain(*size, strands, seed), x, 0)

    return out


if __name__ == '__main__':
    behind = furnished(np.zeros((TALL, WIDE, 4), np.uint8), AIR)
    before = with_undercroft(painted(middle(), TONES))
    whole = Image.fromarray(behind)
    whole.alpha_composite(before)
    print(save(overscanned(whole), 'backdrops/beng-mealea/pass-mid.png', most=72))
