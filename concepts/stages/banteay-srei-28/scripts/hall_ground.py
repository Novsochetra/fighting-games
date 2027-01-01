"""The four paintings of the drowned hall's ground, toned and cut for Pixelize's tile maker (`chatgpt/hall/cut/`).

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python hall_ground.py
"""
import numpy as np
from PIL import Image

from road_earth import CELL
from sd_art import MISSION, cleared, graded, grown
from way_ground import MAGENTA, end_to_end, going_down, hanging

HALL = MISSION / 'chatgpt/hall'
CUT = HALL / 'cut'
FLAT = (30, 41, 39)
MOVED = (400, 700)
STONES = 0.7
SHIFTS = (64, -64, 96, -96, 144, -144)
DEEP = {'multiply': (0.9, 0.98, 1.0), 'saturation': 0.7}
TONES = {
    'block': {'multiply': (0.94, 1.0, 1.0), 'saturation': 0.72},
    'top': {'multiply': (0.95, 0.98, 0.95), 'saturation': 0.8},
    'earth': {'multiply': (1.04, 1.12, 1.14), 'saturation': 0.66},
    'under': {'multiply': (0.66, 0.74, 0.76), 'saturation': 0.7},
}


def painted(name):
    return Image.open(HALL / f'hall-{name}.png').convert('RGB')


def pale_roots(rgb):
    red, green, blue = (rgb[..., i] for i in range(3))

    return (red > 125) & (red > green) & (green > blue + 14) & (green > 96) & (red - green < 46)


def inside():
    """pale roots and moss come again as small stars at every edge: the stone or clay beside each lies over it"""
    rgb = np.asarray(painted('earth')).astype(int).copy()
    red, green, blue = (rgb[..., i] for i in range(3))
    moss = (green > red + 4) & (green > blue + 40)
    away = grown(pale_roots(rgb) | moss, CELL)
    for shift in SHIFTS:
        use = away & ~np.roll(away, shift, 1)
        rgb[use], away = np.roll(rgb, shift, 1)[use], away & ~use

    return Image.fromarray(rgb.astype(np.uint8))


def smaller(picture):
    """at full size one stone fills a terrace's whole side"""
    return picture.resize(tuple(round(side * STONES) for side in picture.size), Image.Resampling.NEAREST)


def filled(block):
    """the flat dark middle of the block shows at every inner corner of the ground, so the painted inside goes in there"""
    rgb = np.asarray(block).astype(int)
    flat = np.abs(rgb - np.array(FLAT)).sum(-1) < 24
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
        'hall-block': toned('block'),
        'hall-top': end_to_end(toned('top')),
        'hall-earth': smaller(going_down(graded(inside(), **TONES['earth']).convert('RGB'))),
        'hall-under': hanging(toned('under')),
    }
    for name, picture in made.items():
        picture.save(CUT / f'{name}.png')
        print(name, picture.size)
