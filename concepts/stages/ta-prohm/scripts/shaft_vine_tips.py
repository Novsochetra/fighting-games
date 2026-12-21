"""Where the vines in front of the root lift's shaft start and end (shaft-front-tips.png and
shaft-front-ends.png): a stretch of them drawn to points, downward and upward. The painting
(shaft-front.png) repeats up the shaft and ended in a straight cut at both. `python3 shaft_vine_tips.py`.
"""
from math import sqrt

from PIL import Image

from chatgpt_tiles import CLEAR, OUT

HEIGHT = 228
# each side's strands from the screen's edge in: the columns one covers and how far over the
# picture's bottom row its point ends
STRANDS = [((0, 11), 0), ((9, 19), 34), ((16, 27), 66)]
TAPER = 58


def reach(y, last, half):
    left = (last - y) / TAPER

    return half * sqrt(min(1, max(0, left)))


def kept(x, y):
    for (first, end), lift in STRANDS:
        middle, half = (first + end) / 2, (end - first) / 2
        last = HEIGHT - 1 - lift
        # the strand on the edge narrows toward the edge, off the screen
        centre = 0 if first == 0 else middle
        width = reach(y, last, end if first == 0 else half)
        if y <= last and abs(x + 0.5 - centre) <= width:
            return True

    return False


def tips(side):
    out = Image.new('RGBA', side.size, CLEAR)
    top = HEIGHT - TAPER - max(lift for _, lift in STRANDS)
    for y in range(side.height):
        for x in range(side.width):
            if y < top or kept(x, y):
                out.putpixel((x, y), side.getpixel((x, y)))

    return outlined_below(out, top)


def outlined_below(side, top):
    outline = min((colour for colour in side.get_flattened_data() if colour[3]), key=lambda colour: sum(colour[:3]))
    out = side.copy()
    clear = lambda x, y: 0 <= x < side.width and (y >= side.height or side.getpixel((x, y))[3] == 0)
    for y in range(top, side.height):
        for x in range(side.width):
            if side.getpixel((x, y))[3] and any(clear(x + i, y + j) for i, j in ((1, 0), (-1, 0), (0, 1))):
                out.putpixel((x, y), outline)

    return out


def pointed(stretch):
    half = stretch.width // 2
    left = tips(stretch.crop((0, 0, half, HEIGHT)))
    right = tips(stretch.crop((half, 0, stretch.width, HEIGHT)).transpose(Image.FLIP_LEFT_RIGHT))

    out = Image.new('RGBA', stretch.size, CLEAR)
    out.paste(left, (0, 0))
    out.paste(right.transpose(Image.FLIP_LEFT_RIGHT), (half, 0))

    return out


def main():
    vines = Image.open(OUT / 'shaft-front.png').convert('RGBA')
    # either end joins the painting's own top or bottom row, so both are cut from its last stretch
    stretch = vines.crop((0, vines.height - HEIGHT, vines.width, vines.height))
    ends = pointed(stretch.transpose(Image.FLIP_TOP_BOTTOM)).transpose(Image.FLIP_TOP_BOTTOM)

    for name, piece in [('shaft-front-tips', pointed(stretch)), ('shaft-front-ends', ends)]:
        piece.save(OUT / f'{name}.png')
        print(name, piece.size)


if __name__ == '__main__':
    main()
