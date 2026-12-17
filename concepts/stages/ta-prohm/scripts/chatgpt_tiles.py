"""What every zone of Ta Prohm cuts from its ChatGPT picture (../chatgpt/, cleaned with Pixelize).

A `Sheet` says where a picture's stones and slabs lie; `block`, `cap` and `old_kit` lay them as the
game's block tile, its cap and the old-layout kit the rides still read. Needs only Pillow.
"""
from dataclasses import dataclass
from pathlib import Path
from typing import Callable

from PIL import Image

HERE = Path(__file__).resolve().parent
PICTURES = HERE.parent / 'chatgpt'
OUT = HERE.parents[3] / 'apps/web/games/steel-and-dust/assets/backdrops/ta-prohm'
SCALE = 4
CELL, TILE = 8, 16
COURSE = 16
CAP_H = 8
CLEAR = (0, 0, 0, 0)

Colour = tuple[int, int, int]


@dataclass(frozen=True)
class Sheet:
    picture: Image.Image
    outline: Colour
    mortar: Colour
    # the colour a back wall fades toward
    shade: Colour
    # a stone and its joint across, in whole cells
    stone_width: int
    # the stones' faces: left, top, right and bottom, the last two past the face
    stones: dict[str, tuple[int, int, int, int]]
    # each course's shift and its stones from there
    courses: list[tuple[int, list[str]]]
    slab_width: int
    slabs: list[tuple[int, int]]
    slab_rows: tuple[int, ...]
    ends_from: tuple[int, int]
    # the slabs' own picture, or the same one in colours of their own
    slab_picture: Image.Image | None = None
    finish: Callable[[Image.Image], Image.Image] = lambda face: face


def is_magenta(colour):
    red, green, blue = colour

    return red > 170 and blue > 170 and green < 40


def without_magenta(red, green, blue):
    # the painter's deepest shade is a purple mixed from the magenta behind it
    return (min(red, green + 30), green, green) if blue > green else (red, green, blue)


