"""The sheet of all light and air: every frame as the game shows it, added onto or laid over a ground
in the shade it will stand before, twice its size."""
import numpy as np
from PIL import Image, ImageDraw, ImageFont

from bm_inks import SHADE, STONE, WATER

SCALE, GAP, WIDE = 2, 8, 1900
LIGHTS = ('lamps', 'her', 'ap', 'ap_moves', 'ap_burst', 'shafts', 'dapple')
GROUNDS = dict(
    lamps=SHADE['pass'], her=SHADE['heap'], ap=SHADE['heap'], ap_moves=SHADE['heap'], ap_burst=SHADE['heap'], shafts=SHADE['field'],
    dapple=tuple(STONE['field'][2].astype(int)), mist=tuple(WATER['moat'][2].astype(int)), ap_mist=SHADE['heap'], dust=tuple(STONE['pass'][3].astype(int)),
    wet=tuple(WATER['moat'][2].astype(int)), fire=SHADE['pass'], smoke=SHADE['roof'], dots=SHADE['pass'],
)
FONT = ImageFont.load_default(11)


def shown(picture, ground, is_light):
    base = Image.new('RGBA', picture.size, (*ground, 255))
    if not is_light:
        base.alpha_composite(picture)
        return base

    light = np.asarray(picture).astype(int)
    added = np.asarray(base).astype(int)
    added[..., :3] += light[..., :3] * (light[..., 3:] > 0)

    return Image.fromarray(np.clip(added, 0, 255).astype(np.uint8))


def rows_of(pictures):
    """Pictures side by side until the row is full; frames of one thing stay close."""
    row, used = [], 0
    for name, picture in sorted(pictures.items(), key=lambda item: item[1].height > 60):
        wide = max(picture.width * SCALE, round(FONT.getlength(name))) + GAP
        if row and used + wide > WIDE:
            yield row
            row, used = [], 0

        row.append((name, picture, used))
        used += wide

    yield row


def group_sheet(title, pictures):
    rows = [(row, max(picture.height for _, picture, _ in row) * SCALE + 18 + GAP) for row in rows_of(pictures)]
    canvas = Image.new('RGB', (WIDE, 24 + sum(tall for _, tall in rows)), GROUNDS[title])
    draw, top = ImageDraw.Draw(canvas), 24
    draw.text((GAP, 4), title, fill=(255, 220, 140), font=ImageFont.load_default(16))
    for row, tall in rows:
        for name, picture, left in row:
            is_light = title in LIGHTS or name.startswith(('firefly', 'motes'))
            big = shown(picture, GROUNDS[title], is_light)
            draw.text((left + 2, top), name, fill=(214, 216, 206), font=FONT)
            canvas.paste(big.resize((big.width * SCALE, big.height * SCALE), Image.Resampling.NEAREST), (left + 2, top + 15))

        top += tall

    return canvas


def fx_sheet(groups):
    parts = [group_sheet(title, pictures) for title, pictures in groups.items()]
    canvas = Image.new('RGB', (WIDE, sum(part.height for part in parts)))
    top = 0
    for part in parts:
        canvas.paste(part, (0, top))
        top += part.height

    return canvas
