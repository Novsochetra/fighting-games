"""What the Koh Ker rides show besides the shaft: the inner court's masonry under the hoist's
start, the foot of each lift tower, and what passes once on a shaft (the looters' ledge, a rope's
end swinging, swifts).
Writes `out/dress/`, `out/sheets/ride-moat-base.png` and `review/ride-pieces.png`.
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'preah-vihear/scripts'))
import pv_cut  # noqa: E402
from pv_cut import resized, sheet_pieces, trimmed  # noqa: E402

import kk_key  # noqa: E402
from kk_dress import OUT, REVIEW, contact  # noqa: E402
from kk_paths import SHEETS  # noqa: E402
from kk_ramps import RAMPS, rgb  # noqa: E402
from kk_under import SHADE, buttress, string_course, toned, wall  # noqa: E402
from kk_wall_marks import drain  # noqa: E402

pv_cut.keyed = kk_key.keyed
TIMBER = [rgb(colour) for colour in RAMPS['timber']]

def moat_base(width=384, height=300):
    # what the inner court stands on, to scroll down with it under the hoist: the court's own
    # masonry with its strings, piers and a drain, darker course by course, ending in deep shade
    out = wall('kk-moat', width, height, 21)
    values = np.asarray(out).astype(float)
    deep = np.array(rgb(RAMPS['laterite'][0]))
    for y in range(height):
        share = min(0.75, y / height * 1.1)
        values[y, :, :3] += (deep - values[y, :, :3]) * share
    out = Image.fromarray(values.astype(np.uint8), 'RGBA')
    for y in (28, 62, 130, 198):
        for x in range(0, width, 32):
            out.alpha_composite(toned(string_course('kk-moat'), 1 - y / height * 0.6), (x, y))
    for x in (10, 108, 206, 300):
        out.alpha_composite(toned(buttress('kk-moat', 96), 0.9), (x, 6))
    out.alpha_composite(drain(rgb(RAMPS['bleached'][3])), (58, 80))
    out.alpha_composite(drain(rgb(RAMPS['bleached'][3])), (252, 150))

    return out


def tower_foot():
    # a lift tower's foot: the post standing in a stone shoe
    out = Image.new('RGBA', (34, 18))
    draw = ImageDraw.Draw(out)
    draw.rectangle((9, 0, 24, 9), fill=(*TIMBER[1], 255))
    draw.rectangle((9, 0, 11, 9), fill=(*TIMBER[3], 255))
    draw.rectangle((22, 0, 24, 9), fill=(*TIMBER[0], 255))
    draw.rectangle((4, 8, 29, 12), fill=(*rgb(RAMPS['bleached'][2]), 255))
    draw.rectangle((0, 12, 33, 17), fill=(*rgb(RAMPS['bleached'][1]), 255))
    draw.line((4, 8, 29, 8), fill=(*rgb(RAMPS['bleached'][4]), 255))
    draw.line((0, 12, 3, 12), fill=(*rgb(RAMPS['bleached'][3]), 255))
    draw.line((0, 17, 33, 17), fill=(*rgb(RAMPS['teal'][1]), 255))

    return out


def shaft_ledge():
    # a looters' ledge on the wall: two brackets, a plank, a lantern and a crowbar left on it
    out = Image.new('RGBA', (46, 30))
    draw = ImageDraw.Draw(out)
    draw.rectangle((0, 14, 45, 16), fill=(*TIMBER[3], 255))
    draw.line((0, 17, 45, 17), fill=(*TIMBER[0], 255))
    for x in (5, 36):
        draw.rectangle((x, 17, x + 2, 28), fill=(*TIMBER[1], 255))
        draw.line((x + 3, 18, x + 9, 27), fill=(*TIMBER[2], 255))
    lantern = Image.open(OUT / 'tr-lantern.png').convert('RGBA')
    out.alpha_composite(lantern.crop((0, max(0, lantern.height - 14), lantern.width, lantern.height)), (8, 0))
    draw.line((24, 13, 40, 9), fill=(*rgb('#6c7c84'), 255))
    draw.line((40, 9, 42, 7), fill=(*rgb('#a4b4b8'), 255))
    shade = Image.new('RGBA', (46, 5), (*SHADE, 70))
    out.alpha_composite(shade, (4, 18))

    return out


def rope_frames(length=64):
    # a rope end hanging off the wall, swinging: three frames, its knot at the foot
    frames = {}
    for i, lean in enumerate((-4, 0, 4)):
        out = Image.new('RGBA', (13, length))
        draw = ImageDraw.Draw(out)
        for y in range(length - 4):
            x = 6 + round(lean * (y / length) ** 1.6)
            draw.point((x, y), fill=(*TIMBER[3 if y % 3 else 4], 255))
            draw.point((x + 1, y), fill=(*TIMBER[1], 255))
        foot = 6 + lean
        draw.rectangle((foot - 1, length - 5, foot + 2, length - 1), fill=(*TIMBER[2], 255))
        frames[f'shaft-rope-{i}'] = out

    return frames


def swifts():
    found = sheet_pieces('kk-life-birds', (1040, 380, 1368, 768), 3)[:3]

    return {f'swift-{i}': trimmed(resized(piece, 7 / piece.height)) for i, (_, piece) in enumerate(found)}


def main():
    made = {'shaft-ledge': shaft_ledge(), 'shaft-tower-foot': tower_foot(), **rope_frames(), **swifts()}
    for name, piece in made.items():
        piece.save(OUT / f'{name}.png')

    base = moat_base()
    base.save(SHEETS / 'ride-moat-base.png')

    contact(made, scale=4, width=1500).save(REVIEW / 'ride-pieces.png')
    base.save(REVIEW / 'ride-moat-base.png')
    print({name: piece.size for name, piece in made.items()}, base.size)


if __name__ == '__main__':
    main()
