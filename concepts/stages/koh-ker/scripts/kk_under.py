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

KITS = HERE.parents[3] / 'apps/web/games/steel-and-dust/assets/backdrops/koh-ker'
CELL = 16
SHADE = rgb(RAMPS['teal'][1])
LEAF = [rgb(colour) for colour in RAMPS['leaf']]


def cells(kit, row, count=8):
    atlas = Image.open(KITS / f'kit-{kit}.png').convert('RGBA')

    return [atlas.crop((i * CELL, row * CELL, (i + 1) * CELL, (row + 1) * CELL)) for i in range(count)]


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


def drain(frame, wide=22, tall=28):
    # a drain arch through the wall: pale voussoirs, cool dark inside, a trickle and its green stain
    kerb = rgb(frame)
    out = Image.new('RGBA', (wide, tall + 18))
    draw = ImageDraw.Draw(out)
    draw.pieslice((0, 0, wide - 1, wide - 1), 180, 360, fill=(*[int(channel) for channel in kerb], 255))
    draw.rectangle((0, wide // 2, wide - 1, tall - 1), fill=(*[int(channel) for channel in kerb], 255))
    draw.pieslice((3, 3, wide - 4, wide - 4), 180, 360, fill=(*rgb(RAMPS['teal'][0]), 255))
    draw.rectangle((3, wide // 2, wide - 4, tall - 1), fill=(*rgb(RAMPS['teal'][0]), 255))
    draw.rectangle((3, tall - 6, wide - 4, tall - 1), fill=(*rgb(RAMPS['teal'][2]), 255))
    for x in range(1, wide, 5):
        draw.point((x, wide // 2 + 2), fill=(*rgb(RAMPS['bleached'][1]), 255))
    draw.rectangle((0, tall, wide - 1, tall + 1), fill=(*[int(channel * 0.8) for channel in kerb], 255))
    rng = np.random.default_rng(7)
    for y in range(tall + 2, tall + 18):
        reach = max(1, 6 - (y - tall) // 3)
        for x in range(wide // 2 - reach, wide // 2 + reach):
            if rng.random() < 0.7:
                draw.point((x, y), fill=(*LEAF[int(rng.integers(1, 4))], 255))
    draw.line((wide // 2, tall - 4, wide // 2, tall + 17), fill=(*rgb(RAMPS['slate'][4]), 255))

    return out


def string_course(kit, wide=32):
    # a band of the kit's lip stone along the wall, a line of shade under it
    lip = Image.new('RGBA', (wide, 6))
    for x in range(0, wide, CELL):
        lip.alpha_composite(cells(kit, 0)[(x // CELL) * 3 % 8].crop((0, 1, CELL, 6)), (x, 0))
    ImageDraw.Draw(lip).line((0, 5, wide, 5), fill=(*SHADE, 150))

    return lip


def moss(seed, wide=18, tall=26):
    # a stain of moss running down from a joint, widest at its top
    rng = np.random.default_rng(seed)
    out = Image.new('RGBA', (wide, tall))
    draw = ImageDraw.Draw(out)
    for y in range(tall):
        reach = (wide / 2) * (1 - y / tall) ** 0.7
        for x in range(wide):
            if abs(x - wide / 2 + rng.normal(0, 1)) < reach and rng.random() < 0.8 - 0.4 * y / tall:
                draw.point((x, y), fill=(*LEAF[int(rng.integers(0, 3))], 255))

    return out


def crack(seed, tall=40):
    # a crack wandering down a wall, dark with a lit right lip
    rng = np.random.default_rng(seed)
    out = Image.new('RGBA', (12, tall))
    draw = ImageDraw.Draw(out)
    x = 5
    for y in range(tall):
        x = int(np.clip(x + rng.integers(-1, 2), 1, 9))
        draw.point((x, y), fill=(*rgb(RAMPS['teal'][1]), 255))
        if y % 3:
            draw.point((x + 1, y), fill=(*rgb(RAMPS['bleached'][3]), 200))

    return out


def niche(frame, wide=14, tall=18):
    # a small square niche in a wall face, cool dark inside, its sill lit
    lip = rgb(frame)
    out = Image.new('RGBA', (wide, tall))
    draw = ImageDraw.Draw(out)
    draw.rectangle((0, 0, wide - 1, tall - 1), fill=(*[int(channel * 0.85) for channel in lip], 255))
    draw.rectangle((2, 2, wide - 3, tall - 3), fill=(*rgb(RAMPS['teal'][1]), 255))
    draw.rectangle((2, tall - 5, wide - 3, tall - 3), fill=(*rgb(RAMPS['teal'][2]), 255))
    draw.line((0, tall - 1, wide - 1, tall - 1), fill=(*[int(channel) for channel in lip], 255))

    return out


def kit_pieces(kit, name, talls):
    out = {f'{name}-buttress-{tall}': buttress(kit, tall) for tall in talls}
    out[f'{name}-string'] = string_course(kit)

    return out


def pieces():
    out = kit_pieces('kk-moat', 'moat', (48, 64, 80, 96))
    out['moat-drain'] = drain(RAMPS['bleached'][3])
    out['moat-moss-a'] = moss(1)
    out['moat-moss-b'] = moss(2, 14, 34)
    out.update(kit_pieces('kk-tier', 'tier', (32, 48, 64, 80)))
    out['tier-niche'] = niche(RAMPS['honey'][3])
    out['tier-drain'] = drain(RAMPS['honey'][3])
    out.update(kit_pieces('kk-top', 'top', (32, 48, 64, 80)))
    out['top-niche'] = niche(RAMPS['bleached'][2])
    out['wall-crack-a'] = crack(3)
    out['wall-crack-b'] = crack(5, 56)

    return out


def main():
    made = pieces()
    for name, piece in made.items():
        piece.save(OUT / f'{name}.png')
    sheet = contact(made, scale=5, width=900)
    back = Image.new('RGBA', sheet.size, (176, 86, 48, 255))
    back.alpha_composite(sheet.convert('RGBA').point(lambda value: value))
    contact(made, scale=5, width=900).save(REVIEW / 'under-sheet.png')
    print({name: piece.size for name, piece in made.items()})


if __name__ == '__main__':
    main()
