"""The contact sheet of the three raiders: beside old ones as the game draws them, then every strip twice as
big, on the grey of a wet stone.

    <python> bm_raider_look.py        # writes ../sheets/raiders.png from the sheets in the game
"""
from pathlib import Path

from PIL import Image, ImageDraw

from bm_raiders import ROWS, SHEETS

OUT = Path(__file__).resolve().parents[1] / 'sheets/raiders.png'
FRAMES = dict(vaulter=(216, 212, 116, 118), sawyer=(160, 104, 72, 100), thornman=(160, 104, 72, 100))
OLD = ('scavenger', 'cutter', 'bulwark', 'assassin', 'vineman')
GREY = (96, 120, 118, 255)
WIDE = 2200


def cells(name, row):
    """A strip's frames, cut to the one box that holds them all."""
    wide, high, *_ = FRAMES.get(name, (128, 80, 64, 76))
    sheet = Image.open(SHEETS / f'{name}.png').convert('RGBA').crop((0, row * high, 10**4, (row + 1) * high))
    frames = [sheet.crop((left, 0, left + wide, high)) for left in range(0, sheet.width, wide)]
    frames = [frame for frame in frames if frame.getbbox()]
    boxes = [frame.getbbox() for frame in frames]
    whole = (*(min(box[side] for box in boxes) for side in (0, 1)), *(max(box[side] for box in boxes) for side in (2, 3)))

    return [frame.crop(whole) for frame in frames]


def rows_of(pictures, scale, gap=6):
    """Pictures side by side, wrapped where the sheet ends, standing on one line."""
    lines, across = [[]], 0
    for picture in pictures:
        if across + picture.width * scale + gap > WIDE:
            lines.append([])
            across = 0

        lines[-1].append(picture)
        across += picture.width * scale + gap

    return lines


def lay(sheet, pictures, top, scale, gap=6):
    for line in rows_of(pictures, scale, gap):
        high, left = max(picture.height for picture in line) * scale, gap
        for picture in line:
            big = picture.resize((picture.width * scale, picture.height * scale), Image.NEAREST)
            sheet.alpha_composite(big, (left, top + high - big.height))
            left += big.width + gap

        top += high + gap

    return top


def main():
    sheet = Image.new('RGBA', (WIDE, 6000), GREY)
    pen = ImageDraw.Draw(sheet)
    family = [cells(name, 0)[0] for name in (*ROWS, *OLD)] + [cells(name, 1)[1] for name in (*ROWS, *OLD)]
    top = lay(sheet, family, 8, 1, 14) + 8
    for name, strips in ROWS.items():
        for row, strip in enumerate(strips):
            pen.text((6, top), f'{name}: {strip}', fill='white')
            top = lay(sheet, cells(name, row), top + 14, 2) + 6

    sheet.crop((0, 0, WIDE, top)).convert('RGB').save(OUT, optimize=True)
    print(OUT, top)


if __name__ == '__main__':
    main()
