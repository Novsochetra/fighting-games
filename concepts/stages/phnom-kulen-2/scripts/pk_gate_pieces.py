"""The two gates of the road and the things that break. `PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python pk_gate_pieces.py`"""
from PIL import Image

from pk_art import MISSION
from pk_cut import cut
from pk_one_sheet import pixelized

# five painted pixels in a game pixel: the doorways come out 75 tall, as on the other roads
GATE_SCALE, GATE_COLOURS = 5, 36
MORNING = {'multiply': (0.94, 0.97, 0.96), 'saturation': 0.72}
DUSK = {'multiply': (0.9, 0.9, 1), 'saturation': 0.66}
CELL = (48, 32)
BREAKS = [
    # whole, then broken
    ((48, 192, 356, 500), (20, 756, 368, 904)),
    ((404, 176, 740, 500), (392, 736, 744, 900)),
    ((780, 204, 1128, 504), (764, 740, 1128, 904)),
    ((1160, 244, 1508, 504), (1156, 776, 1516, 904)),
]


def dark_inside(gate, box):
    """the gate room's far side was left open in the painting: it is as dark as the room"""
    left, top, right, foot = box
    room = gate.crop(box).convert('RGBA')
    dark = min((colour[:3] for _, colour in room.getcolors(100000) if colour[3]), key=sum)
    back = Image.new('RGBA', (right - left, foot - top), (*dark, 255))
    back.alpha_composite(room)
    gate.paste(back, (left, top))

    return gate


def breakables():
    parts = [cut('gates', 'breakables', box, 12, MORNING) for pair in BREAKS for box in pair]
    pictures = pixelized('gates-breakables', parts, 28)
    sheet = Image.new('RGBA', (CELL[0] * len(pictures), CELL[1]))
    for index, picture in enumerate(pictures):
        sheet.alpha_composite(picture, (CELL[0] * index + (CELL[0] - picture.width) // 2, CELL[1] - picture.height))

    return sheet


if __name__ == '__main__':
    out = MISSION / 'art/gates'
    out.mkdir(parents=True, exist_ok=True)
    start = pixelized('gates-start', [cut('gates', 'start', (84, 36, 1424, 968), GATE_SCALE, MORNING)], GATE_COLOURS)[0]
    end = pixelized('gates-end', [cut('gates', 'end', (76, 16, 1456, 968), GATE_SCALE, DUSK)], GATE_COLOURS)[0]
    for name, picture in {'start': dark_inside(start, (158, 84, 186, 154)), 'end': end, 'breakables': breakables()}.items():
        picture.save(out / f'{name}.png', optimize=True)
        print(name, picture.size)
