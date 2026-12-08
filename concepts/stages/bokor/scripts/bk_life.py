"""Bokor's moving pieces cut for the dress table: the thread waterfall in the Cliff Road's gully and
the outcrop it falls down (a frame of `bk-fx-waterfall` a quarter of its painting, light on black
turned to pale paint), and the camp fire's flame (`bk-fx-flame`'s oil-lamp flames, its second row).
"""
from PIL import Image

from bk_backdrops import column_cut, tall
from bk_cut import fold, glow, trimmed

FALL_HEIGHT = 96


def cells(name, columns, rows, scale, row=0, gain=1.0):
    image = glow(name, scale, gain=gain)
    width, height = image.width // columns, image.height // rows

    return [trimmed(image.crop((i * width, row * height, (i + 1) * width, (row + 1) * height))) for i in range(columns)]


def same_size(frames):
    width, height = max(frame.width for frame in frames), max(frame.height for frame in frames)
    out = []
    for frame in frames:
        canvas = Image.new('RGBA', (width, height))
        canvas.alpha_composite(frame, ((width - frame.width) // 2, height - frame.height))
        out.append(canvas)

    return out


def waterfall():
    frames = cells('bk-fx-waterfall', 4, 1, 1.0, gain=0.85)
    frames = [frame.resize((max(4, round(0.7 * frame.width * FALL_HEIGHT / frame.height)), FALL_HEIGHT)) for frame in frames]

    return {f'waterfall-{i}': frame for i, frame in enumerate(same_size(frames))}


def flames():
    frames = [tall(frame, 12) for frame in cells('bk-fx-flame', 4, 2, 0.5, row=1)]

    return {f'fire-{i}': frame for i, frame in enumerate(same_size(frames))}


def pieces():
    outcrop = column_cut('bk-road-mid', [(0, 270)], ground=30)[0]

    return {'cliff-fall': fold(tall(outcrop, 150), 48), **waterfall(), **flames()}
