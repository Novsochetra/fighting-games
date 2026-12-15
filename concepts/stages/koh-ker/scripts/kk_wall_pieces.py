"""Wall and ground pieces for Koh Ker's bare tiers and the road: the cornice's teeth, a drain, a
niche with a swift's nest, the top kit's split and cracked fill cells, the crane's winch drum to
stand on (a deck), and the gully's shaded earth back.
Writes `out/dress/`, `out/decks/`, `out/sheets/kit-kk-top-fill-variants.png` and
`review/wall-pieces.png`.
"""
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'preah-vihear/scripts'))
import pv_cut  # noqa: E402
from pv_cut import resized, trimmed  # noqa: E402

import kk_key  # noqa: E402
from kk_dress import OUT, REVIEW, contact  # noqa: E402
from kk_paths import DECKS, SHEETS  # noqa: E402
from kk_ramps import RAMPS, in_ramps, rgb  # noqa: E402
from kk_under import CELL, LIP, SHADE, cells, stone, toned  # noqa: E402
from kk_wall_marks import drain, niche  # noqa: E402

pv_cut.keyed = kk_key.keyed
TIMBER = [rgb(colour) for colour in RAMPS['timber']]

def gully_back(width=72, height=34, rooted=True):
    # shaded earth behind the gully's open part, two thirds of its height: its top a ragged line
    # of clods (no straight edge), roots let down its left side
    back = Image.new('RGBA', (width, height))
    row = cells('kk-road', 7)
    for y in range(0, height, CELL):
        for x in range(0, width, CELL):
            back.alpha_composite(row[(x // CELL + y // CELL * 3) % 8], (x, y))
    values = np.asarray(toned(back, 0.8, SHADE, 0.2)).copy()
    rng = np.random.default_rng(9)
    top = 3
    for x in range(width):
        top = int(np.clip(top + rng.integers(-1, 2), 0, 7))
        values[:top, x] = 0
    out = Image.fromarray(values, 'RGBA')
    draw = ImageDraw.Draw(out)
    for start in ((3, 8, 13) if rooted else ()):
        x = start
        for y in range(4, int(rng.integers(18, height))):
            x = int(np.clip(x + rng.choice((-1, 0, 0, 1)), 1, 20))
            draw.point((x, y), fill=(*TIMBER[3], 255))
            draw.point((x + 1, y), fill=(*TIMBER[1], 255))

    return out


def top_cells():
    # two more fill cells for the bare tiers, so the pillow block does not repeat to the screen's
    # foot: a block split into two courses with a stepped joint, and a cracked block; and the same
    # pair one step into shade for the deep rows
    base = cells('kk-top', 1)[0]
    joint = tuple(int(channel) for channel in np.asarray(base)[0, 0, :3])
    lit = tuple(int(channel) for channel in np.asarray(base)[2, 2, :3])
    split = base.copy()
    draw = ImageDraw.Draw(split)
    draw.line((0, 8, 15, 8), fill=(*joint, 255))
    draw.line((0, 9, 15, 9), fill=(*lit, 255))
    draw.line((6, 0, 6, 8), fill=(*joint, 255))
    draw.line((11, 9, 11, 15), fill=(*joint, 255))
    cracked = base.copy()
    draw = ImageDraw.Draw(cracked)
    # a hairline that jumps sideways as it goes down (a bowed line read as a bracket, over and over)
    for x, y in ((5, 2), (5, 3), (6, 4), (6, 5), (7, 6), (9, 6), (9, 7), (10, 8), (10, 9), (9, 10), (9, 11), (11, 12), (11, 13)):
        draw.point((x, y), fill=(*joint, 255))
    strip = Image.new('RGBA', (64, 16))
    for i, cell in enumerate((split, cracked, toned(split, 0.8, rgb(RAMPS['slate'][2]), 0.25), toned(cracked, 0.8, rgb(RAMPS['slate'][2]), 0.25))):
        strip.alpha_composite(cell, (i * 16, 0))

    return strip


def dentils(kit='kk-top', width=32):
    # a course of small teeth under a cornice, and the shade the cornice throws on them
    out = Image.new('RGBA', (width, 9))
    # the kit's lit stone, not a pixel of its lip, whose first rows may be grass or moss
    tooth, lit = stone(kit, 0.8), stone(kit, 0.97, LIP)
    draw = ImageDraw.Draw(out)
    for x in range(0, width, 4):
        draw.rectangle((x, 0, x + 2, 3), fill=(*tooth, 255))
        draw.point((x, 0), fill=(*lit, 255))

    for y, alpha in ((4, 130), (5, 100), (6, 70), (7, 45), (8, 20)):
        draw.line((0, y, width - 1, y), fill=(*SHADE, alpha))

    return out


def nest_niche(dress=OUT):
    out = niche(stone('kk-top', 0.8), 18, 16)
    nest = Image.open(dress / 'tp-nest.png').convert('RGBA')
    nest = nest.crop((0, 0, nest.width, nest.height)).resize((12, 6), Image.Resampling.NEAREST)
    out.alpha_composite(nest, (3, 8))

    return out


def winch_drum():
    # the crane's rope drum lying in its cradle, a plank over it: something to stand on
    rope = kk_key.keyed('kk-summit-crane-b', (168, 540, 240, 660)).rotate(90, expand=True)
    rope = in_ramps(trimmed(resized(rope, 28 / rope.width)), 0.5, 12)
    out = Image.new('RGBA', (36, 16))
    draw = ImageDraw.Draw(out)
    out.alpha_composite(rope.crop((0, 0, rope.width, min(rope.height, 11))), (4, 3))
    draw.rectangle((0, 0, 35, 2), fill=(*TIMBER[3], 255))
    draw.line((0, 0, 35, 0), fill=(*TIMBER[4], 255))
    draw.line((0, 3, 35, 3), fill=(*TIMBER[0], 255))
    for x in (1, 31):
        draw.rectangle((x, 4, x + 3, 15), fill=(*TIMBER[1], 255))
        draw.line((x, 4, x, 15), fill=(*TIMBER[3], 255))
    draw.line((0, 15, 35, 15), fill=(*TIMBER[0], 255))

    return out


def main():
    made = {'gully-back': gully_back(), 'gully-back-end': gully_back(22, 20, rooted=False),
            'top-dentils': dentils('kk-top'), 'tier-dentils': dentils('kk-tier'),
            'top-drain': drain(stone('kk-top', 0.8)), 'top-niche-nest': nest_niche()}
    for name, piece in made.items():
        piece.save(OUT / f'{name}.png')

    drum = winch_drum()
    drum.save(DECKS / 'kkWinchDrum.png')
    walks = json.loads((DECKS / 'walk.json').read_text())
    walks['kkWinchDrum'] = {'width': drum.width, 'height': drum.height, 'walk': 0}
    (DECKS / 'walk.json').write_text(json.dumps(walks, indent=2) + '\n')

    fill = top_cells()
    fill.save(SHEETS / 'kit-kk-top-fill-variants.png')

    shown = {**made, 'kkWinchDrum': drum, 'kit-kk-top-fill-variants': fill}
    contact(shown, scale=4, width=1500).save(REVIEW / 'wall-pieces.png')
    print({name: piece.size for name, piece in shown.items()})


if __name__ == '__main__':
    main()
