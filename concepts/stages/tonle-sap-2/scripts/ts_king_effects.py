"""The steam and the lake water of the Pressure King's fight: ChatGPT's frames through Pixelize, each row as one strip.

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python ts_king_effects.py
"""
import numpy as np
from PIL import Image

from ts_art import MISSION, cleared, graded, raw_path
from ts_calm import calm, share_alone
from ts_one_sheet import pixelized

OUT = MISSION / 'art/king/effects'
# painted too blue beside the grey storm
STEAM = {'multiply': (0.955, 1, 0.995), 'saturation': 0.22}
LAKE = {'multiply': (0.92, 0.98, 0.94), 'saturation': 0.72}
SPLASH = {'multiply': (0.88, 1, 1), 'saturation': 0.4}
STRIPS = {
    # name: painting, rows, the columns of each frame, painted pixels in a game pixel, frame, where it is held, light, colours
    'kingSteamColumn': (
        'king-steam', (236, 860), ((36, 184), (272, 390), (462, 736), (760, 1005), (1044, 1274), (1335, 1498)),
        4.4, (72, 144), 'foot', STEAM, 8,
    ),
    'kingPuff': (
        'king-effects', (380, 576), ((96, 200), (324, 500), (598, 850), (937, 1180), (1262, 1420)),
        6.9, (38, 36), 'middle', STEAM, 8,
    ),
    'kingWave': (
        '../breakables-broken', (757, 910), ((17, 371), (398, 752), (770, 1125), (1150, 1518)),
        7.6, (50, 20), 'left', LAKE, 10,
    ),
    'kingSplash': (
        'king-effects', (812, 990), ((90, 228), (337, 571), (654, 869), (951, 1175), (1266, 1458)),
        5.3, (48, 34), 'foot', SPLASH, 10,
    ),
}


def foot_middle(picture):
    """the middle of what touches the floor, so that a column does not step aside from frame to frame"""
    solid = np.asarray(picture)[..., 3] > 0
    columns = np.flatnonzero(solid[-max(3, picture.height // 12):].any(0))

    return (columns[0] + columns[-1] + 1) / 2


def place(picture, frame, held):
    width, height = frame
    if held == 'middle':
        return round((width - picture.width) / 2), round((height - picture.height) / 2)
    if held == 'left':
        return 1, height - picture.height

    return min(max(0, round(width / 2 - foot_middle(picture))), width - picture.width), height - picture.height


def strip(name):
    painting, (top, foot), columns, scale, frame, held, light, colours = STRIPS[name]
    whole = graded(cleared(Image.open(raw_path(f'boss/{painting}'))), **light)
    parts = []
    for left, right in columns:
        # only the sides are cut to the painting: its height tells where the steam hangs over the floor
        part = whole.crop((left, top, right, foot))
        box = part.getchannel('A').getbbox()
        floor = box[3] if held == 'middle' else foot - top
        part = part.crop((box[0], box[1], box[2], floor))
        parts.append((part, tuple(round(side / scale) for side in part.size)))

    row = Image.new('RGBA', (frame[0] * len(parts), frame[1]))
    for i, picture in enumerate(pixelized(f'king-{name}', parts, colours)):
        picture = calm(picture)
        x, y = place(picture, frame, held)
        row.alpha_composite(picture, (i * frame[0] + x, y))

    return row


if __name__ == '__main__':
    OUT.mkdir(parents=True, exist_ok=True)
    for name in STRIPS:
        row = strip(name)
        row.save(OUT / f'{name}.png', optimize=True)
        print(name, row.size, 'colours', len(row.getcolors(9999)) - 1, 'alone', round(share_alone(row), 3))
