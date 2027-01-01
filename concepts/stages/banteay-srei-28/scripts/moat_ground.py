"""The four paintings of the Moat's ground, toned and cut for Pixelize's tile maker (`chatgpt/moat/cut/`).

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python moat_ground.py
"""
import numpy as np
from PIL import Image

from sd_art import MISSION, cleared, graded
from way_ground import MAGENTA, end_to_end, going_down, hanging

MOAT = MISSION / 'chatgpt/moat'
CUT = MOAT / 'cut'
# a carved stone would come again on every screen: a plain one of the same painting lies over it
PLAIN = (408, 560, 1024, 806)
CARVED = (884, 276, 1392, 528)
FLAT = (54, 29, 17)
MOVED = (300, 500)
STONES = 0.75
DEEP = {'multiply': (0.94, 0.98, 0.98), 'saturation': 0.62}
TONES = {
    'block': {'multiply': (0.94, 0.96, 0.96), 'saturation': 0.8},
    'top': {'multiply': (0.93, 0.95, 0.95), 'saturation': 0.8},
    'earth': {'multiply': (0.84, 0.9, 0.92), 'saturation': 0.72},
    'under': {'multiply': (0.68, 0.7, 0.7), 'saturation': 0.72},
}


def painted(name):
    return Image.open(MOAT / f'bank-{name}.png').convert('RGB')


def inside():
    earth = painted('earth')
    left, top, right, foot = CARVED
    earth.paste(earth.crop(PLAIN).resize((right - left, foot - top), Image.Resampling.NEAREST), (left, top))

    return earth


def smaller(picture):
    """at full size one stone fills an island's whole side"""
    return picture.resize(tuple(round(side * STONES) for side in picture.size), Image.Resampling.NEAREST)


def filled(block):
    """the flat dark middle of the block shows at every inner corner of the ground, so the painted inside goes in there"""
    rgb = np.asarray(block).astype(int)
    flat = np.abs(rgb - np.array(FLAT)).sum(-1) < 40
    deep = np.roll(np.asarray(graded(inside(), **DEEP).convert('RGB')), MOVED, (0, 1))

    return Image.fromarray(np.where(flat[..., None], deep, rgb).astype(np.uint8))


def toned(name):
    picture = filled(painted(name)) if name == 'block' else painted(name)
    out = Image.new('RGBA', picture.size, MAGENTA)
    out.alpha_composite(graded(cleared(picture), **TONES[name]))

    return out.convert('RGB')


if __name__ == '__main__':
    CUT.mkdir(exist_ok=True)
    made = {
        'bank-block': toned('block'),
        'bank-top': end_to_end(toned('top')),
        'bank-earth': smaller(going_down(graded(inside(), **TONES['earth']).convert('RGB'))),
        'bank-under': hanging(toned('under')),
    }
    for name, picture in made.items():
        picture.save(CUT / f'{name}.png')
        print(name, picture.size)
