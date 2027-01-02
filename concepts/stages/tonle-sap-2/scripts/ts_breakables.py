"""What the hero breaks open in the drowned forest and round the ship: plain cuts of ChatGPT's paintings, through Pixelize,
each whole and as the heap it leaves, and all of them as one sheet for the game.

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python ts_breakables.py
"""
from PIL import Image

from ts_art import MISSION
from ts_calm import calm
from ts_crumbs import without_crumbs
from ts_cut import cut
from ts_one_sheet import pixelized

OUT = MISSION / 'art/breakables'
COLOURS = 28
FOREST = {'multiply': (0.94, 0.97, 0.94), 'saturation': 0.72}
SHIP = {'multiply': (0.95, 1.01, 0.91), 'saturation': 0.9}
LIGHT = {'forest': FOREST, 'ship': SHIP}
CUTS = {
    # name: box of the whole one in its painting, of its heap in the other, painted pixels in a game pixel for each
    'forest-jar': ((828, 158, 1042, 428), (783, 174, 1115, 300), 9.8, 9.8),
    'forest-crate': ((72, 180, 332, 428), (25, 179, 366, 300), 9.6, 9.8),
    'forest-basket': ((452, 164, 716, 428), (409, 186, 746, 300), 9.6, 9.8),
    'forest-chest': ((1156, 194, 1468, 428), (1157, 176, 1502, 300), 10.4, 9.8),
    'ship-tank': ((820, 590, 1042, 888), (782, 474, 1119, 592), 10.2, 9.8),
    'ship-box': ((60, 650, 332, 888), (26, 478, 367, 592), 9.6, 9.8),
    'ship-canister': ((416, 680, 728, 888), (409, 450, 742, 592), 9.8, 9.8),
    'ship-case': ((1116, 722, 1484, 888), (1157, 500, 1508, 592), 10.4, 9.8),
}
FRAME = 48, 30


def both(name):
    whole, heap, scale, heap_scale = CUTS[name]
    light = LIGHT[name.split('-')[0]]

    return [cut('.', 'breakables', whole, scale, light), cut('.', 'breakables-broken', heap, heap_scale, light)]


def in_a_row(pictures):
    """each on its feet in the middle of its frame, as the game's other sheets of breakables are"""
    width, height = FRAME
    row = Image.new('RGBA', (width * len(pictures), height))
    for i, picture in enumerate(pictures):
        row.alpha_composite(picture, (i * width + (width - picture.width) // 2, height - picture.height))

    return row


if __name__ == '__main__':
    made = []
    for sheet in LIGHT:
        parts = [part for name in CUTS if name.startswith(sheet) for part in both(name)]
        made += [calm(without_crumbs(picture)) for picture in pixelized(f'breakables-{sheet}', parts, COLOURS)]

    OUT.mkdir(parents=True, exist_ok=True)
    for i, picture in enumerate(made):
        name = list(CUTS)[i // 2] + ('-broken' if i % 2 else '')
        picture.save(OUT / f'{name}.png', optimize=True)
        print(name, picture.size)

    in_a_row(made).save(OUT / 'sheet.png', optimize=True)
