"""The hoist's two thin waters out of the painted pieces, both in the shaft's dim: what the lake sends down
after the cradle over the lip of its broken floor (`ride/np-spill-0..3`), and what drips out of the buried
bell (`ride/np-drip-0..3`)."""
from PIL import Image

from np_art import save, trimmed
from np_rides_paint import REWORK
from np_spray import tinted, water
from np_water_bodies import paler
from np_water_join import endless, placed, run_down, turned
from np_water_pieces import crowns, drips

DIM, DARK = (0.7, 0.72, 0.68), (0.5, 0.64, 0.66)
# the spill's picture, the row of its lip, the row its column comes out of the bend on, and the one it strikes on
SPILL, LIP, FALLS_FROM, STRIKES = (30, 82), 4, 18, 78
# the column's first place, and how far it has come to the rock by its foot
FALLS_AT, LEANS = 2, 3
# both paintings on their own pixels, the boxes of the two bends in the one and of the two threads in the other
PAINTED, THREAD_ROWS = 256, 95
BENDS, THREADS = ((33, 137, 59, 155), (63, 137, 89, 158)), ((224, 38, 231, 133), (241, 38, 248, 133))
DRIP = (14, 30)


def threads():
    """The two thinnest falls of the painting, each running down for ever, leaning as they go."""
    whole = water(REWORK / 'w-falls-b.png', width=PAINTED)
    lengths = [placed(trimmed(whole.crop(box)), (7, THREAD_ROWS), (1, 0)) for box in THREADS]

    return endless(lengths, 6)


def bend(look):
    """The water over the lip as it bends down, turned to fall to the left."""
    whole = water(REWORK / 'w-spouts.png', width=PAINTED)

    return turned(trimmed(whole.crop(BENDS[look % 2])))


def spill(look):
    """Over the lip from the right, bending down, then a thin column that stands a little off the rock and
    leans to it, down to the step."""
    out = Image.new('RGBA', SPILL)
    column = run_down(threads(), (7, STRIKES - FALLS_FROM), look * 9)
    for row in range(column.height):
        lean = round(LEANS * (row / column.height) ** 2)
        line = column.crop((0, row, column.width, row + 1))
        out.alpha_composite(line, (FALLS_AT + lean, FALLS_FROM + row))

    over = bend(look)
    out.alpha_composite(over, (SPILL[0] - over.width, LIP))
    crown = crowns()[(0, 1, 2, 1)[look]]
    foot = FALLS_AT + LEANS + 4
    out.alpha_composite(placed(crown, SPILL, (foot - crown.width // 2, STRIKES + 1 - crown.height)))

    return tinted(paler(out), DIM, quiet=0.3)


def drip(look):
    """A few threads that let go of the bell's rim one after another."""
    piece = drips()[(1, 2, 1, 0)[look]]

    return tinted(placed(piece, DRIP, (7 - piece.width // 2, 0)), DARK, quiet=0.2)


def build():
    for look in range(4):
        save(spill(look), f'ride/np-spill-{look}.png')
        save(drip(look), f'ride/np-drip-{look}.png')
