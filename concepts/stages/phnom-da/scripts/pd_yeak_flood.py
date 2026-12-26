"""The Yeak's spout and the boil that warns of it, cut out of three painted sheets at their own pixels and turned to the
flood's silt: Sambor Prei Kuk's burst of water in its states, Phnom Banan's column that thins and breaks into drops.
The column stands inside the burst, as tall as the water strikes; then the burst falls and leaves it to thin."""
import numpy as np
from PIL import Image, ImageOps

from pd_art import RAW, painting

BURSTS, COLUMNS = RAW / 'sambor-prei-kuk/sp-fx-water_00001_.png', RAW / 'phnom-banan/pb-fx-water_00001_.png'
# the mud splash's own colours (`siltSplash`), dark to light, and how light a painted pixel is where each begins
MUD = np.array([(86, 66, 42), (132, 110, 78), (162, 145, 114), (190, 177, 147), (215, 207, 182), (241, 237, 218)])
FLOOD, FROTH, WET = (120, 190, 218, 238, 253), (120, 168, 196, 214, 236), (165, 238)
# the paintings lie on black
GROUND = 60


def cut(sheet, box, steps=FLOOD):
    pixels = np.asarray(painting(str(sheet), None, 32, keyed=False).crop(box).convert('RGB')).astype(float)
    light = pixels @ (0.3, 0.59, 0.11)
    solid = light > GROUND

    return Image.fromarray(np.dstack([MUD[np.digitize(light, steps)] * solid[..., None], solid * 255]).astype(np.uint8))


def without(picture, *rows):
    """The picture lower by the rows taken out of it."""
    return Image.fromarray(np.delete(np.asarray(picture), np.r_[tuple(slice(*pair) for pair in rows)], axis=0))


def top(picture, tall):
    return picture.crop((0, 0, picture.width, tall))


def laid(cell, foot, parts):
    """Each part by its middle's column from the point and by how far over it it ends, the first the farthest."""
    canvas = Image.new('RGBA', cell)
    for picture, aside, up in parts:
        row = foot[1] - up - picture.height
        canvas.alpha_composite(picture, (foot[0] - picture.width // 2 + aside, max(0, row)), (0, max(0, -row)))

    return canvas


def spout(cell, foot):
    """Up out of the paving and down again, ten frames; it strikes in the second to the sixth."""
    low, half, burst = cut(BURSTS, (108, 112, 131, 131)), cut(BURSTS, (153, 84, 188, 132)), cut(BURSTS, (207, 52, 247, 133))
    spray, crown = cut(BURSTS, (207, 15, 247, 62)), cut(BURSTS, (90, 14, 130, 33))
    column, thin, drops = (cut(COLUMNS, box) for box in ((114, 35, 138, 97), (149, 35, 169, 97), (185, 35, 194, 110)))
    first, second, third = (drops.crop((0, *rows)) for rows in ((0, 9, 32), (28, 9, 56), (36, 9, 46)))
    frames = [
        [(low, 0, 0)],
        [(without(half, (0, 14), (32, 39)), 0, 0)],
        [(top(column, 40), 0, 1), (half, 0, 0)],
        [(top(column, 46), 0, 1), (without(burst, (44, 62)), 0, 0)],
        [(top(column, 56), 0, 1), (without(burst, (46, 56)), 0, 0)],
        [(column, 0, 0), (without(burst, (50, 54)), 0, 0)],
        [(spray, 0, 24), (column, 0, 0), (without(half, (0, 20)), 0, 0)],
        [(spray, 2, 18), (thin, 0, 0), (crown, 0, 0)],
        [(spray, -2, 14), (first, -3, 34), (second, 5, 20), (third, -9, 24), (crown, 0, 0)],
        [(spray, 1, 14), (third, 4, 30), (third, -5, 18), (low, 0, 0)],
    ]

    return [laid(cell, foot, parts) for parts in frames]


def boil(cell, foot):
    """The warning where a spout will burst: silt wells up in a ring, foam runs over it and the water spits."""
    spit, blob = (cut(BURSTS, box, FROTH) for box in ((108, 119, 131, 131), (22, 22, 36, 32)))
    # each frame: the foam's first column, width, place and height, then what spits, its place and height
    frames = [
        (2, 20, -5, 2, blob, 8, 3), (16, 18, 4, 1, blob, -6, 4), (34, 20, -6, 1, spit, 5, 3),
        (40, 22, 3, 2, blob, -9, 2), (10, 20, -4, 1, blob, 9, 3), (26, 20, 4, 1, spit, -7, 3),
    ]

    ring = cut(BURSTS, (58, 52, 96, 62), WET)
    foam = cut(BURSTS, (20, 121, 86, 132), FROTH)

    return [laid(cell, foot, [(ImageOps.mirror(ring) if i % 2 else ring, 0, 0),
                              (foam.crop((left, 0, left + wide, foam.height)), across, up), (drop, aside, high)])
            for i, (left, wide, across, up, drop, aside, high) in enumerate(frames)]
