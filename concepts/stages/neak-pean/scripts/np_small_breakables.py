"""What breaks on the road: `sprites/lake/np-breakables.png`, ten frames of 48 x 30, whole and broken
by twos: the brown storage jar, the roped crate, the fish basket, the ash-glazed pot and the open crate.

    ~/flux3-env/bin/python np_small_breakables.py
"""
from PIL import Image

import np_art
from np_art import GAME, graded, pieces, save, trimmed
from np_crates import crates, wrecks
from np_small_cut import REWORK, lifted, on_cells
from np_touch import lay_again

THINGS = REWORK / 'e-things.png'
BASKETS = np_art.RAW / 'neak-pean/np-breakables-baskets_00001_.png'
ASH_JAR, ASH_SHARDS = (48, 648, 302, 930), (364, 674, 750, 932)
BASKET, BASKET_SPILT = (264, 32, 576, 368), (688, 72, 1096, 368)

# old and matte: beside the painted crates and jars of the dressing nothing here may shine
CLAY = ((0.94, 0.76, 0.56), 0.95)
OLD_STRAW = ((0.74, 0.74, 0.66), 0.6)
ASH = ((0.82, 0.92, 0.8), 0.8)


def toned(picture, how):
    multiply, saturation = how

    return graded(picture, multiply, saturation)


def shards(how, wide):
    """The jar's shards laid on one floor line: its broken foot in the middle, the rest about it."""
    group = lifted(THINGS, ASH_SHARDS, wide=wide, colours=20)
    found = sorted(pieces(group, gap=0, smallest=6), key=lambda piece: -piece.width * piece.height)
    foot, rest = found[0], found[1:5]
    out = Image.new('RGBA', (46, 22))
    middle = (out.width - foot.width) // 2
    lefts = (middle - 9, middle + foot.width - 2, middle - 16, middle + foot.width + 6)
    for piece, left in zip(rest[2:], lefts[2:]):
        out.alpha_composite(piece, (max(left, 0), out.height - piece.height))

    out.alpha_composite(foot, (middle, out.height - foot.height))
    for piece, left in zip(rest[:2], lefts[:2]):
        out.alpha_composite(piece, (max(left, 0), out.height - piece.height))

    return toned(trimmed(out), how)


def frames():
    clay, straw = CLAY, OLD_STRAW
    roped, _, opened = crates()
    roped_broken, opened_broken = wrecks()

    return [toned(lifted(THINGS, ASH_JAR, tall=24, colours=20), clay), shards(clay, 31),
            roped, roped_broken,
            toned(lifted(BASKETS, BASKET, tall=24, colours=30), straw),
            toned(lifted(BASKETS, BASKET_SPILT, wide=34, colours=30), straw),
            toned(lifted(THINGS, ASH_JAR, tall=22, colours=20), ASH), shards(ASH, 30),
            opened, opened_broken]


def main():
    made = frames()
    save(on_cells(made, (48, 30), 29), GAME / 'sprites/lake/np-breakables.png')
    lay_again(['sprites/lake/np-breakables.png'])
    print([piece.size for piece in made])


if __name__ == '__main__':
    main()
