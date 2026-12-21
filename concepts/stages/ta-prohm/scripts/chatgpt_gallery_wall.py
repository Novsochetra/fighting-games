"""The back wall of the Gallery Roof's low gallery, cut from ../chatgpt/chatgpt-gallery-wall.png: its
own broken top of whole, rounded stones, its lotus band and three doorways (ChatGPT's, made to the
game's size by `pixelize --width 213`). Its roof is a deck the fighters run on, so its top is whole
and laid with the road's own slabs (`cap-tpRoof.png`). `python3 chatgpt_gallery_wall.py`.
"""
from PIL import Image

from chatgpt_tiles import CELL, OUT, open_picture

WIDTH = 208
# the gallery lies in the shade under the lit roofs: its stones sink toward the shade, deeper the
# further down, and only the slabs along its top keep the late sun
SHADE = (30, 42, 54)
SLABS, UNDER_SLABS = 7, 19
LIT, TOP_SHADE, FOOT_SHADE = 0.1, 0.34, 0.52
# the cap's two ends and its lone piece, after its middle (block-cap.js)
CAP_ENDS = CELL * 3 + 2
# how far along the cap the roof starts, so neither end is left with a sliver of a slab
CAP_FROM = 8
# where the picture's roof is broken, and the whole stones of the same row that fill it
BROKEN, WHOLE, ROOF_ROWS = (83, 125), (24, 66), (8, 20)


def tinted_magenta(red, green, blue):
    return red > green + 40 and blue > green + 40


def graded(red, green, blue):
    return (18, 20, 26) if tinted_magenta(red, green, blue) else (red, green, blue)


def shade_at(y, height):
    if y < SLABS:
        return LIT

    if y < UNDER_SLABS:
        return LIT + (TOP_SHADE - LIT) * (y - SLABS) / (UNDER_SLABS - SLABS)

    return TOP_SHADE + (FOOT_SHADE - TOP_SHADE) * (y - UNDER_SLABS) / (height - UNDER_SLABS)


def shaded(wall):
    out = wall.copy()
    for y in range(wall.height):
        share = shade_at(y, wall.height)
        for x in range(wall.width):
            *colour, alpha = wall.getpixel((x, y))
            if alpha:
                mixed = (round(channel + (shade - channel) * share) for channel, shade in zip(colour, SHADE))
                out.putpixel((x, y), (*mixed, 255))

    return out


def mended(wall):
    out = wall.copy()
    (left, right), (first, last) = WHOLE, ROOF_ROWS
    out.paste(wall.crop((left, first, right, last)), (BROKEN[0], first))

    return out


def capped(wall):
    cap = Image.open(OUT / 'cap-tpRoof.png').convert('RGBA')
    middle = cap.width - CAP_ENDS
    slabs = Image.new('RGBA', (wall.width, CELL))
    for left in range(-CAP_FROM, wall.width, middle):
        slabs.paste(cap.crop((0, 0, middle, CELL)), (left, 0))

    slabs.paste(cap.crop((middle, 0, middle + CELL, CELL)), (0, 0))
    # the right end is a column wider, for its outline
    slabs.paste(cap.crop((middle + CELL, 0, middle + CELL * 2 + 1, CELL)), (wall.width - CELL - 1, 0))

    out = wall.copy()
    out.paste(slabs, (0, 0))

    return out


def main():
    picture = open_picture('chatgpt-gallery-wall', graded, scale=1)
    wall = picture.crop(picture.getbbox())
    # its last column is only the outline's soft edge
    wall = capped(mended(shaded(wall.crop((0, 0, WIDTH, wall.height)))))
    wall.save(OUT / 'gallery-wall.png')
    print('gallery-wall', wall.size)


if __name__ == '__main__':
    main()
