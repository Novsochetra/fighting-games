"""What breaks up the tall walls under Koh Ker's raised ground (the build spec's "Changes"): buttress
piers, a drain arch, a string course and moss stains for the Moat's laterite, built from the
exported kit's own cells so they are the wall's own material. They are set as dressing under the
walk line (a negative raise). Writes `out/dress/<name>.png` and `review/under-sheet.png`.
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / 'preah-vihear/scripts'))

from kk_dress import OUT, REVIEW, contact  # noqa: E402
from kk_ramps import RAMPS, rgb  # noqa: E402
from kk_wall_marks import crack, drain, moss, niche  # noqa: E402

KITS = HERE.parents[3] / 'apps/web/games/steel-and-dust/assets/backdrops/koh-ker'
CELL = 16
LIP, FILL = (0, 6), (CELL, 2 * CELL)
SHADE = rgb(RAMPS['teal'][1])


def cells(kit, row, count=8):
    atlas = Image.open(KITS / f'kit-{kit}.png').convert('RGBA')

    return [atlas.crop((i * CELL, row * CELL, (i + 1) * CELL, (row + 1) * CELL)) for i in range(count)]


def stone(kit, share, rows=FILL):
    # frames and sills drawn by hand in fixed ramp colours kept batch 1's stone when the kits were
    # cut again
    atlas = np.asarray(Image.open(KITS / f'kit-{kit}.png').convert('RGBA'))[rows[0]:rows[1]]
    solid = atlas[atlas[..., 3] > 0][:, :3]
    order = np.argsort(solid @ np.array([0.3, 0.59, 0.11]), kind='stable')

    return tuple(int(channel) for channel in solid[order[min(len(order) - 1, int(len(order) * share))]])


def toned(image, factor, toward=None, amount=0.0):
    values = np.asarray(image).astype(float)
    values[..., :3] *= factor
    if toward:
        values[..., :3] += (np.array(toward) - values[..., :3]) * amount

    return Image.fromarray(np.clip(values, 0, 255).astype(np.uint8), 'RGBA')


def wall(kit, width, height, seed=0):
    # a stretch of the kit's fill, its cells in a fixed shuffled order
    fill = cells(kit, 1)
    order = np.random.default_rng(seed).permutation(64)
    out = Image.new('RGBA', (width, height))
    for j, y in enumerate(range(0, height, CELL)):
        for i, x in enumerate(range(0, width, CELL)):
            out.alpha_composite(fill[order[(i + 3 * j) % 64] % 8], (x, y))

    return out


def buttress(kit, tall, wide=20, shadow=4):
    # a pier standing out of the wall: its cap is the kit's own lip, its shaft the fill a little
    # brighter with a lit left edge and a shaded right one, and it throws a shadow on the wall
    out = Image.new('RGBA', (wide + shadow + 2, tall))
    shaft = toned(wall(kit, wide, tall, seed=tall), 1.1)
    out.alpha_composite(shaft, (1, 0))
    out.alpha_composite(toned(shaft.crop((0, 0, 2, tall)), 1.22), (1, 0))
    out.alpha_composite(toned(shaft.crop((wide - 3, 0, wide, tall)), 0.72, SHADE, 0.25), (wide - 2, 0))
    cap = cells(kit, 0)[2].crop((0, 0, CELL, 6)).resize((wide + 2, 6), Image.Resampling.NEAREST)
    out.alpha_composite(cap, (0, 0))
    foot = toned(wall(kit, wide + 2, 6, seed=tall + 1), 0.95)
    out.alpha_composite(foot, (0, tall - 6))
    cast = Image.new('RGBA', (shadow, tall - 4), (*SHADE, 70))
    out.alpha_composite(cast, (wide + 2, 4))

    return out


def string_course(kit, wide=32):
    # a band of the kit's lip stone along the wall, a line of shade under it
    lip = Image.new('RGBA', (wide, 6))
    for x in range(0, wide, CELL):
        lip.alpha_composite(cells(kit, 0)[(x // CELL) * 3 % 8].crop((0, 1, CELL, 6)), (x, 0))
    ImageDraw.Draw(lip).line((0, 5, wide, 5), fill=(*SHADE, 150))

    return lip


def kit_pieces(kit, name, talls):
    out = {f'{name}-buttress-{tall}': buttress(kit, tall) for tall in talls}
    out[f'{name}-string'] = string_course(kit)

    return out


def pieces():
    out = kit_pieces('kk-moat', 'moat', (48, 64, 80, 96))
    out['moat-drain'] = drain(rgb(RAMPS['bleached'][3]))
    out['moat-moss-a'] = moss(1)
    out['moat-moss-b'] = moss(2, 14, 34)
    out.update(kit_pieces('kk-tier', 'tier', (32, 48, 64, 80)))
    out['tier-niche'] = niche(stone('kk-tier', 0.8))
    out['tier-drain'] = drain(stone('kk-tier', 0.8))
    out.update(kit_pieces('kk-top', 'top', (32, 48, 64, 80)))
    out['top-niche'] = niche(stone('kk-top', 0.8))
    out['wall-crack-a'] = crack(3)
    out['wall-crack-b'] = crack(5, 56)

    return out


def main():
    made = pieces()
    for name, piece in made.items():
        piece.save(OUT / f'{name}.png')
    contact(made, scale=5, width=900).save(REVIEW / 'under-sheet.png')
    print({name: piece.size for name, piece in made.items()})


if __name__ == '__main__':
    main()
