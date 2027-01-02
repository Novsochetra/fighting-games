"""The sheets to choose from: each design in the court, and each close up, with its number."""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parents[1]
FONT = ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial Bold.ttf', 30)
NAMES = ['1  RIFT HUNTER', '2  OVERMIND', '3  SEED COLOSSUS', '4  SIEGE BRUTE']


def sheet_of(pictures, file):
    wide, tall = max(p.width for p in pictures), max(p.height for p in pictures)
    sheet = Image.new('RGB', (wide * 2 + 30, (tall + 50) * 2 + 10), (24, 26, 32))
    for i, (picture, name) in enumerate(zip(pictures, NAMES)):
        left, top = 10 + i % 2 * (wide + 10), 5 + i // 2 * (tall + 50)
        ImageDraw.Draw(sheet).text((left, top + 6), name, font=FONT, fill=(255, 255, 255))
        sheet.paste(picture.convert('RGB'), (left, top + 48 + tall - picture.height))
    sheet.save(HERE / 'shown' / file)


def close_up(letter):
    sprite = Image.open(HERE / f'art/design-{letter}.png')
    back = Image.new('RGBA', sprite.size, (116, 142, 136, 255))
    back.alpha_composite(sprite)

    return back.resize((back.width * 5, back.height * 5), Image.NEAREST)


if __name__ == '__main__':
    sheet_of([Image.open(HERE / f'shown/court-{letter}.png') for letter in 'abcd'], 'four-designs.png')
    sheet_of([close_up(letter) for letter in 'abcd'], 'four-designs-close.png')
