"""What lives and moves in the hamlet, each off a sheet of its own: the buffalo on the field bank, the washing in the
wind and the cooking fire. A pose's still parts are the first pose's, so only what moves moves.

    fx/yard-buffalo-*.png, dress/yard-washing-*.png, dress/yard-stove-*.png

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python road_living.py
"""
from PIL import Image

from sd_art import CACHE, MISSION, cleared, graded, save, sheet
from sd_one_sheet import pixelized
from road_middle import hazy
from road_yard import sized

SOURCE = MISSION / 'chatgpt/road/living.png'
# the poses stand this far apart in the painting
STEP = 384.3

# `moves`: the part of the cell that is each pose's own
BUFFALO = {'left': 10, 'rows': (60, 300), 'wide': 372, 'scale': 0.135, 'moves': None}
WASHING = {'left': 17, 'rows': (385, 638), 'wide': 352, 'scale': 0.18, 'moves': (45, 0, 317, 210)}
STOVE = {'left': 70, 'rows': (735, 970), 'wide': 245, 'scale': 0.115, 'moves': (88, 95, 176, 200)}

YARD_TONE = {'multiply': (0.82, 0.84, 0.84), 'saturation': 0.85}


def poses(picture, thing):
    top, bottom = thing['rows']
    lefts = [round(thing['left'] + STEP * i) for i in range(4)]
    cells = [picture.crop((left, top, left + thing['wide'], bottom)) for left in lefts]
    if thing['moves'] is None:
        return cells

    still = []
    for cell in cells:
        pose = cells[0].copy()
        pose.paste(cell.crop(thing['moves']), thing['moves'][:2])
        still.append(pose)

    return still


def made(name, thing, colours, tone):
    picture = cleared(Image.open(SOURCE))
    # what stands out on the field bank has the bank's own air over it
    toned = hazy if tone is None else (lambda cell: graded(cell, **tone))
    cells = [sized(toned(cell), thing['scale']) for cell in poses(picture, thing)]

    return pixelized(name, cells, colours)


if __name__ == '__main__':
    look = []
    for name, thing, colours, tone, folder in [
        ('buffalo', BUFFALO, 12, None, 'fx'),
        ('washing', WASHING, 14, YARD_TONE, 'dress'),
        ('stove', STOVE, 14, {'multiply': (0.95, 0.92, 0.88)}, 'dress'),
    ]:
        frames = made(f'road-{name}', thing, colours, tone)
        look += frames
        for i, frame in enumerate(frames):
            save(frame, f'{folder}/yard-{name}-{i}.png')

    print(sheet(look, CACHE / 'look-living.png', scale=6, across=4))
