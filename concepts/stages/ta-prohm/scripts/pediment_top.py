"""Gives the Tunnels' broken pediment (dress/rubble-pediment.png) the peak its painting was cut without:
its two slopes run on up until they meet, in its own colours. `python3 pediment_top.py`.
"""
from PIL import Image

from chatgpt_tiles import CLEAR, OUT
from first_picture import first_picture

# the rows of the peak from its tip down: where each starts, and its pixels. L is the lit slope, l its
# warm inner line, m the carved stone, d its dark lines, g the shaded slope and s the outline there
PEAK = [
    (31, 'Lgs'),
    (30, 'LLgs'),
    (29, 'LLlgs'),
    (28, 'LLldmgs'),
    (27, 'LLldmmgs'),
    (26, 'LLldmdmmgs'),
    (25, 'LLldmmdmmgs'),
]
# a pixel of the outline the magenta behind the painting tinted
TINTED = (38, 9)
COLOURS = {
    'L': (238, 208, 145),
    'l': (208, 150, 88),
    'm': (124, 101, 68),
    'd': (54, 72, 74),
    'g': (92, 95, 72),
    's': (35, 70, 78),
}


def main():
    rubble = first_picture('dress/rubble-pediment')
    out = Image.new('RGBA', (rubble.width, rubble.height + len(PEAK)), CLEAR)
    out.paste(rubble, (0, len(PEAK)))
    for y, (left, row) in enumerate(PEAK):
        for x, key in enumerate(row, left):
            out.putpixel((x, y), (*COLOURS[key], 255))

    out.putpixel(TINTED, (*COLOURS['s'], 255))
    out.save(OUT / 'dress/rubble-pediment.png')
    print('rubble-pediment', out.size)


if __name__ == '__main__':
    main()
