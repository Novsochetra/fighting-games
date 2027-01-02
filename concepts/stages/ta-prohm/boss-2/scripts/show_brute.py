"""The Siege Brute's two sets of colours, close up and in the court, on one sheet."""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parents[1]
FONT = ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial Bold.ttf', 30)
NAMES = {'stone': 'A  TEMPLE STONE, green light', 'bark': 'B  TREE BARK, amber light'}

if __name__ == '__main__':
    sheet = Image.new('RGB', (1590, 1130), (24, 26, 32))
    for i, (name, label) in enumerate(NAMES.items()):
        left = 10 + i * 790
        sprite = Image.open(HERE / f'art/brute-{name}.png')
        big = sprite.resize((sprite.width * 5, sprite.height * 5), Image.NEAREST)
        back = Image.new('RGBA', (768, 600), (150, 158, 140, 255))
        back.alpha_composite(big.crop((11, 0, 779, big.height)) if big.width > 768 else big, (0, 15))
        ImageDraw.Draw(sheet).text((left, 8), label, font=FONT, fill=(255, 255, 255))
        sheet.paste(back.convert('RGB'), (left, 52))
        sheet.paste(Image.open(HERE / f'shown/brute-{name}.png').convert('RGB'), (left, 668))
    sheet.save(HERE / 'shown/brute-colours.png')
