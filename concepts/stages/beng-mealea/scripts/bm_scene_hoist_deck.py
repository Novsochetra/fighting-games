"""The hoist itself in the light it hangs in: the second painting's timber (bm_sets_hoist.py) worn, wet at its
foot and gone to slate wherever it turns from the light, the cold of the shaft along its upper edges, and the
oil lamp's own round on the boards and the post beside it. Run after bm_sets.py, then the court's two pictures
of it (bm_scene_sanctuary_hoist.py).

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 bm_scene_hoist_deck.py
"""
import numpy as np
from PIL import Image

import bm_sets_gear as gear
from bm_art import save
from bm_inks import OUTLINE
from bm_kit_matter import noise
from bm_props_matter import drawn, lay
from bm_scene_hoist_light import grid, hard_light, unplummed
from bm_scene_pass_light import AMBER
from bm_sets_cut import in_zone
from bm_sets_hoist import LAMP, WALK, WIDE, hoist, hoist_lit
from bm_sets_parts import ROPE

FOLDER = 'backdrops/beng-mealea/ride'
COLD = np.array([170, 205, 212.])
SHADE = np.array([0.5, 0.62, 0.86])
SLATE_SHADE = np.array([48, 66, 78.])
# the posts, the beam over them and the deck: (left, top, right, foot)
LEFT_POST, RIGHT_POST, BEAM = (3, 0, 12, 89), (88, 0, 97, 89), (0, 6, 100, 15)
WRAP = ('kkkkkkkkkkk', 'krmdrmdrmdk', 'kdrmdrmdrmk', 'kmdrmdrmdrk', 'kkkkkkkkkkk')
MOSS = ((4, 84), (5, 85), (7, 86), (11, 85), (90, 83), (92, 85), (95, 86), (20, 97), (21, 98), (47, 97), (76, 98), (77, 97), (30, 102), (69, 103))


def worn(out):
    """Grain, cracks and nail heads, a rope drawn round each post, moss where it stands in the wet."""
    solid = (out.light > 0) & (out.ink == 'new_timber')
    along = noise((WIDE, out.height), (26, 2), 5) * 0.16 + noise((WIDE, out.height), (9, 1.6), 6) * 0.1
    upright = noise((WIDE, out.height), (1.6, 24), 7) * 0.2 + noise((WIDE, out.height), (1.4, 9), 8) * 0.1
    y, x = np.mgrid[0:out.height, 0:out.width]
    post = ((x >= 3) & (x < 12) | (x >= 88) & (x < 97)) & (y > 16) & (y < WALK - 2)
    out.light[solid] = np.clip(out.light + np.where(post, upright, along), 0.06, 1)[solid]
    for left, top in ((2, 27), (87, 27), (2, 74), (87, 74)):
        lay(out, drawn(WRAP, ROPE), left, top)

    for column in range(6, WIDE - 4, 9):
        out.light[WALK + 2, column], out.ink[WALK + 2, column] = 0.3, 'iron'
        out.light[WALK + 1, column], out.ink[WALK + 1, column] = 0.85, 'iron'

    for column, row in MOSS:
        if np.isnan(out.light[row, column:column + 2]).any():
            continue

        out.light[row, column:column + 2], out.ink[row, column:column + 2] = 0.6 - 0.1 * (row % 2), 'moss'

    return out


def turned_away(out):
    """How far each pixel is out of the light that comes down the shaft from the upper left: 0 to 1."""
    y, x = np.mgrid[0:out.height, 0:out.width].astype(float)
    shade = np.zeros(out.light.shape)
    for left, top, right, foot in (LEFT_POST, RIGHT_POST):
        inside = (x >= left) & (x < right) & (y >= top) & (y < foot)
        shade[inside] = np.clip((x - left - 3) / 5, 0, 1)[inside] * 0.75 + 0.2 * np.clip((y - 20) / 60, 0, 1)[inside]

    left, top, right, foot = BEAM
    under = (y >= top + 4) & (y < foot + 6) & (x > 11) & (x < 88)
    shade[under] = np.maximum(shade, np.clip((y - top - 3) / 5, 0, 1) * 0.8)[under]
    # under the deck there is no light but what the wall gives back
    deck = y >= WALK
    shade[deck] = np.clip((y - WALK - 1) / 6, 0.15, 1)[deck] * 0.9
    shade += 0.28 * np.clip((x - 40) / 60, 0, 1)

    return np.clip(shade, 0, 1)


