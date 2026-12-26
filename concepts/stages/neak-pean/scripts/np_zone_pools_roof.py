"""The dark roof of leaves over the Four Pools, nearer than the road: laid from the strips of `rework/o-canopy`.
It comes in over the open lake on bare twigs, is dense over the giant and the dry pool, opens round the
sanctuary and closes again over the camp. Between its tufts hang the painting's low bough and the creepers
of `rework/o-creepers-b`, no two of which end alike.
"""
from np_art import MISSION, painting, pieces, trimmed
from np_layers_temple_kit import canvas, image, light_of, pixels
from np_whole import whole

SHEET = (str(MISSION / 'chatgpt/rework/o-canopy.png'), 384, 28)
# the roof's first column stands so many before the zone's own column 0 on its layer, and so wide it is
AHEAD, WIDE = 516, 1876
CREEPERS_SHEET = (str(MISSION / 'chatgpt/rework/o-creepers-b.png'), 256, 24)
# the strips on the sheet
STRIPS = {'dense': (0, 0, 384, 56), 'ends': (0, 56, 236, 98), 'begins': (146, 98, 384, 142), 'low': (0, 146, 136, 206)}
LAID = [('begins', 0), ('dense', 238), ('dense', 622), ('ends', 1006), ('begins', 1480), ('dense', 1718)]
# bunches of leaves off the low bough, over the two joins the painter did not make for each other
BUNCHES = {'wide': (4, 179, 37, 202), 'round': (106, 180, 135, 204)}
OVER = [('round', 226, -7), ('wide', 221, 7), ('wide', 1704, -6), ('round', 1702, 8)]
# behind the strips, so that where they are cut off lies under leaves: (piece, first column, first row). None
# hangs before a fighter's head on the block of roots or the scaffold
UNDER = [('low', 330, 8), ('low', 708, 3)]
# the creeper's number, from the shortest, its first column and row: one or two on a screen, each once and
# none where the divers leap out of the full pool. The thickest reads as a sawn trunk and stays away
CREEPERS = [(3, 268, -8), (1, 566, 4), (4, 894, -26), (2, 1112, -6), (0, 1650, 21)]
# light in the painting to the garden's own shade: deep olive between the leaves, never black, as the pale
# wood stands behind it
LEAVES = [(0, (27, 37, 27)), (26, (32, 43, 30)), (44, (39, 50, 34)), (52, (46, 56, 39)), (62, (54, 63, 42)), (72, (62, 70, 44)),
          (84, (76, 84, 52)), (94, (90, 98, 60)), (120, (102, 109, 67)), (138, (112, 118, 74))]
BARK = [(0, (27, 37, 27)), (34, (44, 42, 30)), (54, (56, 50, 34)), (68, (66, 58, 38)), (88, (78, 69, 45)), (104, (90, 80, 53)), (118, (104, 92, 62))]
# what is bark is redder than any leaf, in each painting
RED, CREEPERS_RED = 1.12, 1.2


def shaded(picture, red=RED):
    values = pixels(picture)
    solid, light = values[..., 3] > 0, light_of(values.astype(float))
    bark = values[..., 0] > values[..., 1].astype(float) * red
    for kind, stops in ((~bark, LEAVES), (bark, BARK)):
        for level, colour in stops:
            values[solid & kind & (light >= level), :3] = colour

    return image(values)


def strips():
    sheet = shaded(painting(*SHEET))

    return {name: sheet.crop(box) for name, box in {**STRIPS, **BUNCHES}.items()}


def creepers():
    return [trimmed(piece) for piece in pieces(shaded(painting(*CREEPERS_SHEET), CREEPERS_RED), gap=1, smallest=30)]


def hang(out, piece, column, row):
    out.alpha_composite(piece, (column, max(row, 0)), (0, max(-row, 0), min(piece.width, out.width - column), piece.height))


def roof():
    out = canvas(WIDE)
    hanging = creepers()
    for number, column, row in CREEPERS:
        hang(out, hanging[number], column, row)

    laid = strips()
    for name, column, row in UNDER:
        hang(out, laid[name], column, row)

    for name, column in LAID:
        hang(out, laid[name], column, 0)

    for name, column, row in OVER:
        hang(out, laid[name], column, row)

    return whole(out)
