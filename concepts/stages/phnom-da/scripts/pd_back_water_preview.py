"""Whole test screens of the water zones: plate, back layers and fronts where the game puts them,
over a stand-in ground, to look at before the road is built."""
import sys
from pathlib import Path

from PIL import Image, ImageDraw

from pd_art import BACKDROPS

VIEW = (384, 216)
ROAD = 184


def ground(canvas, steps, camera, flood):
    """`steps`: [from, to, rise, underside rise or None], offsets into the zone."""
    draw = ImageDraw.Draw(canvas)
    if flood is not None:
        draw.rectangle((0, ROAD - flood, 384, 216), fill=(142, 118, 72))
        draw.rectangle((0, ROAD - flood, 384, ROAD - flood), fill=(196, 196, 170))

    for start, end, rise, under in steps:
        foot = 216 if under is None else ROAD - under
        box = (start - camera, ROAD - rise, end - camera - 1, foot)
        draw.rectangle(box, fill=(86, 74, 56))
        draw.rectangle((box[0], box[1], box[2], box[1] + 4), fill=(110, 134, 62))

    for x in (90, 250):
        rise = [rise for start, end, rise, _ in steps if start <= camera + x < end][:1]
        if rise:
            draw.rectangle((x, ROAD - rise[0] - 36, x + 15, ROAD - rise[0] - 1), fill=(24, 60, 44))


def screen(scene, camera, steps=(), flood=None):
    """The view with the camera `camera` past the zone's left wall."""
    view = Image.new('RGBA', VIEW)
    for name, parallax, shift in scene['back']:
        picture = Image.open(BACKDROPS / f'{name}.png').convert('RGBA')
        view.alpha_composite(shifted(picture, round(shift - parallax * camera)))

    ground(view, steps, camera, flood)
    for name, parallax, shift, *drop in scene['fronts']:
        picture = Image.open(BACKDROPS / f'{name}.png').convert('RGBA')
        view.alpha_composite(shifted(picture, round(shift - parallax * camera), *drop))

    return view


def shifted(picture, x, y=0):
    out = Image.new('RGBA', VIEW)
    out.paste(picture, (x, y))

    return out


def strip(scene, cameras, out, steps=(), flood=None, scale=3):
    views = [screen(scene, camera, steps, flood) for camera in cameras]
    across = 2
    rows = (len(views) + across - 1) // across
    sheet = Image.new('RGB', (across * (384 * scale + 8), rows * (216 * scale + 8)), (20, 20, 20))
    for i, view in enumerate(views):
        big = view.convert('RGB').resize((384 * scale, 216 * scale), Image.Resampling.NEAREST)
        sheet.paste(big, (i % across * (384 * scale + 8), i // across * (216 * scale + 8)))

    sheet.save(out)


# as src/data/backdrops/phnom-da-scenes-water.js lays them; the groves hide where a zone ends
SCENES = {
    'fields': {
        'back': [('sky-fields', 0.03, -21), ('fields-far', 0.08, -24), ('fields-mid', 0.25, -75),
                 ('fields-near', 0.45, -135), ('grove-levee', 1, 1142)],
        'fronts': [('fields-front', 1.3, -390)],
    },
    'canal': {
        'back': [('sky-rain', 0.03, -17), ('canal-far', 0.08, -43), ('canal-bank', 0.2, -107),
                 ('grove-landing', 1, 1142)],
        'fronts': [],
    },
    'village': {
        'back': [('sky-rain', 0.03, -61), ('village-far', 0.08, -43), ('village-mid', 0.25, -134),
                 ('village-smoke', 0.45, -241), ('village-houses', 0.45, -241),
                 ('village-near', 0.6, -321), ('grove-bridge', 1, 1142)],
        'fronts': [('village-front', 1.3, -695)],
    },
}


def floors(pad, steps, hollows, pools):
    """The road's heights and hollows as the mission writes them, in blocks."""
    out = []
    for block in range(-19, 92):
        left = block * 16 + pad
        rise = [height for start, height in steps if start <= block][-1]
        under = [low for start, end, low in hollows if start <= block < end]
        if not any(start <= block < end for start, end in pools):
            out.append((left, left + 16, rise, under[0] if under else None))

    return out


STEPS = {
    'fields': floors(4, [(-99, 0), (3, 8), (4, 16), (5, 24), (6, 32), (7, 40), (8, 48), (26, 64),
                         (38, 0), (43, 16), (45, 32), (49, 48), (51, 64), (64, 56), (65, 48),
                         (66, 40), (67, 32)],
                     [(10, 13, 24), (15, 19, 24), (29, 34, 40), (55, 61, 40)], [(19, 23)]),
    'canal': [(-300, 56, 0, None), (300, 412, 0, -14), (1096, 1452, 0, None)],
    'village': floors(12, [(-99, 0), (1, 8), (2, 16), (4, 24), (5, 32), (7, 48), (23, 64), (36, 48),
                           (37, 32), (43, 40), (44, 48), (45, 56), (46, 64), (60, 56), (61, 48)],
                      [(8, 12, 32), (13, 17, 32), (24, 28, 48), (29, 33, 48), (34, 36, 48),
                       (48, 52, 48), (53, 57, 48), (62, 66, 32), (67, 71, 32)], [(18, 23)]),
}
FLOODS = {'fields': -8, 'canal': -4, 'village': -12}

if __name__ == '__main__':
    zone, out = sys.argv[1], Path(sys.argv[2])
    cameras = [int(value) for value in sys.argv[3].split(',')]
    bare = len(sys.argv) > 4 and sys.argv[4] == 'bare'
    strip(SCENES[zone], cameras, out, () if bare else STEPS[zone], None if bare else FLOODS[zone])
