"""Ride art for the reviewer's round 1: the canopy plate folded into the road's own greens with
trunks running down into haze under it (no flat bottom edge), a real tier lip to lay over each
repeat of the shaft wall, and corner stones for the shaft's open edge.
Writes `out/sheets/ride-canopy.png`, `shaft-lip-*.png`, `shaft-corner-*.png`.
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / 'preah-vihear/scripts'))
from pv_cut import resized, trimmed  # noqa: E402

import kk_key  # noqa: E402
from kk_ramps import RAMPS, leafed, rgb  # noqa: E402
from kk_paths import SHEETS  # noqa: E402
from kk_stairs import lip  # noqa: E402
from kk_under import CELL, SHADE, cells, toned, wall  # noqa: E402

HAZE = rgb('#dfe8c8')
BAYER = np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]) / 16


def canopy(under=240, haze=0.18):
    sea = trimmed(resized(kk_key.keyed('kk-canopy-sea'), 504 / 1568))
    values = np.asarray(sea).copy()
    solid = ndimage.binary_opening(values[..., 3] > 0, structure=np.ones((5, 9)))
    values[~solid] = 0
    paint = leafed(values[solid][:, :3].astype(float))
    values[solid, :3] = np.clip(paint + (np.array(HAZE) - paint) * haze, 0, 255).astype(np.uint8)
    values[sea.height - 1, :, 3] = 255
    out = np.zeros((sea.height + under, sea.width, 4), np.uint8)
    out[:sea.height] = values
    # under the crown line there is forest, not sky: the same crowns again, each row standing in
    # front of the one above (its own crown tops hide the row above's cut foot) and deeper in shade,
    # down to the plate's last row. The plate is a whole screen taller than its first crowns, so its
    # bottom never comes into view while they are on screen
    deep = np.array(rgb(RAMPS['leaf'][0]), dtype=float)
    plate = Image.fromarray(out, 'RGBA')
    crowns = values.copy()
    for i, shade in enumerate((0.28, 0.5, 0.68)):
        # mirrored by turns, never rolled: a rolled row would show the picture's two ends meeting
        lower = (crowns[:, ::-1] if i % 2 == 0 else crowns).copy()
        solid = lower[..., 3] > 0
        paint = lower[solid][:, :3].astype(float)
        lower[solid, :3] = (paint + (deep - paint) * shade).astype(np.uint8)
        plate.alpha_composite(Image.fromarray(lower, 'RGBA'), (0, (i + 1) * (sea.height - 86)))
    out = np.asarray(plate).copy()
    out[sea.height:, :, :3] = np.where(out[sea.height:, :, 3:] > 0, out[sea.height:, :, :3], deep.astype(np.uint8))
    out[sea.height:, :, 3] = 255

    return Image.fromarray(out, 'RGBA')


def shaft_lip(kit, width=230):
    # a tier's edge across the shaft wall: the kit's lip, a course under it, then the shade it throws
    out = Image.new('RGBA', (width + 6, 22))
    out.alpha_composite(wall(kit, width + 6, 10, 2), (0, 6))
    out.alpha_composite(lip(kit, width + 6), (0, 0))
    draw = ImageDraw.Draw(out)
    for y, alpha in ((16, 150), (17, 130), (18, 100), (19, 70), (20, 45), (21, 25)):
        draw.line((0, y, width + 5, y), fill=(*SHADE, alpha))

    return out


def shaft_corner(kit, height=410):
    # the wall's corner: stones long and short by turns, lit where they face the sun
    out = Image.new('RGBA', (20, height))
    face = toned(wall(kit, 20, height, 6), 1.12)
    for i, y in enumerate(range(0, height, CELL)):
        wide = 18 if i % 2 == 0 else 11
        stone = face.crop((0, y, wide, min(height, y + CELL)))
        out.alpha_composite(stone, (20 - wide, y))
        out.alpha_composite(toned(stone.crop((0, 0, 2, stone.height)), 1.2), (20 - wide, y))
        ImageDraw.Draw(out).line((20 - wide, y + CELL - 1, 19, y + CELL - 1), fill=(*SHADE, 90))

    return out


def underside(kit, width=384, fade=34):
    # what is under a terrace coming down into view: the kit's own underside course and its
    # teeth, the shade they throw, then nothing: it thins to clear so no straight edge is left
    out = np.zeros((CELL + fade, width, 4), np.uint8)
    strip = Image.new('RGBA', (width, CELL))
    for x in range(0, width, CELL):
        strip.alpha_composite(cells(kit, 4)[(x // CELL) % 6], (x, 0))
    out[:CELL] = np.asarray(strip)
    shade = np.array(SHADE)
    for y in range(fade):
        share = y / fade
        keep = BAYER[y % 4, np.arange(width) % 4] >= 0.25 + 0.75 * share
        out[CELL + y, keep, :3] = shade
        out[CELL + y, keep, 3] = int(150 * (1 - share))

    return Image.fromarray(out, 'RGBA')


def main():
    SHEETS.mkdir(parents=True, exist_ok=True)
    made = {'ride-canopy': canopy(), 'shaft-lip-tier': shaft_lip('kk-tier'), 'shaft-lip-top': shaft_lip('kk-top'),
            'shaft-corner-tier': shaft_corner('kk-tier'), 'shaft-corner-top': shaft_corner('kk-top'),
            'ride-underside-kk-tier': underside('kk-tier'), 'ride-underside-kk-top': underside('kk-top')}
    for name, piece in made.items():
        piece.save(SHEETS / f'{name}.png')
    print({name: piece.size for name, piece in made.items()})
    sky = Image.new('RGBA', (504, 300), (150, 196, 222, 255))
    sky.alpha_composite(made['ride-canopy'], (0, 0))
    sky.alpha_composite(made['shaft-lip-tier'], (10, 4))
    sky.alpha_composite(made['shaft-corner-tier'].crop((0, 0, 20, 200)), (260, 30))
    sky.alpha_composite(made['shaft-corner-top'].crop((0, 0, 20, 200)), (300, 30))
    sky.alpha_composite(made['shaft-lip-top'], (250, 240))
    sky.resize((1008, 600), Image.Resampling.NEAREST).save(HERE.parent / 'review/ride-art.png')


if __name__ == '__main__':
    main()
