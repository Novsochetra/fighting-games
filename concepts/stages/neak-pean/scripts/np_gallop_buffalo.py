"""The raiders' buffalo, two sheet px to a world px: drawing their raft (four strokes), and let go,
turning about by the front (his head round to us, his chest, and the same two seen from the other
side). Every cell is held at the row the lake stands at; what is under it is seen through the water."""
import numpy as np
from PIL import Image

from np_art import graded, pieces
from np_gallop_horse import LAKE, row
from np_gallop_own import REWORK, own_pixels
from np_gallop_vote import tones_of, voted
from np_gallop_wet import lapped, steps
from np_settle_together import settled_together
from np_whole import whole

CELL = (138, 90)
# the row of a cell the lake's line is on: it lies along his flank, under his jaw; and the row his horns begin
SWIMS, HORNS = 47, 8
SWUM, TURNED = 'rework/g-buffalo-swim', REWORK / 'g-buffalo.png'
# his strokes' own pixels, and where each of the four begins on them: his head and back are the same in all
STROKE_PIXEL, CORNERS = 3.96, [(1, 2), (3, 2), (3, 2), (1, 2)]
# the column his nose ends at in every stroke, so that only his legs move
NOSE = 134
# how much of the line has foam on it, and how solid it is
FOAM = (0.55, 120)
# his outline is the horse's soft black
BLACK, RIM = 30, (22, 24, 32)
NEAR = 0.032
LIGHT = {'multiply': (0.94, 1.0, 0.97), 'saturation': 0.92}


def in_cell(animal, flipped=False, left=None):
    out = Image.new('RGBA', CELL)
    turned = animal.transpose(Image.FLIP_LEFT_RIGHT) if flipped else animal
    out.alpha_composite(turned, ((CELL[0] - animal.width) // 2 if left is None else left, HORNS))

    return out


def firm(cells):
    """One small set of colours for all the cells, so that no tone of his flickers."""
    out = []
    for cell in settled_together(dict(enumerate(cells)), NEAR).values():
        pixels = np.asarray(cell).copy()
        pixels[(pixels[..., 3] > 0) & (pixels[..., :3].max(-1) < BLACK), :3] = RIM
        out.append(Image.fromarray(pixels))

    return out


def afloat(cell, seed):
    """The lake heaps up before his chest and behind him, and sinks along his flank; its foam is broken,
    as an unbroken line along him reads as a ruler's."""
    pixels = np.asarray(cell)
    columns = np.nonzero(pixels[SWIMS, :, 3])[0]
    middle, half = columns.mean(), max(1, np.ptp(columns) / 2)
    out = np.minimum(1, np.abs(np.arange(CELL[0]) - middle) / half)
    water = SWIMS + 1 - 3 * out**3 + 2 * steps(CELL[0], seed, (4, 11))

    return lapped(cell, water.round(), seed, foam=FOAM)


def turning():
    _, looking, fronting, _, _ = pieces(graded(own_pixels(TURNED, 4), **LIGHT), smallest=200)

    return firm([in_cell(looking), in_cell(fronting), in_cell(fronting, True), in_cell(looking, True)])


def swimming(tones):
    strokes = voted(SWUM, tones, LIGHT, STROKE_PIXEL, CORNERS)

    return [whole(in_cell(stroke, left=NOSE - stroke.width)) for stroke in strokes]


def main():
    turn = turning()
    for name, cells, seed in (('', swimming(tones_of(turn)), 11), ('-turn', turn, 23)):
        sheet = row([afloat(cell, seed + i) for i, cell in enumerate(cells)])
        sheet.save(LAKE / f'np-buffalo{name}.png', optimize=True)


if __name__ == '__main__':
    main()
