"""Cutting tools for Preah Khan's small props: a picture on its own pixels in, pieces out. A picture
finer than the game is halved keeping its dark lines, never averaged.
"""
from collections import Counter
from colorsys import rgb_to_hsv
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[4]
GAME = ROOT / 'apps/web/games/steel-and-dust-2'
CLEAN = Path.home() / 'ComfyUI-Shared/output/preah-khan-pixel/clean'
SHEETS = Path(__file__).resolve().parent.parent / 'sheets'
CLEAR = (0, 0, 0, 0)
OUTLINE = (14, 10, 14, 255)
# a pixel this dark is a line of the drawing, which a halving must not lose
LINE = 60
SIDES = ((1, 0), (-1, 0), (0, 1), (0, -1))


def ink(code):
    return (*bytes.fromhex(code.lstrip('#')), 255)


def lightness(colour):
    return (colour[0] * 299 + colour[1] * 587 + colour[2] * 114) // 1000


def painting(name):
    return Image.open(CLEAN / f'{name}.png').convert('RGBA')


def trimmed(image):
    return image.crop(image.getchannel('A').getbbox())


def cut(name, box):
    return trimmed(painting(name).crop(box))


def block_colour(block):
    solid = [colour for colour in block if colour[3]]
    if len(solid) < 2:
        return CLEAR

    lines = [colour for colour in solid if lightness(colour) < LINE]
    if len(lines) >= 2:
        return min(lines, key=lightness)

    return Counter(solid).most_common(1)[0][0]


def halved(piece):
    even = Image.new('RGBA', (piece.width + piece.width % 2, piece.height + piece.height % 2), CLEAR)
    even.paste(piece, (0, even.height - piece.height))
    out = Image.new('RGBA', (even.width // 2, even.height // 2), CLEAR)
    for y in range(out.height):
        for x in range(out.width):
            out.putpixel((x, y), block_colour([even.getpixel((2 * x + i, 2 * y + j)) for j in (0, 1) for i in (0, 1)]))

    return trimmed(out)


def is_edge(piece, x, y):
    inside = lambda i, j: 0 <= i < piece.width and 0 <= j < piece.height and piece.getpixel((i, j))[3]

    return not all(inside(x + i, y + j) for i, j in SIDES)


def outlined(piece, line=OUTLINE):
    out = piece.copy()
    for y in range(piece.height):
        for x in range(piece.width):
            if piece.getpixel((x, y))[3] and is_edge(piece, x, y):
                out.putpixel((x, y), line)

    return out


def ringed(piece, line, spared=lambda x, y: False):
    """One pixel wider at the left, right and top: the outer line laid in the air beside every light
    pixel that has none, and in every slit a pixel wide. The feet stay on the last row."""
    wide = Image.new('RGBA', (piece.width + 2, piece.height + 1), CLEAR)
    wide.paste(piece, (1, 1))
    solid = lambda x, y: 0 <= x < wide.width and 0 <= y < wide.height and wide.getpixel((x, y))[3] > 0
    light = lambda x, y: solid(x, y) and lightness(wide.getpixel((x, y))) >= LINE and not spared(x - 1, y - 1)
    out = wide.copy()
    for y in range(wide.height):
        for x in range(wide.width):
            slit = solid(x - 1, y) and solid(x + 1, y)
            if not solid(x, y) and (slit or any(light(x + i, y + j) for i, j in SIDES)):
                out.putpixel((x, y), line)

    return out


def recoloured(piece, change):
    out = piece.copy()
    out.putdata([change(pixel) if pixel[3] else CLEAR for pixel in piece.get_flattened_data()])

    return out


def ramped(piece, ramp, takes=lambda hue, saturation: True):
    """The pixels whose hue `takes` go onto a ramp of inks, each to the ink of its own lightness."""
    inks = [ink(code) for code in ramp]

    def change(pixel):
        hue, saturation, _ = rgb_to_hsv(*(channel / 255 for channel in pixel[:3]))
        if not takes(hue, saturation):
            return pixel

        return min(inks, key=lambda one: abs(lightness(one) - lightness(pixel)))

    return recoloured(piece, change)


def folded(sheet, colours):
    """At most so many colours in all; what is clear stays clear."""
    flat = sheet.convert('RGB').quantize(colors=colours, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)
    out = flat.convert('RGBA')
    out.putalpha(sheet.getchannel('A').point(lambda alpha: 255 if alpha else 0))
    out.putdata([pixel if pixel[3] else CLEAR for pixel in out.get_flattened_data()])

    return out


def beside_hero(pictures, file, zoom=5, ground=None):
    """A contact sheet: the pieces on one line of ground, a hero's height marked at the left."""
    height = max(picture.height for picture in pictures) + 10
    board = Image.new('RGBA', (30 + sum(picture.width + 8 for picture in pictures), height + 6), ground or (150, 142, 122, 255))
    board.paste((226, 180, 120, 255), (0, height, board.width, height + 6))
    board.paste((60, 160, 120, 255), (8, height - 30, 18, height))
    x = 28
    for picture in pictures:
        board.alpha_composite(picture, (x, height - picture.height))
        x += picture.width + 8
    board.resize((board.width * zoom, board.height * zoom), Image.NEAREST).convert('RGB').save(SHEETS / file)
