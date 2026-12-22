"""Shows the lions' strips large, to look for tears and jags: for each strip a contact sheet, every
frame at three times its size over the feet line, and the same frames playing (a GIF).

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_lions_view.py <folder>
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw

from sp_lions import IDS, SHEETS
from sp_lions_warp import CELL

STRIPS = {'idle': 4, 'walk': 8, 'attack': 8, 'hurt': 4, 'ko': 9, 'slam': 8, 'pounce': 12, 'roar': 9, 'stone': 7, 'dazed': 4,
          'dive': 6}
# how long the game holds a frame, in sixtieths of a second; a move's own frames take about 8
TICKS = {'idle': 9, 'walk': 6, 'hurt': 4, 'ko': 4, 'dazed': 10}
ZOOM, COLUMNS = 3, 4
GROUND, LINE = (120, 134, 146, 255), (80, 90, 100, 255)
FEET_ROW = 157


def frames_of(sheet, row, count):
    width, height = CELL
    for i in range(count):
        frame = Image.new('RGBA', CELL, GROUND)
        ImageDraw.Draw(frame).line([(0, FEET_ROW), (width, FEET_ROW)], fill=LINE)
        frame.alpha_composite(sheet.crop((i * width, row * height, (i + 1) * width, (row + 1) * height)))
        yield frame.resize((width * ZOOM, height * ZOOM), Image.NEAREST)


def contact(frames):
    width, height = frames[0].size
    page = Image.new('RGB', (width * COLUMNS, height * -(-len(frames) // COLUMNS)))
    for i, frame in enumerate(frames):
        page.paste(frame, (i % COLUMNS * width, i // COLUMNS * height))

    return page


def main(folder):
    folder.mkdir(parents=True, exist_ok=True)
    for name in IDS:
        sheet = Image.open(Path(SHEETS) / f'{name}.png').convert('RGBA')
        for row, (strip, count) in enumerate(STRIPS.items()):
            frames = list(frames_of(sheet, row, count))
            contact(frames).save(folder / f'{name}-{strip}.png')
            hold = TICKS.get(strip, 8) * 1000 // 60
            frames[0].save(folder / f'{name}-{strip}.gif', save_all=True, append_images=frames[1:], duration=hold, loop=0)


if __name__ == '__main__':
    main(Path(sys.argv[1]))
