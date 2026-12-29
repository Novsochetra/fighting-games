"""What stands at a wall's foot where it goes into the water, and the ledges under the cliff path's posts, cut out of
one painting (chatgpt/wall-feet): each heap is high on its left and steps down to the right, and has its mirror
(`-r`) for a wall on the right. The user's Pixelize makes the pixels, one set of colours for each stone.

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python pb_wall_feet.py
"""
from PIL import Image, ImageOps

from pb_art import MISSION, cleared, save
from pb_one_sheet import pixelized
from pb_painted_parts import boxes, quieter

# as they lie in the painting, row by row: the name and how wide in the game
PIECES = [
    ('wf-laterite', 62), ('wf-laterite-fern', 56), ('wf-earth-roots', 58),
    ('wf-earth', 58), ('wf-lime', 62), ('wf-lime-low', 52),
    ('wf-ledge-fern', 54), ('wf-ledge', 44), ('wf-ledge-vine', 62),
]
# the set of colours, and how much less strong and how dark: it stands with the ground, behind the fighters
SHEETS = {'laterite': (16, (0.18, 0.84)), 'earth': (16, (0.1, 0.9)), 'lime': (14, (0, 1)), 'ledge': (16, (0.05, 0.97))}


def pieces():
    painted = cleared(Image.open(MISSION / 'chatgpt/wall-feet.png'))
    found = sorted(boxes(painted), key=lambda box: box[3])
    rows = [sorted(found[i:i + 3]) for i in range(0, 9, 3)]

    return [(name, wide, painted.crop(box)) for (name, wide), box in zip(PIECES, sum(rows, []))]


def build():
    named = pieces()
    for kind, (colours, quiet) in SHEETS.items():
        group = [one for one in named if one[0].startswith(f'wf-{kind}')]
        parts = [(quieter(piece, *quiet), (wide, round(wide * piece.height / piece.width))) for _, wide, piece in group]
        for (name, *_), picture in zip(group, pixelized(f'wall-feet-{kind}', parts, colours)):
            save(picture, f'dress/{name}.png')
            print(name, picture.size)
            if kind != 'ledge':
                save(ImageOps.mirror(picture), f'dress/{name}-r.png')


if __name__ == '__main__':
    build()
