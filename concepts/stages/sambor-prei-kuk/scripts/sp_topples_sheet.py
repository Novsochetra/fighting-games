"""Contact sheets of every fall, frame by frame on its two banks, from the game's own files:

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_topples_sheet.py <folder> [tree shell tower pier terrace-pier]
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw

from sp_topples_cut import OUT

# a frame's size, its foot, what it spans, and the walk row of the deck it becomes
LOOKS = {
    'tree': ((212, 190), (46, 154), 144, 16),
    'shell': ((214, 198), (54, 152), 144, 17),
    'tower': ((214, 198), (54, 152), 128, 17),
    'pier': ((238, 212), (56, 166), 128, 17),
    'terrace-pier': ((112, 96), (34, 84), 70, None),
}
SKY, EARTH, TURF = (150, 196, 214, 255), (150, 88, 58), (150, 140, 70)


def banks(size, foot, length, bridged):
    cell = Image.new('RGBA', (size[0] + 24, size[1] + 34), SKY)
    pen = ImageDraw.Draw(cell)
    x, y = foot
    spans = [(0, x - 1), (x + length, cell.width)] if bridged else [(0, cell.width)]
    for start, end in spans:
        pen.rectangle([start, y, end, cell.height], fill=EARTH)
        pen.rectangle([start, y, end, y + 2], fill=TURF)

    return cell


def laid(cell, picture, left, top):
    whole = Image.new('RGBA', cell.size)
    whole.paste(picture, (left, top))
    cell.alpha_composite(whole)

    return cell


def cells(look):
    (width, height), foot, length, walk = LOOKS[look]
    strip = Image.open(OUT / f'topples/sp-{look}.png').convert('RGBA')
    for at in range(0, strip.width, width):
        yield laid(banks((width, height), foot, length, walk), strip.crop((at, 0, at + width, height)), 0, 0)

    end = OUT / (f'decks/sp-{look}-bridge.png' if walk else 'topples/sp-terrace-rubble.png')
    picture = Image.open(end).convert('RGBA')
    left = foot[0] + (length - picture.width) // 2 if walk else foot[0] - 10
    yield laid(banks((width, height), foot, length, walk), picture, left, foot[1] - (walk or picture.height - 1))


def sheet(look, columns=5, scale=2):
    drawn = list(cells(look))
    width, height = (side * scale + 6 for side in drawn[0].size)
    out = Image.new('RGB', (columns * width, -(-len(drawn) // columns) * height))
    for i, cell in enumerate(drawn):
        big = cell.convert('RGB').resize((width - 6, height - 6), Image.Resampling.NEAREST)
        out.paste(big, (i % columns * width, i // columns * height))

    return out


if __name__ == '__main__':
    folder = Path(sys.argv[1])
    folder.mkdir(parents=True, exist_ok=True)
    for name in sys.argv[2:] or LOOKS:
        sheet(name).save(folder / f'topple-{name}.png')
