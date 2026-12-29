"""The Sangker Bridge behind the road: air. A thin far shore with the mock screen's palms, a few boats
and stakes on the wide water, and at the end the bank under the hill."""
from pb_layers_day_kit import aired, blank, folded, laid_on, mirrored, ramp
from pb_layers_day_river import dark, fronts
from pb_layers_day_hill import BLUE, low_woods
from pb_layers_day_shore import hedge, palms
from pb_layers_day_stands import AIR, bar, clean, moored, sandy
from pb_layers_day_water import RIVER, Afloat
from pb_layers_day_kit import tapered

WATER = ramp(RIVER)
SHORE = 117


def far():
    """500 columns: the hedge and the palms on the left, then only a low line of woods."""
    river = Afloat(500, WATER, seed=11, line='#e9edcf')
    air = lambda piece, share=0.24: aired(piece, AIR, share, 18)
    line = aired(low_woods(9, 230), BLUE, 0.5, 12)
    for x in (118, 300):
        river.add(line, x, SHORE - 3, 0.5, foamy=False, deep=7)

    stands = [air(clean(palm)) for palm in palms()]
    grove = blank(150, 80)
    for i, x, foot in ((0, 4, 66), (1, 17, 64), (2, 30, 66), (3, 49, 66), (4, 62, 62), (5, 82, 65)):
        laid_on(grove, stands[i], x, foot)

    ground = air(tapered(sandy(hedge()), 0, 26, 5))
    laid_on(grove, ground, 0, 80)
    river.add(grove.crop((0, 0, 150, 80)), 0, SHORE + 2, 0.5, deep=46)
    river.add(air(tapered(mirrored(sandy(hedge())), 30, 0, 9), 0.3), -72, SHORE + 1, 0.5)

    return river.painted(32)


def mid():
    river = Afloat(820, WATER, seed=12)
    air = lambda piece, share=0.14: aired(piece, AIR, share, 20)
    river.add(air(bar(96, 3)), 40, 146, 0.5)
    for kind, x, line in ((1, 132, 141), (0, 268, 150), (1, 470, 144), (0, 590, 152)):
        river.add(air(moored(kind), 0.1), x, line, 0.5)

    river.add(air(bar(110, 6)), 372, 143, 0.5)

    return river.painted(32)


def front():
    out = blank(2199)
    cattail, silver, lotus = fronts()
    for piece, x, sunk in [
        (silver, 40, 26), (cattail, 66, 22), (lotus, 700, 34), (silver, 1440, 28),
        (mirrored(cattail), 1960, 20), (silver, 1996, 22), (cattail, 2120, 18),
    ]:
        laid_on(out, dark(piece), x, 216 + sunk)

    return folded(out, 24)
