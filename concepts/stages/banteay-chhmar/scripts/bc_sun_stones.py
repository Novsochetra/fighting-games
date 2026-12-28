"""What lies along the walk to the sanctuary, cut from ChatGPT's chatgpt/sun-stones.png: the fallen crown of a tower and
a stone fire bowl. The blocks one climbs are a deck
(bc_decks_painted.py)."""
import tempfile
from pathlib import Path

from PIL import Image, ImageFilter

from bc_art import MISSION, graded, painting, pieces, save, trimmed

COLOURS = 32
SHADE = {'multiply': (0.98, 1.08, 1.2), 'saturation': 0.72}
# rows of the bowl's picture that are only flame
FLAME = 13
# the box of each in the painting, and how many game pixels wide it is
STONES = {
    'sa-crown': ((10, 215, 552, 512), 76),
    'sa-fire-bowl': ((85, 525, 500, 948), 48),
}


def stone(name, box, wide):
    with tempfile.TemporaryDirectory() as folder:
        cut = Path(folder) / f'sun-{name}.png'
        whole = Image.open(MISSION / 'chatgpt/sun-stones.png').convert('RGB').crop(box)
        whole.filter(ImageFilter.MedianFilter(3)).save(cut)

        # a neighbour's grass reaches into the box
        largest = max(pieces(painting(cut, wide, COLOURS)), key=lambda part: part.width * part.height)

        return graded(trimmed(largest), **SHADE)


def burning(bowl):
    """the painted flame bends in the wind: its rows lean one way, stand, and lean the other, and every other time it is turned"""
    flame = bowl.crop((0, 0, bowl.width, FLAME))
    left, _, right, _ = flame.getchannel('A').getbbox()
    flame = flame.crop((left, 0, right, FLAME))
    frames = []
    for lean, turned in ((0, False), (1, False), (0, True), (-1, True)):
        frame = bowl.copy()
        frame.paste((0, 0, 0, 0), (0, 0, bowl.width, FLAME))
        burns = flame.transpose(Image.FLIP_LEFT_RIGHT) if turned else flame
        for row in range(FLAME):
            by = round(lean * (FLAME - row) / FLAME * 1.6)
            frame.paste(burns.crop((0, row, burns.width, row + 1)), (left + by, row))
        frames.append(frame)

    return frames


if __name__ == '__main__':
    for name, (box, wide) in STONES.items():
        picture = stone(name, box, wide)
        frames = burning(picture) if name == 'sa-fire-bowl' else [picture]
        for i, frame in enumerate(frames):
            save(frame, f'dress/{name}.png' if len(frames) == 1 else f'dress/{name}-{i}.png')
        print(name, picture.size)
