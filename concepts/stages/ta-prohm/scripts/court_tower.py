"""The gate tower at the left end of the Great Tree's court (dress/court-tower.png), cut from
../chatgpt/chatgpt-court-tower.png. The court's painting (tree-court.png) ended there in a building seen
from its side and cut in half by the picture's edge; that building is cleared away, down to the stones
of the roof's end, and the tower stands whole before them. `python3 court_tower.py`.
"""
from PIL import Image

from chatgpt_props import lightness, outlined
from chatgpt_tiles import CLEAR, OUT, PICTURES, is_magenta
from court_face import nearest
from first_picture import first_picture

WIDTH = 108
OUTLINE = (24, 38, 46, 255)
# its orange stones calm toward the court's grey, and sit a little darker than the trees' light
GREY, SHADE = 0.22, 0.94
# the picture's outline is blurred into its background, which leaves a pink rim round the tower
MAGENTA_EXCESS = 60
# the court's painting starts at this column from each of these rows down: the dark crowns over the
# roof end in leaves, then the roof's end stones, then the wall, which the tower covers,
# and whole again under its foot
STARTS = [(0, 74), (2, 71), (4, 73), (6, 68), (8, 70), (10, 64), (12, 66), (14, 61), (16, 45), (28, 45), (38, 38), (60, 47), (168, 0)]


def is_background(colour):
    red, green, blue = colour

    return is_magenta(colour) or (red > green + MAGENTA_EXCESS and blue > green + MAGENTA_EXCESS)


def calmed(colour):
    grey = lightness(colour)

    return tuple(round((channel + (grey - channel) * GREY) * SHADE) for channel in colour)


def court_colours():
    court = first_picture('tree-court').convert('RGB').quantize(96, dither=Image.Dither.NONE).convert('RGB')

    return sorted(set(court.get_flattened_data()))


def tower():
    picture = Image.open(PICTURES / 'chatgpt-court-tower.png').convert('RGBA')
    picture.putdata([CLEAR if is_background(pixel[:3]) else pixel for pixel in picture.get_flattened_data()])
    whole = picture.crop(picture.getbbox())
    small = whole.resize((WIDTH, round(whole.height * WIDTH / whole.width)), Image.BOX)

    colours = court_colours()
    out = Image.new('RGBA', small.size, CLEAR)
    for y in range(small.height):
        for x in range(small.width):
            *colour, alpha = small.getpixel((x, y))
            if alpha > 127:
                out.putpixel((x, y), (*nearest(calmed(colour), colours), 255))

    return outlined(out, OUTLINE)


def cleared(court):
    out = court.copy()
    for y in range(court.height):
        start = [left for row, left in STARTS if row <= y][-1]
        out.paste(CLEAR, (0, y, start, y + 1))

    return out


def main():
    piece = tower()
    piece.save(OUT / 'dress/court-tower.png')
    cleared(first_picture('tree-court')).save(OUT / 'tree-court.png')
    print('court-tower', piece.size)


if __name__ == '__main__':
    main()
