"""The small animals of the drowned hall, four poses each off one painting (`chatgpt/hall/animal-poses.png`), all on one sheet
so they share their colours. A pose keeps its place in its cell, so only what moves moves. The fish's poses are laid out
along its jump, its foot row the water it jumps from.

    fx/hall-bat-*.png, hall-toad-*, hall-crab-*, hall-fish-*, hall-blank.png

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python hall_animals.py [folder]
"""
import sys
from pathlib import Path

from PIL import Image

from sd_art import BACKDROPS, MISSION, cleared, graded, trimmed
from sd_one_sheet import pixelized
from way_pieces import no_plum

CELL = 384
COLOURS = 31
# painted with plum in their shade
TONE = {'multiply': (0.93, 1.0, 0.94), 'saturation': 0.74}
# painted row of the feet, how tall a cell is over it, size
ANIMALS = {
    'bat': (300, 270, 0.078),
    'toad': (492, 180, 0.085),
    'crab': (710, 150, 0.068),
    'fish': (1010, 230, 0.075),
}
# where the fish is in each picture of its jump: its pose, left edge and how far over the water its foot is
JUMP_SIZE = 46, 40
JUMP = [(0, 4, 0), (1, 10, 17), (2, 18, 10), (2, 22, 1), (3, 26, 0)]


def poses(picture, foot, tall, scale):
    size = round(CELL * scale), round(tall * scale)

    return [(picture.crop((CELL * i, foot - tall, CELL * (i + 1), foot)), size) for i in range(4)]


def jump(fish):
    for pose, left, over in JUMP:
        out = Image.new('RGBA', JUMP_SIZE)
        piece = trimmed(fish[pose])
        out.alpha_composite(piece, (left, max(0, JUMP_SIZE[1] - piece.height - over)))
        yield out


if __name__ == '__main__':
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else BACKDROPS / 'fx'
    painting = graded(no_plum(cleared(Image.open(MISSION / 'chatgpt/hall/animal-poses.png'))), **TONE)
    parts = [(name, part) for name, spot in ANIMALS.items() for part in poses(painting, *spot)]
    done = pixelized('hall-poses', [part for _, part in parts], COLOURS)
    shown = {name: done[4 * i:4 * i + 4] for i, name in enumerate(ANIMALS)}
    shown['fish'] = list(jump(shown['fish']))
    for name, pictures in shown.items():
        for i, picture in enumerate(pictures):
            picture.save(out / f'hall-{name}-{i}.png', optimize=True)
        print(name, pictures[0].size)
    Image.new('RGBA', JUMP_SIZE).save(out / 'hall-blank-0.png')