def open_picture(name, grade, scale=SCALE):
    picture = Image.open(PICTURES / f'{name}.png').convert('RGB')
    size = (picture.width // scale, picture.height // scale)
    small = picture.resize(size, Image.NEAREST).convert('RGBA')

    small.putdata([
        CLEAR if is_magenta(pixel[:3]) else (*grade(*pixel[:3]), 255)
        for pixel in small.get_flattened_data()
    ])

    return small


def kept_lines(size, wanted):
    # scaling would blur the pixels, so a face gives up or repeats lines of its middle instead
    head, tail = (wanted + 1) // 2, wanted // 2

    return [*range(head), *range(size - tail, size)]


def fitted(piece, width, height):
    columns, rows = kept_lines(piece.width, width), kept_lines(piece.height, height)
    out = Image.new('RGBA', (width, height))
    out.putdata([piece.getpixel((x, y)) for y in rows for x in columns])

    return out


def stone(sheet, name):
    face = sheet.finish(fitted(sheet.picture.crop(sheet.stones[name]), sheet.stone_width - 1, COURSE - 1))

    right, foot = face.width - 1, face.height - 1
    for corner in [(0, 0), (right, 0), (0, foot), (right, foot)]:
        face.putpixel(corner, (*sheet.mortar, 255))

    return face


def block(sheet):
    width = sheet.stone_width * len(sheet.courses[0][1])
    tile = Image.new('RGBA', (width, COURSE * len(sheet.courses)), (*sheet.mortar, 255))
    for course, (shift, names) in enumerate(sheet.courses):
        for index, name in enumerate(names):
            left = shift + index * sheet.stone_width + 1
            for x in (left, left - width):
                tile.paste(stone(sheet, name), (x, course * COURSE + 1))

    return tile


def slab(sheet, span, width):
    left, right = span
    picture = sheet.slab_picture or sheet.picture
    # a slab's rounded corners are holes in the picture, and the joint's own dark in the cap
    strip = Image.new('RGBA', (right - left, CAP_H), (*sheet.outline, 255))
    for y, row in enumerate(sheet.slab_rows):
        strip.alpha_composite(picture.crop((left, row, right, row + 1)), (0, y))

    return fitted(strip, width, CAP_H)


def line(sheet, piece, box):
    piece.paste((*sheet.outline, 255), box)


def cap_middle(sheet):
    width = sheet.slab_width * len(sheet.slabs)
    middle = Image.new('RGBA', (width, CAP_H))
    for index, span in enumerate(sheet.slabs):
        x = index * sheet.slab_width
        line(sheet, middle, (x, 0, x + 1, CAP_H))
        middle.paste(slab(sheet, span, sheet.slab_width - 1), (x + 1, 0))

    line(sheet, middle, (0, 0, width, 1))
    line(sheet, middle, (0, CAP_H - 1, width, CAP_H))

    return middle


def cap_end(sheet, width, *, left=False, right=False):
    end = slab(sheet, sheet.ends_from, width)
    line(sheet, end, (0, 0, width, 1))
    line(sheet, end, (0, CAP_H - 1, width, CAP_H))

    for is_open, x in [(left, 0), (right, width - 1)]:
        if is_open:
            line(sheet, end, (x, 1, x + 1, CAP_H))
            end.putpixel((x, 0), CLEAR)

    return end


def cap(sheet):
    # block-cap.js reads the ends in this order, the last two a column wider
    pieces = [
        cap_middle(sheet),
        cap_end(sheet, CELL, left=True),
        cap_end(sheet, CELL + 1, right=True),
        cap_end(sheet, CELL + 1, left=True, right=True),
    ]
    out = Image.new('RGBA', (sum(piece.width for piece in pieces), CAP_H))

    x = 0
    for piece in pieces:
        out.paste(piece, (x, 0))
        x += piece.width

    return out


def wrapped(tile, x, y, width=TILE, height=TILE):
    out = Image.new('RGBA', (width, height))
    out.putdata([
        tile.getpixel(((x + i) % tile.width, (y + j) % tile.height))
        for j in range(height)
        for i in range(width)
    ])

    return out


class OldKit:
    """The cells of tile-cells.js, for the rides and walls that still read them."""

    def __init__(self, sheet, roots):
        self.sheet, self.roots = sheet, roots
        self.block, self.middle = block(sheet), cap_middle(sheet)
        self.ends = {
            'left': cap_end(sheet, CELL, left=True),
            'right': cap_end(sheet, CELL + 1, right=True).crop((1, 0, CELL + 1, CAP_H)),
        }

    def cell(self, column, *, y=0, capped=False, left=False, right=False, under=False):
        cell = wrapped(self.block, column * TILE, y)
        if capped:
            self.lay_cap(cell, column, left=left, right=right)

        first = CAP_H if capped else 0
        sides = [
            (left, (0, first, 1, TILE)),
            (right, (TILE - 1, first, TILE, TILE)),
            (under, (0, TILE - 1, TILE, TILE)),
        ]
        for is_open, box in sides:
            if is_open:
                line(self.sheet, cell, box)

        return cell

    def lay_cap(self, cell, column, *, left, right):
        cell.paste(wrapped(self.middle, column * TILE, 0, TILE, CAP_H), (0, 0))

        if left:
            cell.paste(self.ends['left'], (0, 0))

        if right:
            cell.paste(self.ends['right'], (CELL, 0))

    def half(self, column):
        cell = self.cell(column, capped=True)
        cell.paste(CLEAR, (0, CAP_H, TILE, TILE))

        return cell

    def back(self, column):
        cell = self.cell(column, y=COURSE)

        return Image.blend(cell, Image.new('RGBA', cell.size, (*self.sheet.shade, 255)), 0.55)

    def edges(self):
        return [
            self.cell(0, capped=True, left=True),
            self.cell(1, capped=True, right=True),
            *[self.cell(column, left=True) for column in (2, 3)],
            *[self.cell(column, right=True) for column in (4, 5)],
            *[self.cell(column, capped=True) for column in (6, 7)],
        ]

    def ledges(self):
        halves = [self.half(column) for column in range(4)]
        ledges = [
            self.cell(column, capped=True, under=True, left=column == 4, right=column == 7)
            for column in range(4, 8)
        ]

        return halves + ledges

    def rows(self):
        columns = range(8)

        return [
            [self.cell(column, capped=True) for column in columns],
            [self.cell(column) for column in columns],
            [self.cell(column, y=COURSE * 2) for column in columns],
            self.edges(),
            [self.cell(column, under=True, left=column == 6, right=column == 7) for column in columns],
            [self.roots.crop((column * 14, 1, column * 14 + TILE, TILE + 1)) for column in columns],
            self.ledges(),
            [self.back(column) for column in columns],
        ]


def old_kit(sheet, roots):
    kit = Image.new('RGBA', (TILE * 8, TILE * 8))
    for row, cells in enumerate(OldKit(sheet, roots).rows()):
        for column, cell in enumerate(cells):
            kit.paste(cell, (column * TILE, row * TILE))

    return kit


def ground(name, sheet, roots):
    return {
        f'block-{name}': block(sheet),
        f'cap-{name}': cap(sheet),
        f'kit-{name}': old_kit(sheet, roots),
    }


def save(pieces):
    for name, piece in pieces.items():
        piece.save(OUT / f'{name}.png')
        print(name, piece.size)
