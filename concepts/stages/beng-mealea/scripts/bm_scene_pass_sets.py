"""The passages' set pieces out of the second paintings, at their own pixels and in the gallery's inks: the
pillars of the hall under their lintel and the raiders' shoring in the squeeze. The niche somebody still brings
flowers to is bm_scene_pass_niche.py's.

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 bm_scene_pass_sets.py
"""
import numpy as np
from PIL import Image

from bm_art import onto, save, without_black, without_purple
from bm_inks import NEW_TIMBER, OUTLINE, ROOT, in_light
from bm_kit_matter import ramp
from bm_kit_pass_inks import DAMP, MOSS, SLATE
from bm_scene_pass_pillars import arcade as hall_of
from bm_scene_pass_stone import WEIGHTS
from bm_sets_cut import cut

LINE = np.array([OUTLINE['pass']], float)
# no lichen as pale as the paintings': it would spot every pillar
STONE = np.vstack([LINE, SLATE[:7], DAMP[:6], MOSS[:5]])
ROOTS = in_light(ROOT, 'pass')
TIMBER = np.vstack([LINE, in_light(NEW_TIMBER, 'pass')[:6]])
FOLDER = 'backdrops/beng-mealea'
# timber out of the lamps' light, and how much of the shoring is over a fighter's head
BROWN = ramp('#1f1a1c', '#33241f', '#432d22', '#573822', '#6a4324', '#7d5029')
OVERHEAD = 13
# the post away from that lamp is as cool as the wall behind it, or a raider in orange is lost before it
COOL, WARM_TO = ramp('#171c27', '#20262f', '#2d3138', '#3b3c40', '#4c4947', '#605850'), (46, 74)


def piece(box, *ramps, calm=True):
    whole = without_purple(without_black(cut('cloister', box), OUTLINE['pass']))

    return onto(calmed(whole) if calm else whole, np.unique(np.vstack(ramps), axis=0))


def calmed(image, most=132):
    """The cream lichen brought down to a pale stone; flowers, flames and timber keep their light."""
    pixels = np.asarray(image).astype(float)
    red, _, blue = np.moveaxis(pixels[..., :3], -1, 0)
    light = pixels[..., :3] @ WEIGHTS
    pale = (light > most) & (red - blue < 90)
    share = (most + (light - most) * 0.2) / np.maximum(light, 1)
    pixels[..., :3] = np.where(pale[..., None], pixels[..., :3] * share[..., None], pixels[..., :3])

    return Image.fromarray(pixels.round().astype(np.uint8))


def kept(image, columns=None, rows=None):
    """Only these spans of it, joined: a long thing made shorter and none of its pixels touched."""
    pixels = np.asarray(image)
    for axis, spans in ((1, columns), (0, rows)):
        if spans:
            pixels = np.take(pixels, np.concatenate([np.arange(*span) for span in spans]), axis)

    return Image.fromarray(pixels)


def pasted(size, *parts):
    out = Image.new('RGBA', size)
    for part, x, y in parts:
        out.alpha_composite(part, (x, y))

    return out


# the painted row of pillars: each one's own columns, and a clean length of the lintel over them
PILLARS = ((18, 51), (92, 126), (165, 199), (237, 268))


def pillar(which):
    left, right = PILLARS[which]

    return piece((left, 52, right, 160), STONE, ROOTS)


def arcade():
    """The lintel in three stones, and the pillars that are left under it: as high as from what is left of the
    hall's floor to its vault."""
    beam = piece((13, 34, 270, 59), STONE, ROOTS)
    long = kept(beam, columns=((0, 118), (150, 257)))
    out = np.asarray(pasted((224, 112), (kept(long, rows=((0, 18),)), 0, 0))).copy()
    out[18:23, 6:218] = (*SLATE[1].astype(int), 255)
    out[23, 6:218] = (*LINE[0].astype(int), 255)

    return hall_of(pillar, pasted((224, 112), (Image.fromarray(out), 0, 0), (kept(long, rows=((18, 25),)), 0, 18)))


def shore():
    """The same under the camp's floor, over their store: as low as that is."""
    return shoring(rows=((0, 26), (105, 119)), columns=((0, 48), (118, 160)))


def shoring(rows=((0, 40), (105, 119)), columns=((0, 52), (110, 160))):
    """Two posts and a beam, no higher than the vault is there, with the raiders' knees under it. Only the beam is over a
    fighter's head, so only that has the lamps on it: what stands behind him is dark brown."""
    whole = kept(piece((334, 198, 494, 317), TIMBER), columns=columns, rows=rows)
    pixels = np.asarray(whole).copy()
    y, x = np.mgrid[0:whole.height, 0:whole.width].astype(float)
    light = pixels[..., :3] @ WEIGHTS
    # the lamp on its pole beside it, thinning out along the beam
    lit = np.clip(1.15 - np.hypot((x + 10) / 78, (y - 6) / 46), 0, 1) * np.clip((OVERHEAD + 5 - y) / 5, 0, 1)
    lit = np.floor(lit * 4 + 0.5) / 4
    steps = np.clip(np.interp(light, (24, 225), (0, len(BROWN) - 1)).round().astype(int), 0, len(BROWN) - 1)
    away = np.floor(np.clip((x - WARM_TO[0]) / (WARM_TO[1] - WARM_TO[0]), 0, 1) * 3 + 0.5)[..., None] / 3
    behind = BROWN[steps] * (1 - away) + COOL[steps] * away
    pixels[..., :3] = (behind * (1 - lit[..., None]) + pixels[..., :3] * lit[..., None]).round()
    pixels[pixels[..., 3] == 0] = 0

    return Image.fromarray(pixels)


PIECES = dict(arcade=arcade, shoring=shoring, shore=shore)

if __name__ == '__main__':
    for name, draw in PIECES.items():
        print(save(draw(), f'{FOLDER}/dress/pass-{name}.png', most=120))
