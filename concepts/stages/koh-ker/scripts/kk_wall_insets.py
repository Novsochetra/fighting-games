"""What is set into Koh Ker's walls and big fills: sockets where facing blocks were pried out, a
crowbar left in a joint, lichen streaks, fig roots, the road fill's roots, boulder, buried block
and burrow, and a gecko.
Writes `out/dress/` and `review/wall-insets.png`.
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
from kk_ramps import RAMPS, in_ramps, rgb  # noqa: E402
from kk_under import CELL, toned, wall  # noqa: E402

pv_cut.keyed = kk_key.keyed
TIMBER = [rgb(colour) for colour in RAMPS['timber']]
EARTH_ROOTS = [rgb(colour) for colour in RAMPS['earth']] + [rgb(RAMPS['timber'][4])]

def socket(core_kit, blocks, tall=8):
    # where a facing block was pried out: the red core showing in a hole with a dark top edge and
    # a lit sill, a chip or two left on the sill
    width = blocks * CELL
    core = toned(wall(core_kit, width, CELL, 5).crop((0, 4, width, 4 + tall)), 0.8)
    out = Image.new('RGBA', (width, tall + 1))
    out.alpha_composite(core, (0, 0))
    draw = ImageDraw.Draw(out)
    draw.line((0, 0, width - 1, 0), fill=(*rgb(RAMPS['teal'][0]), 255))
    draw.line((0, 1, width - 1, 1), fill=(*rgb(RAMPS['laterite'][0]), 255))
    draw.line((0, tall, width - 1, tall), fill=(*rgb(RAMPS['honey'][4]), 255))
    draw.point((3, tall - 1), fill=(*rgb(RAMPS['honey'][3]), 255))
    draw.point((width - 5, tall - 1), fill=(*rgb(RAMPS['honey'][3]), 255))

    return out


def dark_socket(blocks, tall=10):
    width = blocks * CELL - 2
    out = Image.new('RGBA', (width, tall))
    draw = ImageDraw.Draw(out)
    draw.rectangle((0, 0, width - 1, tall - 1), fill=(*rgb(RAMPS['slate'][0]), 255))
    draw.rectangle((1, tall - 3, width - 2, tall - 2), fill=(*rgb(RAMPS['slate'][1]), 255))
    draw.line((0, tall - 1, width - 1, tall - 1), fill=(*rgb(RAMPS['bleached'][3]), 255))

    return out


def crowbar():
    # a crowbar left in a joint, its bent claw up
    out = Image.new('RGBA', (14, 12))
    draw = ImageDraw.Draw(out)
    draw.line((1, 11, 11, 2), fill=(*rgb(RAMPS['teal'][1]), 255))
    draw.line((2, 11, 12, 2), fill=(*rgb('#6c7c84'), 255))
    draw.line((12, 2, 13, 0), fill=(*rgb('#a4b4b8'), 255))
    draw.point((11, 1), fill=(*rgb(RAMPS['teal'][1]), 255))

    return out


def streak(ramp, seed, wide=10, tall=30, shades=(0, 1)):
    # a stain run down a wall from a joint
    rng = np.random.default_rng(seed)
    out = Image.new('RGBA', (wide, tall))
    draw = ImageDraw.Draw(out)
    for y in range(tall):
        reach = (wide / 2) * (1 - y / tall) ** 0.6
        for x in range(wide):
            if abs(x - wide / 2 + rng.normal(0, 0.8)) < reach and rng.random() < 0.75 - 0.5 * y / tall:
                draw.point((x, y), fill=(*rgb(RAMPS[ramp][shades[int(rng.integers(0, len(shades)))]]), 150))

    return out


def roots(seed, wide=26, tall=40, colours=TIMBER):
    # roots let down a wall face: a few strands that wander and fork, lit on their left
    rng = np.random.default_rng(seed)
    out = Image.new('RGBA', (wide, tall))
    draw = ImageDraw.Draw(out)
    for start in rng.integers(3, wide - 3, 5):
        x, length = int(start), int(rng.integers(tall // 2, tall))
        for y in range(length):
            x = int(np.clip(x + rng.choice((-1, 0, 0, 0, 1)), 1, wide - 2))
            draw.point((x, y), fill=(*colours[3 if y < length * 0.6 else 2], 255))
            draw.point((x + 1, y), fill=(*colours[1], 255))
            if rng.random() < 0.08:
                for step in range(int(rng.integers(3, 7))):
                    draw.point((x - 1 - step, y + step), fill=(*colours[2], 255))

    return out


def burrow():
    out = Image.new('RGBA', (13, 9))
    draw = ImageDraw.Draw(out)
    draw.ellipse((0, 0, 12, 8), fill=(*rgb(RAMPS['earth'][0]), 255))
    draw.ellipse((2, 1, 10, 6), fill=(*rgb(RAMPS['teal'][0]), 255))
    draw.arc((0, 0, 12, 8), 20, 160, fill=(*rgb(RAMPS['earth'][4]), 255))

    return out


def boulder():
    # a stone the earth holds: the moat sheet's mossy kerb stone, larger, sunk into the fill's own
    # shade (a lump of the fill painting read as a red ball with a ring round it)
    stone = Image.open(OUT / 'mt-kerbstone.png').convert('RGBA')
    stone = stone.resize((round(stone.width * 1.7), round(stone.height * 1.7)), Image.Resampling.NEAREST)
    values = np.asarray(toned(stone, 0.72, rgb(RAMPS['earth'][2]), 0.3)).copy()
    rng = np.random.default_rng(2)
    for x in range(values.shape[1]):
        values[values.shape[0] - 3 - int(rng.integers(0, 3)):, x] = 0

    return trimmed(Image.fromarray(values, 'RGBA'))


def buried_block():
    # a carved block the earth has half taken: the rosette block, its lower edge under soil
    rosette = sheet_pieces('kk-tile-blocks-carved', None, 4)[4][1]
    block = trimmed(resized(rosette, 20 / rosette.width))
    values = np.asarray(in_ramps(toned(block, 0.78), 0.5, 16)).copy()
    rng = np.random.default_rng(3)
    for x in range(values.shape[1]):
        values[values.shape[0] - 5 - int(rng.integers(0, 3)):, x] = 0

    return trimmed(Image.fromarray(values, 'RGBA'))


def gecko():
    piece = sheet_pieces('kk-life-critters', None, 5)[2][1]

    return in_ramps(trimmed(resized(piece, 12 / piece.height)), 0.4, 12)


def main():
    made = {
        'tier-socket-a': socket('kk-moat', 1), 'tier-socket-b': socket('kk-moat', 2),
        'top-socket': dark_socket(1),
        'tier-crowbar': crowbar(),
        'tier-lichen-a': streak('honey', 1, 10, 30), 'tier-lichen-b': streak('teal', 2, 8, 22, (2, 3)),
        'top-lichen-a': streak('slate', 3, 10, 26, (1, 2)), 'top-lichen-b': streak('straw', 4, 8, 18, (0, 1)),
        'tier-figroots-a': roots(1), 'tier-figroots-b': roots(2, 20, 56),
        'rd-inset-roots-a': roots(5, 30, 26, EARTH_ROOTS), 'rd-inset-roots-b': roots(6, 22, 34, EARTH_ROOTS),
        'rd-inset-boulder': boulder(), 'rd-inset-block': buried_block(), 'rd-inset-burrow': burrow(),
        'gecko': gecko(),
    }
    for name, piece in made.items():
        piece.save(OUT / f'{name}.png')

    contact(made, scale=4, width=1560).save(REVIEW / 'wall-insets.png')
    print({name: piece.size for name, piece in made.items()})


if __name__ == '__main__':
    main()
