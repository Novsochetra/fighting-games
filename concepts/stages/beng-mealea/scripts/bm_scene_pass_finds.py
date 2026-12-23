"""What there is to break in the passages, in the light of the spot each of it stands in: the game draws these over
the zone's own light (`fx/pass-shade`), so theirs is laid on here. A blue-white edge where the day comes down on a
thing, amber along the side a lamp is, slate on the side away from both, and a line of navy round it.

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 bm_scene_pass_finds.py

`sprites/lake/bm-breakables-passages.png` and `-passages-stores.png`, in the order of the engine's kinds (jar,
crate, basket, sack), whole and broken; `sprites/lake/bm-ration-passages.png`, the raiders' ration box.
"""
from dataclasses import dataclass

import numpy as np
from PIL import Image

from bm_art import GAME, home_of, save
from bm_kit_matter import ramp
from bm_props_matter import painted
from bm_scene_hoist_light import grid, hard_light, tone_at, unplummed
from bm_scene_pass_amber import in_amber
from bm_scene_pass_ration import basket, ration, rolled
from bm_scene_pass_things import alone

WIDE, TALL = 48, 30
# the whole crate and the whole basket among a sheet's frames
CRATE, BASKET = 2, 4
NAVY = np.array([20, 29, 42.])
# what the day makes of an edge, from its rim to its heart
DAY = ramp('#7f9fae', '#a9c6cb', '#d6e8e2')
SHADE = np.array([0.8, 0.88, 1.06])


@dataclass(frozen=True)
class Spot:
    """The light a thing stands in: how deep in the gloom, how strong the day on its top and on its left side (or
    its right one), and a lamp at this many pixels from its middle and foot, reaching so far."""
    level: float
    top: int = 1
    side: int = 1
    turned: bool = False
    lamp: tuple = ()
    reach: int = 30


# the jar over the water, the crate in the shaft of day, and the sack in the store, off its lamp; then the pots on the
# broken cornice by theirs, those over the thorns under the hoist's open sky, and the fruit beside where the day comes in
BREAKABLES = (Spot(4.5, 2, 1), Spot(5.2, 3, 3), Spot(4.3), Spot(4.4, 1, 0, lamp=(-27, 12), reach=44))
STORES = (Spot(4.4, 1, 0, turned=True, lamp=(33, 14), reach=62), Spot(4.4, 2, 2, turned=True, lamp=(-66, 10), reach=76), Spot(5.8, 0, 2, turned=True), Spot(4.2))
RATION = Spot(4.5, 2, 2, lamp=(-22, 40), reach=48)


def in_its_light(image, spot):
    """One thing on its own frame, as `spot` lights it."""
    pixels = np.asarray(image.convert('RGBA')).astype(float)
    solid = pixels[..., 3] > 0
    tall, wide = solid.shape
    if not solid.any():
        return pixels

    y, x = np.mgrid[0:tall, 0:wide].astype(float)
    columns = np.flatnonzero(solid.any(0))
    along = np.clip((x - columns[0]) / max(1, columns[-1] - columns[0]), 0, 1)
    along = 1 - along if spot.turned else along
    rgb = pixels[..., :3]
    drawn_dark = rgb.max(-1) < 78
    held = np.pad(solid, 1)
    open_air = ~(held[:-2, 1:-1] & held[2:, 1:-1] & held[1:-1, :-2] & held[1:-1, 2:])
    line = solid & open_air & drawn_dark
    # the side away from the light goes over to slate, in three steps
    away = np.floor(np.clip((along - 0.3) * 3.6 + (y / tall - 0.4) * 1.4, 0, 2.99) + grid(tall, wide) * 0.3)[..., None]
    lit = unplummed(hard_light(rgb * (1 - away * (1 - SHADE * 0.88)), tone_at(np.full((tall, wide), spot.level) - away[..., 0] * 0.35)))
    if spot.lamp:
        across, up = spot.lamp
        lit = in_amber(lit, alone(lit, solid, (wide / 2 + across, tall - up), spot.reach))

    lit[line] = NAVY
    lit = day_on(lit, solid, line, spot)
    pixels[..., :3] = np.where(solid[..., None], lit.round().clip(0, 255), 0)

    return pixels


