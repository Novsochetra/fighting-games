"""The Dig's scenery: the hall the raiders have dug under the temple. Footings of brick and laterite
stand in dusty daylight that thins with depth; timber frames, lamplit galleries and stores stand
nearer; the day falls through broken wells in the roof, and roots come down with it.

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_layers_east_dig.py [name ...]
"""
import sys

from sp_layers_east import Strip, cut, flipped, glowing, hazed, store, toned
from sp_layers_east_plants import strands
from sp_layers_east_walls import bank, beam, brace, column, footing, plain, post, ragged, roof, strata, wall

DUST = (74, 86, 82)
SHADE = (30, 38, 42)
AMBER = (255, 176, 84)
DAY = (168, 212, 232)
WOOD = [(30, 34, 36), (74, 66, 54), (128, 112, 84)]
ROOTS = [(40, 48, 48), (104, 106, 90), (170, 168, 138)]

STORE = ('shaft-dig-r2b', (232, 962, 552, 1340))
PANEL = ('dig-back', (0, 30, 1120, 516))
STONES = ('dig-back', (92, 142, 424, 414))
BASKETS_IN = ('dig-back', (540, 142, 1010, 414))
LINTELS = ('dig-near-r2b', (270, 387, 444, 565))
TABLE = ('dig-near-r2b', (476, 397, 731, 565))
BASKETS = ('dig-near-r2b', (759, 476, 1117, 564))
WINDLASS = ('dig-near-r2b', (1140, 394, 1338, 565))
FRAME = ('dig-near-r2b', (38, 365, 239, 565))


def back():
    # the hill itself, bare rock in cool shade with the diggers' lamps far along it
    strip = Strip(504, fill=DUST)
    for x, flip in ((-40, False), (257, True), (554, False)):
        strip.hang(strata(flip), x, 62)
        strip.hang(strata(not flip), x - 90, -36)

    strip.lay(bank(504, 60, 3), 0, 215)
    rock = hazed(toned(strip.image, 0.42, 0.42), DUST, 0.42)
    rock = glowing(rock, [(52, 118, 70, 40), (330, 124, 90, 46), (474, 120, 60, 36)], AMBER, 0.7, 0.16)

    return store(glowing(rock, [(214, 40, 90, 120), (420, 30, 60, 100)], DAY, 0.7, 0.14), 'back-dig', 32)


def far():
    strip = Strip(560)
    look = (0.6, 0.55)
    for x, y, wide in ((-10, 66, 150), (120, 58, 130), (300, 70, 180), (440, 60, 130)):
        strip.hang(toned(beam(wide), *look), x, y)

    for x, wide, kinds in ((60, 30, ('laterite', 'laterite')), (214, 48, ('brick', 'laterite')), (326, 26, ('laterite', 'laterite')), (446, 44, ('brick', 'laterite'))):
        strip.lay(toned(footing(wide, 212, kinds), *look), x, 204)

    for x, foot, run, flip in ((104, 126, 40, False), (178, 122, 36, True), (396, 130, 50, False), (506, 126, 36, False)):
        prop = brace(run, 46, WOOD)
        strip.lay(toned(flipped(prop) if flip else prop, 0.9, 0.6), x, foot)

    # one alone: a second, farther on, shone through the hoist's frame and turned green in its beam of day
    # its frame is low, for as often as not a pier stands before half of it
    strip.lay(toned(plain(*STORE), 0.68, 0.72), 126, 180)

    strip.hang(toned(roof(560, 78, 5), 1.1, 0.5), 0, 0)
    strip.lay(toned(bank(560, 46, 4), 1.0, 0.5), 0, 215)
    hall = hazed(strip.image, DUST, 0.36)

    return store(glowing(hall, [(155, 148, 74, 56)], AMBER, 0.8, 0.2), 'dig-far', 40)


