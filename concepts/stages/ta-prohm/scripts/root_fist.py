"""The Tunnels' lesson: a root that holds the stone it will let go. The painting's root held a small
stone of its own, and another one fell; now the root's fingers hold the very stone that falls and
stays as the step. The stone's orange is calmed to the Tunnels' light. `python3 root_fist.py`.
"""
from PIL import Image

from chatgpt_props import lightness
from chatgpt_tiles import CLEAR, OUT
from first_picture import first_picture

# the held stone's top row, and the row the fingers end on
STONE_TOP, FINGERS_END = 26, 43
# above this row the picture is all root; the painted stone shows between the fingers under it
ALL_ROOT = 30
PALE = 105
ORANGE = 70
GREY = 0.35


def calmed(stone):
    out = stone.copy()
    for y in range(stone.height):
        for x in range(stone.width):
            red, green, blue, alpha = stone.getpixel((x, y))
            if alpha:
                grey = lightness((red, green, blue))
                mixed = [round(channel + (grey - channel) * GREY) for channel in (red, green, blue)]
                out.putpixel((x, y), (round(mixed[0] * 0.88), round(mixed[1] * 0.95), mixed[2], alpha))

    return out


def is_root(colour):
    red, _, blue, alpha = colour

    # the painted stone's lit edge is orange, which no root is
    return alpha and red - blue < ORANGE


def is_finger(colour):
    return is_root(colour) and lightness(colour) > PALE


def fingers(fist):
    out = Image.new('RGBA', fist.size, CLEAR)
    out.paste(fist.crop((0, 0, fist.width, ALL_ROOT)), (0, 0))
    for y in range(ALL_ROOT, FINGERS_END):
        pale = [x for x in range(fist.width) if is_finger(fist.getpixel((x, y)))]
        for x in {near for x in pale for near in (x - 1, x, x + 1) if 0 <= near < fist.width}:
            if is_root(fist.getpixel((x, y))):
                out.putpixel((x, y), fist.getpixel((x, y)))

    return out


def main():
    stone = calmed(first_picture('fx-block-level'))
    root = fingers(first_picture('fx-root-fist'))
    held = Image.new('RGBA', root.size, CLEAR)
    held.alpha_composite(stone, (0, STONE_TOP))
    held.alpha_composite(root)

    stone.save(OUT / 'fx-block-level.png')
    held.save(OUT / 'fx-root-fist.png')
    print('fx-root-fist', held.size)


if __name__ == '__main__':
    main()