def day_on(rgb, solid, line_of, spot):
    """The day on whatever faces it: `spot.top` rows of its top, `spot.side` columns of its near side."""
    out = rgb.copy()
    for reach, (axis, step) in ((spot.top, (0, 1)), (spot.side, (1, -1 if spot.turned else 1))):
        # so many pixels in from the edge that is turned to it
        depth = np.zeros(solid.shape, int)
        count = np.zeros(solid.shape[1 - axis], int)
        order = range(solid.shape[axis]) if step > 0 else range(solid.shape[axis] - 1, -1, -1)
        for i in order:
            line = np.s_[i, :] if axis == 0 else np.s_[:, i]
            count = np.where(solid[line], count + 1, 0)
            depth[line] = count

        for level in range(1, reach + 1):
            # the line round it is its first pixel
            here = (depth == level + 1) & ~line_of
            share = (0.86, 0.5, 0.26)[level - 1] * (1 if axis == 0 else 0.62)
            tone = DAY[max(0, min(2, reach - level))]
            out[here] = out[here] * (1 - share) + tone * share

    return out


def sheet_of(frames, spots):
    """The whole one and the broken one of every kind, each pair in the light of its spot."""
    out = np.zeros((TALL, WIDE * len(frames), 4))
    for i, frame in enumerate(frames):
        part = frame if isinstance(frame, Image.Image) else painted(frame, 'pass')
        out[:, i * WIDE:(i + 1) * WIDE] = in_its_light(part, spots[i // 2])

    return few(out)


def few(pixels, most=72):
    """In as few colours as a sprite has: what lies between two of them goes to the nearer."""
    rgb = Image.fromarray(pixels[..., :3].astype(np.uint8)).quantize(most, dither=Image.Dither.NONE).convert('RGB')

    return Image.fromarray(np.dstack([np.where(pixels[..., 3:] > 0, np.asarray(rgb), 0), pixels[..., 3]]).astype(np.uint8))


def stands(sheet, frame, deep=2, reach=5):
    """A thing's own shade on the floor it stands on, away from the day at its left: the crate in the shaft of day has so
    much light under it that without this it hangs."""
    pixels = np.asarray(sheet).copy()
    part = pixels[:, frame * WIDE:(frame + 1) * WIDE]
    last = int(np.flatnonzero((part[..., 3] > 0).any(0)).max())
    for i in range(deep):
        part[TALL - 1 - i, last + 1:last + 1 + reach - 2 * i] = (*NAVY.astype(int), 255)

    return Image.fromarray(pixels)


def cut_up(name):
    sheet = Image.open(home_of(GAME / f'sprites/lake/{name}.png')).convert('RGBA')

    return [sheet.crop((i * WIDE, 0, (i + 1) * WIDE, TALL)) for i in range(sheet.width // WIDE)]


if __name__ == '__main__':
    print(save(stands(sheet_of(cut_up('bm-breakables-pass'), BREAKABLES), CRATE), 'sprites/lake/bm-breakables-passages.png', most=80))
    # the fruit in the painted basket were stones to the eye (bm_scene_pass_ration.py)
    stores = cut_up('bm-breakables-stores-pass')
    stores[BASKET] = basket()
    stores[BASKET + 1].alpha_composite(painted(rolled(), 'pass'))
    print(save(sheet_of(stores, STORES), 'sprites/lake/bm-breakables-passages-stores.png', most=80))
    print(save(few(in_its_light(painted(ration(), 'pass'), RATION), 20), 'sprites/lake/bm-ration-passages.png', most=24))