def mid():
    strip = Strip(700)
    for x, y, wide in ((0, 56, 220), (300, 62, 180), (520, 54, 190)):
        strip.hang(toned(beam(wide), 0.75, 0.6), x, y)

    strip.lay(toned(plain(*PANEL), 0.55, 0.6), 214, 200)
    for x, wide, kinds in ((40, 40, ('brick', 'laterite')), (178, 34, ('laterite', 'laterite')), (424, 50, ('brick', 'laterite')), (604, 40, ('laterite', 'laterite'))):
        strip.lay(toned(footing(wide, 214, kinds), 0.5, 0.6), x, 206)

    for x in (118, 372, 540, 668):
        strip.lay(toned(post(160), 0.8, 0.6), x, 202)

    for x, foot, run, flip in ((134, 120, 44, False), (330, 126, 44, True), (556, 118, 46, False)):
        prop = brace(run, 54, WOOD)
        strip.lay(flipped(prop) if flip else prop, x, foot)

    strip.lay(toned(cut(*FRAME), 0.6, 0.6), 134, 202)
    strip.lay(toned(column(214), 0.6, 0.6), 4, 208)
    strip.lay(toned(column(214), 0.55, 0.6), 486, 210, True)
    for at, (x, wide, long) in enumerate(((96, 24, 100), (290, 40, 88), (470, 18, 114), (640, 30, 94))):
        strip.hang(toned(strands(wide, long, 40 + at, ROOTS), 0.7), x, 0)

    strip.lay(toned(bank(700, 40, 9), 0.95, 0.6), 0, 215)
    nearer = hazed(strip.image, SHADE, 0.16)

    return store(glowing(nearer, [(420, 120, 80, 60), (150, 176, 60, 46), (600, 170, 60, 46)], AMBER, 0.9, 0.12), 'dig-mid', 40)


# where the roof is broken, by the road's own columns: the hole he fell through, the store's, the
# drift's and the hoist's bay
WELLS = ((-20, 104, 1), (296, 344, 2), (456, 504, 3), (712, 920, 4))


def wells():
    # the broken roof seen up through each hole: courses of brick, white with day at the top, roots
    strip = Strip(984, 84)
    for left, right, seed in WELLS:
        wide = right - left + 24
        shaft = hazed(toned(wall('brick', wide, 84), 0.58, 0.5), (70, 92, 100), 0.35)
        shaft = glowing(shaft, [(wide * 0.45, -26, wide * 0.75, 92)], DAY, 1.3, 1.0, 8)
        strip.hang(ragged(shaft, seed, 20), left - 12, 0)
        for side, x in enumerate((left - 8, right - 22)):
            strip.hang(toned(strands(24, 70 - 10 * side, 60 + seed * 2 + side, ROOTS), 0.9), x, 0)

    return store(strip.image, 'dig-wells', 24)


def near():
    strip = Strip(880)
    for x, piece, foot, flip in (
        (150, BASKETS, 198, False), (262, WINDLASS, 200, False), (360, LINTELS, 200, False),
        (452, TABLE, 200, False), (640, BASKETS, 188, True), (770, LINTELS, 186, True),
    ):
        strip.lay(toned(cut(*piece), 0.62, 0.7), x, foot, flip)

    strip.lay(toned(bank(880, 26, 21, humps=8), 0.8, 0.6), 0, 215)

    return store(hazed(strip.image, SHADE, 0.16), 'dig-near', 32)


def front():
    # dark roots and a slack rope near the eye, in the roof's own gaps, clear of the fight, and none at the last
    # stop of the camera, where the hoist's ride would show them cut off over the zone
    strip = Strip(1100, 130)
    for at, (x, wide, long) in enumerate((
        (30, 30, 96), (70, 14, 128), (250, 18, 70), (430, 34, 88), (590, 14, 120), (610, 26, 72),
    )):
        strip.hang(strands(wide, long, 80 + at, ROOTS, 4), x, 0)

    return store(hazed(strip.image, SHADE, 0.6), 'dig-front', 8)


LAYERS = {'back': back, 'far': far, 'mid': mid, 'near': near, 'wells': wells, 'front': front}


if __name__ == '__main__':
    for name in sys.argv[1:] or LAYERS:
        LAYERS[name]()
