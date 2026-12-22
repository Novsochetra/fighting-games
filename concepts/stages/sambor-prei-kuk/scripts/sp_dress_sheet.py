"""A contact sheet: every piece with its name and size on one ground, a 32 px man beside each row."""
from pathlib import Path

from PIL import Image, ImageDraw

SHEETS = Path(__file__).resolve().parents[1] / 'sheets'
# the rows a grounded piece reaches under the walk line, as sp_dress_kit.SINK
SUNK = 3


def contact(made, name, scale=3, width=1500, ground=(122, 116, 92), hero=True):
    # every piece with its name and size, a 32 px hero beside the first of each row
    cells = [(label, image.convert('RGBA')) for label, image in made]
    rows, row, x = [], [], 0
    for label, image in cells:
        wide = max(image.width * scale, len(label) * 6 + 30) + 14
        if x + wide > width and row:
            rows.append(row)
            row, x = [], 0

        row.append((x, label, image))
        x += wide

    rows.append(row)
    left = 26 * scale if hero else 6
    tall = [max(max(image.height for _, _, image in row), 34) * scale + 22 for row in rows]
    sheet = Image.new('RGB', (width + left, sum(tall) + 8), ground)
    draw = ImageDraw.Draw(sheet)
    y = 4
    man = hero_picture() if hero else None
    for row, high in zip(rows, tall):
        foot = y + high - 18
        draw.line((0, foot - SUNK * scale, sheet.width, foot - SUNK * scale), fill=(104, 98, 78))
        if man:
            big = man.resize((man.width * scale, man.height * scale), Image.Resampling.NEAREST)
            sheet.paste(big, (2, foot - SUNK * scale - big.height), big)

        for x, label, image in row:
            big = image.resize((image.width * scale, image.height * scale), Image.Resampling.NEAREST)
            sheet.paste(big, (left + x, foot - big.height), big)
            draw.text((left + x, foot + 3), f'{label} {image.width}x{image.height}', fill=(20, 24, 26))

        y += high

    SHEETS.mkdir(parents=True, exist_ok=True)
    sheet.save(SHEETS / f'{name}.png', optimize=True)

    return sheet


def hero_picture():
    # a plain 32 px man to measure by
    out = Image.new('RGBA', (18, 32))
    draw = ImageDraw.Draw(out)
    draw.rectangle((6, 0, 11, 6), fill=(40, 60, 44, 255))
    draw.rectangle((7, 3, 11, 6), fill=(206, 160, 116, 255))
    draw.rectangle((4, 7, 13, 19), fill=(34, 52, 40, 255))
    draw.rectangle((5, 20, 8, 31), fill=(28, 36, 38, 255))
    draw.rectangle((10, 20, 13, 31), fill=(28, 36, 38, 255))

    return out
