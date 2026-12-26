"""The guide ChatGPT paints the raiders' crane over: where its frame, its mast, its wheel and its rope must lie.
Flat shapes on the key, four picture pixels to one game pixel."""
from pathlib import Path

from PIL import Image, ImageDraw

from bm_new_sheet import SQUARE

OUT = Path.home() / 'Downloads/beng-mealea-art/layout-crane.png'
KEY, WOOD, WHEEL, ROPE = (255, 0, 255), (96, 72, 48), (140, 110, 70), (190, 160, 110)
FLOOR = 205


def main():
    guide = Image.new('RGB', (384, 216), KEY)
    pen = ImageDraw.Draw(guide)
    pen.line([(158, 66), (207, 166)], WOOD, 9)
    pen.line([(156, 62), (232, 170)], ROPE, 1)
    pen.rectangle([184, FLOOR - 42, 233, FLOOR - 1], WOOD)
    pen.ellipse([143, 60, 161, 78], WHEEL)
    guide.resize((384 * SQUARE, 216 * SQUARE), Image.NEAREST).save(OUT)


if __name__ == '__main__':
    main()
