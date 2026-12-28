"""One labelled picture of every piece at 3x, a man of 30 w beside each row for its size."""
from PIL import Image, ImageDraw

from bc_art import GAME

BACK = (104, 118, 124, 255)
WIDE = 2100


def hero():
    strip = Image.open(GAME / 'sprites/heroes/angkor/hero_idle.png').convert('RGBA')
    man = strip.crop((0, 0, 128, 112))
    man = man.crop(man.getbbox())

    return man.resize((man.width // 2, man.height // 2), Image.NEAREST)


def labelled(name, look):
    first = look['frames'][0]
    count = f' x{len(look["frames"])}' if len(look['frames']) > 1 else ''

    return f'{name} {first.width}x{first.height}{count}'


def rows_of(pieces, scale):
    rows, at = [[]], 0
    for name, look in pieces.items():
        picture = look['frames'][0]
        wide = max(picture.width * scale, len(labelled(name, look)) * 6) + 14
        if at + wide > WIDE - 110 and rows[-1]:
            rows.append([])
            at = 0

        rows[-1].append((name, look, at))
        at += wide

    return rows


def contact(pieces, out, scale=3):
    rows = rows_of(pieces, scale)
    tall = [max(look['frames'][0].height for _, look, _ in row) * scale + 30 for row in rows]
    tall = [max(height, 130) for height in tall]
    sheet = Image.new('RGBA', (WIDE, sum(tall) + 8), BACK)
    pen, top = ImageDraw.Draw(sheet), 0
    man = hero()
    man = man.resize((man.width * scale, man.height * scale), Image.NEAREST)
    for row, height in zip(rows, tall):
        floor = top + height - 18
        sheet.alpha_composite(man, (4, floor - man.height))
        for name, look, left in row:
            picture = look['frames'][0]
            big = picture.resize((picture.width * scale, picture.height * scale), Image.NEAREST)
            sheet.alpha_composite(big, (110 + left, floor - big.height))
            pen.line([(108 + left, floor), (112 + left + big.width, floor)], fill=(58, 70, 76))
            pen.text((110 + left, floor + 3), labelled(name, look), fill=(255, 250, 208))

        top += height

    sheet.convert('RGB').save(out)
