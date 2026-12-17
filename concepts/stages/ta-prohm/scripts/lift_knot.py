"""Rounds the top of the root lift's knot (lift.png, lift-lit.png).

The painting ran the knot straight into its top edge, so it ended in a flat cut under the rope.
Its top rows now narrow round the rope, outlined dark as the rest of the knot is. It reads the
pictures as first committed, so it can run again: `python3 lift_knot.py`.
"""
import subprocess
from io import BytesIO
from pathlib import Path

from PIL import Image

HERE = Path(__file__).resolve().parent
FOLDER = 'apps/web/games/steel-and-dust/assets/backdrops/ta-prohm'
FIRST = '14d2c0e8'
CLEAR = (0, 0, 0, 0)
# the rope's column, and how far either side of it each top row of the knot reaches
ROPE = 59
HALF_WIDTHS = [9, 11, 12, 13]


def first_picture(name):
    path = f'{FOLDER}/{name}.png'
    blob = subprocess.run(['git', 'show', f'{FIRST}:{path}'], capture_output=True, check=True, cwd=HERE).stdout

    return Image.open(BytesIO(blob)).convert('RGBA')


def darkest(picture):
    return min((colour for colour in picture.get_flattened_data() if colour[3]), key=lambda colour: sum(colour[:3]))


def rounded(picture):
    outline = darkest(picture)
    for y, half in enumerate(HALF_WIDTHS):
        for x in range(picture.width):
            inside = abs(x - ROPE) <= half
            if picture.getpixel((x, y))[3] and not inside:
                picture.putpixel((x, y), CLEAR)

        for x in (ROPE - half, ROPE + half):
            if picture.getpixel((x, y))[3]:
                picture.putpixel((x, y), outline)

    for x in range(ROPE - HALF_WIDTHS[0], ROPE + HALF_WIDTHS[0] + 1):
        picture.putpixel((x, 0), outline)

    return picture


def main():
    out = HERE.parents[3] / FOLDER
    for name in ('lift', 'lift-lit'):
        rounded(first_picture(name)).save(out / f'{name}.png')
        print(name)


if __name__ == '__main__':
    main()
