"""The Stilt Village's things: whoever lived here left in time, and left these. The sheets paint every
one of them blue-green; each goes onto its own material's colours (timber, clay, iron, krama)."""
import numpy as np
from PIL import Image

from pd_dress_water_alight import stamped
from pd_dress_water_finish import despeckled, no_pink, outlined, split_toned
from pd_dress_water_motion import shadowed, swung
from pd_dress_water_paint import VILLAGE_AIR, fields, is_teal, ramped, village
from pd_dress_water_tools import cut

SHADE = (16, 22, 28)
LIFE, THINGS = 'tile-village-dress', 'dress-village-r2'


def standing(piece):
    return shadowed(outlined(no_pink(piece)), SHADE)


def aired(piece):
    return split_toned(piece, **VILLAGE_AIR)


def stove():
    """The hearth still burns: a smoked clay pot, light enough for a dark fighter to stand before it, a clay
    stove, four frames of fire in its mouth."""
    piece = cut(LIFE, 4, 22)
    split = 14
    piece = ramped(piece, 'dark-clay', box=(0, 0, piece.width, split), lift=40)
    piece = outlined(aired(ramped(piece, 'clay', box=(0, split, piece.width, piece.height))))
    middle, foot = piece.width // 2, piece.height - 3
    beds = [
        [' oyyoo ', 'oywwyyo', 'rowyyor'],
        [' ooyyo ', 'oyywwyo', 'royywor'],
        ['  oyoo ', 'ooywyyo', 'roywyor'],
        [' ooyo  ', 'oyywyoo', 'rowywor'],
    ]

    return [shadowed(stamped(piece, bed, middle, foot), SHADE) for bed in beds]


def hen_coop():
    """The doorway came as a flat black hole: straw on its floor, and a hen that looks out of it."""
    coop = outlined(no_pink(village(cut(THINGS, 5, 36))))
    hen = split_toned(cut('life-village', 3, 27, 12), (40, 44, 48), (220, 190, 150), 0.18, 0.86).crop((19, 0, 27, 11))
    frames = []
    for down in (0, 1):
        frame = coop.copy()
        inside = Image.new('RGBA', (7, 13), (40, 36, 34, 255))
        for x, y in ((0, 11), (2, 12), (3, 11), (5, 12), (6, 11), (1, 12), (4, 12)):
            inside.putpixel((x, y), (138, 112, 70, 255) if (x + y) % 2 else (96, 76, 50, 255))
        inside.alpha_composite(hen, (0, 2 + down))
        frame.alpha_composite(inside, (16, 14))
        frames.append(shadowed(frame, SHADE))

    return frames


def hanging(piece, rope):
    """Something hung by a rope of `rope` rows, swinging."""
    out = Image.new('RGBA', (piece.width, piece.height + rope))
    out.alpha_composite(piece, (0, rope))
    pixels = np.asarray(out).copy()
    solid = np.nonzero(pixels[rope, :, 3])[0]
    middle = int(round(solid.mean()))
    for row in range(rope):
        pixels[row, middle] = (150, 122, 80, 255) if row % 3 else (84, 64, 44, 255)

    return swung(Image.fromarray(pixels), 2)


def eave_piece(box, width):
    """One of the things on the village fringe's beam: gourd, dried fish, paddle, garland."""
    return outlined(despeckled(no_pink(village(cut('tile-village-fringe-b', None, width, box=box)))))


def village_pieces():
    jar = ramped(cut(LIFE, 0, 23), 'dark-clay', only=is_teal)
    still = {
        'water-jar': aired(jar),
        'mortar': village(cut(LIFE, 2, 16)),
    }

    return {
        **{name: standing(piece) for name, piece in still.items()},
        'hen-coop': hen_coop(),
        'stove': stove(),
        'bananas': hanging(outlined(no_pink(fields(cut(LIFE, 10, 14)))), 5),
        'gourd': hanging(eave_piece((9, 19, 22, 37), 11), 5),
        'hung-pot': hanging(eave_piece((64, 20, 79, 37), 13), 5),
        'garland': hanging(eave_piece((148, 19, 162, 49), 12), 3),
        'hung-paddle': hanging(eave_piece((80, 19, 91, 51), 9), 3),
    }
