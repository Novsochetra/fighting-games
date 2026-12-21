"""The looters' crate the Great Tree has taken (dress/taken-crate.png), cut from
../krea/krea-court-crate.png. The one before it was seen from a corner, its roots in the air; this one is
seen from the side, flat on the road, and so are the roots over it. `python3 court_crate.py`.
"""
from PIL import Image

from chatgpt_props import lightness, outlined
from chatgpt_tiles import CLEAR, HERE, OUT, without_magenta

PICTURE = HERE.parent / 'krea' / 'krea-court-crate.png'
WIDTH = 60
COLOURS = 24
# old wood in the tree's shade: its orange sinks toward the court's grey-brown
GREY, SHADE = 0.2, (0.86, 0.88, 0.86)
OUTLINE = (30, 28, 32, 255)


def is_background(colour):
    red, green, blue = colour

    return red > green + 60 and blue > green + 60


def cut(picture):
    out = picture.convert('RGBA')
    out.putdata([CLEAR if is_background(pixel[:3]) else pixel for pixel in out.get_flattened_data()])

    return out.crop(out.getbbox())


def calmed(tinted):
    colour = without_magenta(*tinted)
    grey = lightness(colour)

    return tuple(round((channel + (grey - channel) * GREY) * share) for channel, share in zip(colour, SHADE))


def main():
    crate = cut(Image.open(PICTURE).convert('RGB'))
    height = round(crate.height * WIDTH / crate.width)
    small = crate.resize((WIDTH, height), Image.BOX)
    flat = small.convert('RGB').quantize(COLOURS, dither=Image.Dither.NONE).convert('RGB')

    out = Image.new('RGBA', small.size, CLEAR)
    for y in range(height):
        for x in range(WIDTH):
            if small.getpixel((x, y))[3] > 127:
                out.putpixel((x, y), (*calmed(flat.getpixel((x, y))), 255))

    out = outlined(out, OUTLINE)
    out = out.crop(out.getbbox())
    out.save(OUT / 'dress/taken-crate.png')
    print('taken-crate', out.size)


if __name__ == '__main__':
    main()
