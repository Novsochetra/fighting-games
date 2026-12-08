"""The back walls Bokor's hollows show behind the fighters (`backTextures`, tiled sideways from
their left end): the culvert's dark cobble wall with its round arch once, the undercroft's arch of
the hotel's arcade, and the loggia's arcade band, its arch feet on the loggia's floor.
"""
from PIL import Image

from bk_cut import array, fold, keyed, picture, resized, sheet_pieces, trimmed


def darkened(image, factor):
    values = array(image)
    values[..., :3] *= factor

    return picture(values)


def tiled(piece, width, height):
    out = Image.new('RGBA', (width, height))
    for x in range(0, width, piece.width):
        for y in range(0, height, piece.height):
            out.alpha_composite(piece, (x, y))

    return out


def culvert():
    pieces = [piece for _, piece in sheet_pieces('bk-tile-road-arches', join=3)]
    wall = tiled(trimmed(resized(pieces[6], 64 / pieces[6].width)), 80, 48)
    arch = trimmed(resized(pieces[0], 44 / pieces[0].width))
    wall.alpha_composite(arch, (10, 48 - arch.height))

    return fold(darkened(wall, 0.6), 32)


def arcade_band(height):
    band = trimmed(keyed('bk-hotel-arcade'))

    return trimmed(resized(band, height / band.height))


def textures():
    band = arcade_band(104)

    return {
        'back-culvert': culvert(),
        'back-undercroft': fold(darkened(band.crop((0, 56, 112, 104)), 0.7), 32),
        'back-arcade': fold(darkened(band, 0.85), 48),
    }
