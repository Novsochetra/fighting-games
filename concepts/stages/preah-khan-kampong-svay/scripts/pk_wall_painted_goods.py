"""What can be broken on the Outer Wall's painted screen, out of ChatGPT's paintings: three glazed jars, two clay pots and
a stone the raiders have roped, each whole and broken (`pk_wall_painted_shards.py`). They are the cells after the thirty of
`pk_breakables.py` on its sheet; run this again after that script. And the raiders' keg.

    ~/flux3-env/bin/python pk_wall_painted_goods.py
"""
import numpy as np
from PIL import Image

from pk_sheet import OUT, PICTURES, onto, palette_of, picture_of, solid
from pk_wall_painted_cut import ROPED, WORKS, cut, keyed, lay_on, there_and_back, under
from pk_wall_painted_grade import like, warmed
from pk_wall_painted_keg import sheet_of_kegs
from pk_wall_painted_pieces import coping
from pk_wall_painted_save import written
from pk_wall_painted_shards import CELL, MIDDLE, broken, darkest, edged
from pk_wall_painted_tones import flat, toned

SPRITES = OUT.parents[1] / 'sprites'
SHEET = SPRITES / 'lake' / 'pk-breakables.png'
KEG = SPRITES / 'fx' / 'pkKeg.png'
OLD_CELLS = 30
JARS = 'pk-gallery-pieces-pixel'
# the jars are painted three times as large as the game needs them: every third pixel is kept
JAR, FIRSTS, THIRD = (17, 56, 78, 147), (0, 2), 3
# every third row misses the fine lines of its mouth. For the walls of the two ends its lip, the dark under that and the ring of
# its neck are kept row by row, and only from here on every third
MOUTH, SHOULDER = (6, 7, 9, 13), 16
# a pot beside a shrine, whose cold pillar and step show round it: how far it reaches to either side of its middle, row by
# row from its rim down. In as few colours as the jars its shine is no soft one
POT, REACHES = (472, 233, 493, 252), (8, 8, 8, 7, 8, 9, 9, 10, 10, 10, 10, 10, 9, 9, 9, 8, 7, 6, 6)
COLD, POT_COLOURS = 0.62, 12
# the rope that goes over the hoist's beam goes twice round a coping. The first rows lie on the upper edge; dark to light its
# tones, and where each begins
OVER_THE_BEAM, ROPE_TOP, ROPES_AT = (277, 43, 280, 50), 2, (5, 19)
ROPE, ROPE_LIGHTS = ((78, 46, 28), (128, 84, 46), (180, 126, 68), (226, 172, 98)), (58, 82, 140)
GLAZE = {'colour': (92, 54, 36), 'calm': 0.85, 'most': 186}
CLAY = {'colour': (98, 58, 39), 'calm': 0.95, 'most': 150}
# the brown of the coping it stands on
STONE = {'colour': (126, 92, 61), 'calm': 0.95, 'most': 226}
# a glaze in so many tones: more of them speckle at the game's size
TONES = 6
# the first jar stands in a hall as brown as its glaze, so its own darkest tone lies round it: over and left of its mouth and
# neck, so many rows, and all round what is left of it
EDGED = 11
# what is left of each of the six pots: its foot, the shards left of it and right of it from the nearest on, and `-` before
# what is turned over, so its light lies on the side the whole pot has it. Two of one form never lie alike, and the last has
# none at its right: it stands at the end of a floor
BROKEN = [
    ('-slim', ['slim-c'], ['-wide-b']), ('slim', ['slim-a'], ['low-c']), ('-low', ['slim-b'], ['wide-a']),
    ('-wide', ['-slim-c'], ['low-b']), ('-low', ['-low-a'], ['wide-c']), ('wide', ['wide-b', '-wide-c'], []),
]
# what is left of the stone: both end stones of a painted heap, and how far from the middle each lies
RUBBLE = [((138, 176, 151, 183), -12), ((91, 177, 100, 183), 5)]


def sheet_of(name):
    return np.array(Image.open(PICTURES / f'{name}.png').convert('RGB')).astype(float)


def roped():
    """The rope as it goes over the hoist's beam, its dark side to the right, from the stone's upper edge to its lower one."""
    block = coping('p', 'grey')
    over = cut(WORKS, OVER_THE_BEAM)
    rope = under(over[:ROPE_TOP], over[ROPE_TOP:][there_and_back(len(over) - ROPE_TOP, len(block) - ROPE_TOP)])
    for column in ROPES_AT:
        lay_on(block, toned(rope, ROPE, ROPE_LIGHTS, 0), column, 0)

    return block


def cell(*placed):
    on = np.zeros((CELL[1], CELL[0], 4))
    for piece, column in placed:
        lay_on(on, piece, column, CELL[1] - piece.shape[0])

    return on


def standing(piece):
    piece = piece[:np.flatnonzero(solid(piece).any(1))[-1] + 1]

    return cell((piece, MIDDLE - piece.shape[1] // 2))


def pot():
    """Where the pillar's cold light lies on its edge, it takes the next brown of the same row."""
    x0, y0, x1, y1 = POT
    art = sheet_of(JARS)[y0:y1, x0:x1]
    inside = np.abs(np.arange(x1 - x0) - (x1 - x0) // 2) <= np.array(REACHES)[:, None]
    cold = art[..., 2] > COLD * art[..., 0]
    out, todo = art.copy(), cold & inside
    for step in range(1, (x1 - x0) // 2):
        found = todo & ~np.roll(cold, -step, 1)
        out[found] = np.roll(art, -step, 1)[found]
        todo &= ~found
    piece = like(warmed(np.dstack([out, inside * 255.0])), **CLAY)

    return onto(piece, palette_of([piece], POT_COLOURS))


def whole_jar():
    raw = keyed(sheet_of(JARS), JAR)
    raw = raw[np.r_[MOUTH, SHOULDER:len(raw):THIRD]][:, ::THIRD]

    return flat(like(warmed(raw), **GLAZE), TONES, len(MOUTH) + 1)


def goods():
    jars = [flat(like(warmed(keyed(sheet_of(JARS), JAR)[first::THIRD, first::THIRD]), **GLAZE), TONES) for first in FIRSTS]
    # those of the two ends: the jar with its mouth, its light side to either side, and between them the clay pot in as few tones
    jar, plain = whole_jar(), flat(pot(), TONES, len(MOUTH))
    pots = [*jars, pot(), jar[:, ::-1], plain, jar]
    # a broken one wears the few tones of its clay, not the soft shine
    clays = [*jars, plain, *pots[3:]]
    cells = [one for whole, clay, left in zip(pots, clays, BROKEN) for one in (standing(whole), broken(clay, *left))]
    cells[:2] = edged(cells[0], darkest(cells[0]), EDGED), broken(jars[0], *BROKEN[0], in_the_hall=True)

    rubble = [(flat(like(warmed(keyed(ROPED, box)), **STONE), 5), MIDDLE + aside) for box, aside in RUBBLE]

    return [*cells[:6], standing(roped()), cell(*rubble), *cells[6:]]


def sheet():
    old = np.array(Image.open(SHEET).convert('RGBA')).astype(float)[:, :OLD_CELLS * CELL[0]]
    # each in its own colours, or the stone takes the glaze's
    new = np.concatenate([onto(one, palette_of([one], 24)) for one in goods()], 1)

    return np.concatenate([old, new], 1)


def main():
    written(picture_of(sheet()), SHEET)
    written(picture_of(sheet_of_kegs()), KEG)
    print(SHEET.name, sheet().shape[1] // CELL[0], 'cells')


if __name__ == '__main__':
    main()
