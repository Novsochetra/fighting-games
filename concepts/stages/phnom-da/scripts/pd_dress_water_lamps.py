"""Lamps and offerings: set in every zone, so graded to none. What burns has four frames, what smokes
six, what hangs swings."""
import numpy as np
from PIL import Image

from pd_dress_water_alight import LAMP_FLAMES, burning, smoking
from pd_dress_water_finish import despeckled, is_flame, no_pink, outlined
from pd_dress_water_motion import shadowed, swung
from pd_dress_water_paint import anywhere, is_red, ramped
from pd_dress_water_shrine import kept_plain
from pd_dress_water_tools import cut

SHADE = (24, 24, 28)
WIRE, WIRE_LIGHT, ROPE, ROPE_DARK = (18, 24, 32), (74, 88, 96), (150, 122, 80), (74, 56, 40)


def is_burning(pixels):
    return is_flame(pixels) & (pixels[..., 2] < 150) & (pixels[..., 0] > 228)


def doused(picture, top):
    pixels = np.asarray(picture).copy()
    flame = is_burning(pixels)
    flame[top:] = False
    pixels[flame] = 0

    return Image.fromarray(pixels)


def tips_of(picture, rows):
    """The top of every stick that reaches into the first `rows` rows."""
    solid = np.asarray(picture)[:rows, :, 3] > 0
    columns = np.nonzero(solid.any(0))[0]
    groups = np.split(columns, np.nonzero(np.diff(columns) > 1)[0] + 1)
    tips = []
    for group in groups:
        first = {int(column): int(np.nonzero(solid[:, column])[0][0]) for column in group}
        column = min(first, key=first.get)
        tips.append((column, first[column]))

    return tips


def lit(name, number, width, wicks, flames, room=4):
    piece = no_pink(cut(name, number, width))
    body = outlined(despeckled(anywhere(doused(piece, max(y for _, y in wicks)))))
    shift = piece.height - body.height

    return burning(body, [(x, y - shift) for x, y in wicks], flames, room)


def smoked(name, number, width, rows, room=10):
    piece = outlined(no_pink(cut(name, number, width)), but=lambda pixels: pixels[..., 3] > 0)
    tips = tips_of(piece, rows)
    body = anywhere(piece)

    return [shadowed(frame, SHADE) for frame in smoking(body, tips, room)]


def hung_lantern():
    """The lantern's wire is one pixel thick in the painting and breaks at this size: drawn again."""
    body = cut('lamps-r2b', 5, 13)
    body = body.crop((0, 8, body.width, body.height))
    out = Image.new('RGBA', (body.width, body.height + 12))
    iron = ramped(body, 'iron', only=lambda pixels: pixels[..., 2] >= pixels[..., 0])
    out.alpha_composite(anywhere(iron), (0, 12))
    middle = body.width // 2
    pixels = np.asarray(out).copy()
    for row in range(5):
        pixels[row, middle] = (*(ROPE if row % 2 else ROPE_DARK), 255)
    for step, (row, reach) in enumerate(((5, 1), (6, 2), (7, 3), (8, 4), (9, 4), (10, 5), (11, 5), (12, 5), (13, 5), (14, 5))):
        pixels[row, middle - reach] = (*(WIRE_LIGHT if step % 3 == 1 else WIRE), 255)
        pixels[row, middle + reach] = (*WIRE, 255)
    pixels[5, middle] = (*WIRE, 255)

    return Image.fromarray(pixels)


def lamp_pieces():
    gong = outlined(no_pink(anywhere(cut('lamps-r2b', 6, 56))))

    return {
        'lamp-wall-r-0': lit('lamps-r2b', 0, 18, [(16, 3)], LAMP_FLAMES)[0],
        'lantern': swung(hung_lantern(), 2),
        'gong-swing': [shadowed(frame, SHADE) for frame in swung(gong, 2, 4, box=(7, 5, gong.width - 7, gong.height - 5))],
    }


def offering_pieces():
    krama_stump = ramped(cut('dress-offerings-r2', 6, 36), 'krama', only=is_red)
    still = {'lotus-pot': cut('dress-offerings-r2', 5, 18), 'krama-stump': krama_stump}
    out = {name: shadowed(outlined(no_pink(anywhere(piece))), SHADE) for name, piece in still.items()}

    house = smoked('dress-offerings-r2', 0, 22, 4)

    return {**out, 'spirit-house': [kept_plain(frame, beat) for beat, frame in enumerate(house)]}
