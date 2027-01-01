"""The birds on the wing: a far egret's beat in eight pictures and a swallow's in four, each on its body's own level.

    fx/yard-flying-egret-*.png, fx/yard-swallow-*.png

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python road_birds.py
"""
from PIL import Image

from sd_art import CACHE, MISSION, cleared, graded, save, sheet
from sd_one_sheet import pixelized
from road_yard import sized

SOURCE = MISSION / 'chatgpt/road/birds.png'
STEP = 384
# [name, the rows its pictures lie in, scale, colours, tone]; its lilac shade is turned to slate first
SLATE = {'multiply': (0.95, 1.0, 0.98), 'saturation': 0.6}
DEEP = {'multiply': (0.72, 0.98, 0.9), 'saturation': 0.6}
BIRDS = [
    ('flying-egret', [(11, 351), (351, 691)], 0.066, 8, SLATE),
    ('swallow', [(735, 990)], 0.056, 7, DEEP),
]


def beats(picture, rows, scale, tone):
    cells = [(STEP * i, top, STEP * (i + 1), bottom) for top, bottom in rows for i in range(4)]

    return [sized(graded(picture.crop(cell), **tone), scale) for cell in cells]


if __name__ == '__main__':
    painting = cleared(Image.open(SOURCE))
    look = []
    for name, rows, scale, colours, tone in BIRDS:
        frames = pixelized(f'road-{name}', beats(painting, rows, scale, tone), colours)
        look += frames
        for i, frame in enumerate(frames):
            save(frame, f'fx/yard-{name}-{i}.png')

    print(sheet(look, CACHE / 'look-birds.png', scale=10, across=4), [frame.size for frame in look[::8]])
