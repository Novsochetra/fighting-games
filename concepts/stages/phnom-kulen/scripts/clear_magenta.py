"""Clears a ChatGPT picture's magenta before Pixelize cleans it, so none of its 32 colours goes to the
background and no pixel at an edge mixes with it: the blurred purple rim becomes the outline it blurs.
`python3 clear_magenta.py <picture> <out>`, then `pixelize <out> --colours 32 --width <width>`.
"""
import sys

from PIL import Image

CLEAR = (0, 0, 0, 0)
OUTLINE = (22, 44, 58, 255)


def cleared(pixel):
    red, green, blue = pixel
    if red > green + 60 and blue > green + 60:
        return CLEAR

    return OUTLINE if red > green + 10 and blue > green + 25 else (*pixel, 255)


def main(source, out):
    picture = Image.open(source).convert('RGB')
    result = Image.new('RGBA', picture.size)
    result.putdata([cleared(pixel) for pixel in picture.get_flattened_data()])
    result.save(out)


if __name__ == '__main__':
    main(*sys.argv[1:])
