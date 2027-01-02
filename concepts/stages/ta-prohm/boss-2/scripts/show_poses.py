"""All poses of the Siege Brute on one sheet, feet on one line, as large as `times`."""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

from brute_poses import NAMES

HERE = Path(__file__).resolve().parents[1]
FONT = ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial Bold.ttf', 20)


def sheet_of(names, file, across, times):
    sprites = [Image.open(HERE / f'art/brute/{name}.png') for name in names]
    wide, tall = (max(getattr(one, side) for one in sprites) * times + 16 for side in ('width', 'height'))
    down = -(-len(names) // across)
    sheet = Image.new('RGBA', (wide * across, (tall + 30) * down), (150, 158, 140, 255))
    for i, (name, sprite) in enumerate(zip(names, sprites)):
        left, top = i % across * wide, i // across * (tall + 30)
        big = sprite.resize((sprite.width * times, sprite.height * times), Image.NEAREST)
        sheet.alpha_composite(big, (left + (wide - big.width) // 2, top + 30 + tall - 8 - big.height))
        ImageDraw.Draw(sheet).text((left + 10, top + 4), name, font=FONT, fill=(20, 20, 24))
    sheet.convert('RGB').save(file)


if __name__ == '__main__':
    everyone = [name for pair in NAMES.values() for name in pair]
    sheet_of(everyone, HERE / 'shown/brute-poses.png', 4, 3)
    for part in range(4):
        sheet_of(everyone[part * 4:part * 4 + 4], HERE / f'shown/brute-poses-close-{part + 1}.png', 2, 5)