def lit_by_shaft(out):
    pixels = np.asarray(in_zone(out, 'pass')).copy()
    solid = pixels[..., 3] > 0
    body = solid & (out.light > 0)
    share = np.floor(turned_away(out) * 5 + 0.3 + grid(*out.light.shape) * 0.4) / 5
    rgb = pixels[..., :3].astype(float)
    shaded = rgb * (1 - share[..., None] * (1 - SHADE))
    rgb[body] = (shaded + (SLATE_SHADE * (shaded.mean(-1, keepdims=True) / 62) - shaded) * share[..., None] * 0.42)[body]
    # the cold of the day over them on every edge that faces up
    top = body & ~np.roll(body, 1, 0)
    top[WALK - 3:WALK + 2] &= grid(*out.light.shape)[WALK - 3:WALK + 2] > 0.4
    rgb[top] = rgb[top] * 0.45 + COLD * 0.55
    pixels[..., :3] = unplummed(rgb).round()

    return pixels


def by_lamp(pixels, turn):
    """Its own round: the boards at its foot, the rail and the post beside it turn warm."""
    y, x = np.mgrid[0:pixels.shape[0], 0:pixels.shape[1]].astype(float)
    far = np.hypot((x - LAMP[0]) / 30, (y - LAMP[1] - 4) / 25) / (1 + 0.05 * (turn - 1))
    level = np.floor(np.clip(1.05 - far, 0, 1) * (len(AMBER) + 1.4) + grid(*far.shape) * 0.3 - 0.15).astype(int)
    line = (pixels[..., :3] == OUTLINE['pass']).all(-1)
    warm = (level > 0) & (pixels[..., 3] > 0) & ~line
    # the shade goes first, or amber on slate would be mud
    base = pixels[..., :3].astype(float)
    base = np.where(warm[..., None], base ** 0.94 * (1.26, 1.18, 1.0), base).clip(0, 255)
    pixels[warm, :3] = unplummed(hard_light(base, AMBER[np.clip(level - 1, 0, len(AMBER) - 1)])).round()[warm]

    return pixels


def mast():
    """The bamboo the deck runs between, wet and out of the light on its right half."""
    pixels = np.asarray(in_zone(gear.mast(), 'pass')).copy()
    x = np.arange(pixels.shape[1])[None, :, None]
    share = np.clip((x - 1) / 7, 0, 1) * 0.62 + 0.16
    rgb = pixels[..., :3].astype(float)
    slate = SLATE_SHADE * (rgb.mean(-1, keepdims=True) / 62)
    pixels[..., :3] = (rgb * (1 - share * (1 - SHADE)) * (1 - share * 0.4) + slate * share * 0.4).round()

    return pixels


def masts(tall=584):
    """One of them from the sill in the hall to the baulk under the court it is lashed to: `tall` rows of its picture."""
    one = mast()

    return np.vstack([one] * (tall // len(one) + 1))[-tall:]


PICTURES = {'hoist-mast': mast, 'hoist-masts': masts, 'hoist': lambda: lit_by_shaft(worn(hoist())), **{f'hoist-lit-{turn}': lambda turn=turn: by_lamp(lit_by_shaft(worn(hoist_lit(turn))), turn) for turn in range(3)}}

if __name__ == '__main__':
    for name, make in PICTURES.items():
        print(save(Image.fromarray(make()), f'{FOLDER}/{name}.png', most=400))
