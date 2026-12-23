"""The picture of every ink with its name, a view of each zone painted in them beside its own ramps.

    ~/flux3-env/bin/python bm_inks_sheet.py        # writes ../sheets/inks.png
"""
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

from bm_inks import BY_ZONE, HAZE, OUTLINE, SHADE, SHARED, SHINING, SUN, WATERS, ZONES, in_light
from bm_inks_scene import WATER_OF, view

OUT = Path(__file__).resolve().parents[1] / 'sheets/inks.png'
SCALE, GAP, WIDE = 3, 12, 1650
BACK, INK = (34, 38, 44), (232, 232, 224)
IN_ITS_LIGHT = ('new_timber', 'old_timber', 'bamboo', 'rope', 'krama', 'indigo', 'tarp', 'clay', 'bark', 'laterite')
TITLES = dict(moat='moat: morning, washed', field='field: noon under leaves', roof='roof: late afternoon', heap='heap: blue hour',
              **{'pass': 'pass: under the roofs'})
FONT, SMALL = ImageFont.load_default(14), ImageFont.load_default(10)


def hexed(colour):
    return '#%02x%02x%02x' % tuple(int(part) for part in np.asarray(colour).round())


def strip(draw, name, colours, spot, swatch, codes=True):
    """A ramp from dark to light, its name over it and each step's hex in it."""
    x, y = spot
    wide, tall = swatch
    draw.text((x, y), name, fill=INK, font=FONT if codes else SMALL)
    top = y + (18 if codes else 13)
    for i, colour in enumerate(np.atleast_2d(colours)):
        box = (x + i * wide, top, x + (i + 1) * wide - 1, top + tall)
        draw.rectangle(box, fill=hexed(colour))
        if codes:
            pale = colour @ (0.3, 0.59, 0.11) < 110
            draw.text((box[0] + 4, top + tall - 14), hexed(colour)[1:], fill=INK if pale else BACK, font=SMALL)


def zone_ramps(draw, zone, left, top):
    draw.text((left, top), TITLES[zone], fill=(255, 220, 140), font=ImageFont.load_default(20))
    rows = [(name, ramps[zone]) for name, ramps in BY_ZONE.items()]
    rows.append((f'water_{WATER_OF[zone]}', WATERS[f'water_{WATER_OF[zone]}']))
    for i, (name, colours) in enumerate(rows):
        strip(draw, name, colours, (left, top + 30 + i * 52), (64, 28))

    singles = dict(OUTLINE=OUTLINE, SHADE=SHADE, HAZE=HAZE, SUN=SUN)
    for i, (name, colours) in enumerate(singles.items()):
        strip(draw, name, np.array([colours[zone]], float), (left + i * 90, top + 346), (80, 28))

    draw.text((left + 556, top + 6), f"in_light(..., '{zone}')", fill=INK, font=FONT)
    for i, name in enumerate(IN_ITS_LIGHT):
        strip(draw, name, in_light(SHARED[name], zone), (left + 556, top + 30 + i * 38), (32, 20), codes=False)


def shared_ramps(draw, top):
    title = 'the same in every zone, through in_light; flame, lamp, lamplit, her_light and water always as they are'
    draw.text((GAP, top), title, fill=(255, 220, 140), font=FONT)
    everything = {**SHARED, **SHINING, **WATERS}
    for i, (name, colours) in enumerate(everything.items()):
        strip(draw, name, colours, (GAP + i % 3 * 545, top + 28 + i // 3 * 56), (64, 32))


def sheet():
    tall = 144 * SCALE + GAP
    rows = -(-len({**SHARED, **SHINING, **WATERS}) // 3)
    canvas = Image.new('RGB', (WIDE + 30, tall * len(ZONES) + rows * 56 + 50), BACK)
    draw = ImageDraw.Draw(canvas)
    for i, zone in enumerate(ZONES):
        picture = view(zone).convert('RGB')
        canvas.paste(picture.resize((picture.width * SCALE, picture.height * SCALE), Image.Resampling.NEAREST), (0, i * tall))
        zone_ramps(draw, zone, picture.width * SCALE + GAP, i * tall + 4)

    shared_ramps(draw, tall * len(ZONES) + 4)

    return canvas


if __name__ == '__main__':
    OUT.parent.mkdir(parents=True, exist_ok=True)
    sheet().save(OUT, optimize=True)
    print(OUT)
