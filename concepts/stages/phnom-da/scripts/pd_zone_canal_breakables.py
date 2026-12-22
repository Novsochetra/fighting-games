"""What breaks on the canal, whole and broken. The water jar out in the rain (the fields' sluice has it): its glaze gone
to a dull wet brown under the slate sky, a pale light along its lip and shoulder where the rain runs off it. The fisher's traps and
net on the old jetty (`pd_zone_canal_catch.py`). The stone bud on the tall pier (`pd_zone_canal_finial.py`). Six more
frames in the mission's breakables; run it again after `pd_dress_water.py`, which writes the first eight. It leaves the
others' frames as they are.

    ~/flux3-env/bin/python pd_zone_canal_breakables.py
"""
import numpy as np
from PIL import Image

from pd_art import GAME
from pd_zone_canal_catch import catch, trodden
from pd_zone_canal_finial import finial, toppled

SHEET = GAME / 'sprites/lake/pd-breakables.png'
FRAME = 48
# the jar's first frame in the sheet, and the first of the canal's own three pairs
JAR, RAIN_JAR, CATCH, FINIAL = 0, 8, 12, 22
SLATE = np.array((92, 108, 120), float)
SKY = np.array((170, 188, 194), float)


def in_the_rain(picture):
    pixels = np.array(picture)
    rgb = pixels[..., :3].astype(float)
    grey = rgb.mean(-1, keepdims=True)
    wet = (rgb * 0.62 + grey * 0.38) * (0.92, 1.0, 1.06) * 0.86 + SLATE * 0.14
    solid = pixels[..., 3] > 200
    dark = grey[..., 0] < 34
    # the outline goes with it: a slate brown, no longer black
    wet[solid & dark] = rgb[solid & dark] * 0.6 + SLATE * 0.24

    for down, share in ((1, 0.5), (2, 0.24)):
        top = solid & ~np.pad(solid, ((down, 0), (0, 0)))[:-down]
        wet[top] = wet[top] * (1 - share) + SKY * share
    shoulder = solid & np.pad(dark, ((1, 0), (0, 0)))[:-1] & ~dark
    wet[shoulder] = wet[shoulder] * 0.72 + SKY * 0.28
    pixels[..., :3] = np.clip(wet, 0, 255)

    return Image.fromarray(pixels)


def with_the_canals(sheet):
    out = Image.new('RGBA', (max(sheet.width, (FINIAL + 2) * FRAME), sheet.height))
    out.paste(sheet, (0, 0))
    for which in (0, 1):
        left = (JAR + which) * FRAME
        out.paste(in_the_rain(sheet.crop((left, 0, left + FRAME, sheet.height))), ((RAIN_JAR + which) * FRAME, 0))
    for first, pair in ((CATCH, (catch, trodden)), (FINIAL, (finial, toppled))):
        for which, draw in enumerate(pair):
            out.paste(Image.fromarray(draw()), ((first + which) * FRAME, 0))

    return out


if __name__ == '__main__':
    done = with_the_canals(Image.open(SHEET).convert('RGBA'))
    done.save(SHEET, optimize=True)
    print(SHEET.name, done.size)
