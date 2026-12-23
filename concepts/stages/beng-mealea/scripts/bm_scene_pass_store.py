"""What stands in the raiders' store under the last camp, behind whoever fights there: the cracked lintel the shrine's floor
lies on, with the one timber they propped it by, and the carved stones they have roped to be carried off. All of it in the
zone's own blue stone with a pale lip, its colours the ones that are seen (`under_shade`); the lamp on the floor lights them
with the rest of the zone (bm_scene_pass_lamps.py).

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 bm_scene_pass_store.py
"""
import numpy as np
from PIL import Image

from bm_art import BACKDROPS, save
from bm_kit_matter import ramp
from bm_props_matter import blank, put
from bm_props_wood import log, upright
from bm_scene_pass_cellar import stone
from bm_scene_pass_relit import under_shade
from bm_scene_pass_stone import WEIGHTS

# where the game lays each picture's corner in the zone (sheets/pass-placed.json)
SHORE_AT, CARVINGS_AT = (711, 152), (709, 160)
SIZE = (90, 40)
TIMBER = ramp('#1d2430', '#4a3526', '#75502c', '#a37434', '#c79b4e', '#e0c27c')
ROPE = ramp('#3a3229', '#7a6038', '#a98a52', '#d2b57c')
MOSS = ramp('#1d3a38', '#38644f', '#5b855e', '#8aa672')
# the zone's blue as the wall round them shows it
BLUE = ramp('#182433', '#243b52', '#345677', '#486f93', '#6a92ad', '#93b5c4')
INKS = {'slate': BLUE, 'new_timber': TIMBER}
# the lintel's two stones and the crack between them, its rows; each pier's first and last column
LINTEL, CRACK, PIERS = (1, 18), 58, ((8, 27), (69, 87))


def painted(drawing):
    out = np.zeros((drawing.height, drawing.width, 4))
    for ink, colours in INKS.items():
        mine = (drawing.ink == ink) & ~np.isnan(drawing.light)
        steps = (drawing.light[mine] * (len(colours) - 1)).round().astype(int).clip(0, len(colours) - 1)
        out[mine, :3], out[mine, 3] = colours[steps], 255

    return out


def shore():
    out = blank(*SIZE)
    top, foot = LINTEL
    for i, (left, right) in enumerate(PIERS):
        stone(out, (left, 23, right, 32 - 2 * i), 0.4, 21 + i)
        stone(out, (left + 1, 32 - 2 * i, right - 1 + i, 40), 0.36, 25 + i)
        # its head is wider than it is, and lies in the lintel's shade
        stone(out, (left - 3, foot, right + 3, 23), 0.36, 29 + i)
        out.light[foot:foot + 2, left - 3:right + 3] = 0.12

    for i, (left, right) in enumerate(((0, CRACK), (CRACK, SIZE[0]))):
        stone(out, (left, top + i, right, foot + i), 0.44 - 0.05 * i, 33 + i)
        out.light[top + i, left + 1:right - 1], out.light[top + i + 1, left + 1:right - 1] = 0.78, 0.6
        # the mason's roll along it
        for row, light in ((5, 0.2), (6, 0.6), (8, 0.24), (9, 0.5)):
            out.light[row + i, left + 1:right - 1] = light

    cracked(out)
    put(out, upright(log, 6, 21, 40, base=0.6, streak=0.2), 'new_timber', 57, 19)
    put(out, log(16, 4, 41, base=0.66), 'new_timber', 51, 18)

    return out


def cracked(out):
    """Where it broke: a dark line that never runs straight, a lit edge on its right, a chip out of its foot."""
    x = CRACK
    for row in range(LINTEL[0], LINTEL[1] + 1):
        x += (0, 1, 0, -1, -1, 0, 1, 1, 0, -1)[row % 10]
        out.light[row, x - 1:x + 1], out.light[row, x + 1] = 0.02, max(out.light[row, x + 1], 0.66)

    out.light[LINTEL[1] - 3:LINTEL[1] - 1, x + 2:x + 5] = 0.16


def carvings():
    """The roped stones as they lie in the camps before this one, in this room's blue, their ropes still tan."""
    pixels = np.asarray(Image.open(BACKDROPS / 'dress/pass-carvings.png').convert('RGBA')).astype(float)
    rgb, solid = pixels[..., :3], pixels[..., 3] > 0
    light = rgb @ WEIGHTS / 255
    rope, moss = rgb[..., 0] > rgb[..., 2] + 14, (rgb[..., 1] > rgb[..., 0] + 14) & (rgb[..., 1] > rgb[..., 2] + 10)
    out = pixels.copy()
    for mine, colours, (dark, pale) in ((solid, BLUE, (0.08, 0.8)), (solid & moss, MOSS, (0.2, 0.72)), (solid & rope, ROPE, (0.24, 0.74))):
        steps = np.interp(light[mine], (dark, pale), (0, len(colours) - 1)).round().astype(int)
        out[mine, :3] = colours[steps]

    # what looks up of each takes the little light there is
    tops = solid & ~np.roll(solid, 1, 0) & ~rope
    out[tops, :3] = BLUE[4]

    return out


if __name__ == '__main__':
    for name, pixels, spot in (('shore', painted(shore()), SHORE_AT), ('carvings', carvings(), CARVINGS_AT)):
        solid = pixels[..., 3] > 0
        pixels[solid, :3] = under_shade(spot, pixels[..., :3])[solid]
        print(save(Image.fromarray(pixels.round().astype(np.uint8)), f'backdrops/beng-mealea/dress/pass-store-{name}.png', most=400, soft=True))
