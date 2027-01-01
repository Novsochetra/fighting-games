"""The four paintings of the Courts' ground, toned and cut for Pixelize's tile maker (`chatgpt/court/cut/`).

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python court_ground.py
"""
import numpy as np
from PIL import Image

from road_earth import CELL
from sd_art import MISSION, cleared, graded, grown
from way_ground import MAGENTA, end_to_end, going_down, hanging

COURT = MISSION / 'chatgpt/court'
CUT = COURT / 'cut'
FLAT = (62, 30, 17)
MOVED = (96, 608)
STONES = 0.7
# straw tufts painted in the inside come again as pale stars: the stone or sand beside each lies over it
SHIFTS = (64, -64, 96, -96, 144, -144)
DEEP = {'multiply': (0.72, 0.76, 0.76), 'saturation': 0.72}
# the inside is the quiet part: a hero fights before it
TONES = {
    # greyer than the inside, the ends of its steps stood on it like squares pasted on
    'block': {'multiply': (0.96, 0.92, 0.9), 'saturation': 0.78},
    'top': {'multiply': (0.92, 0.96, 0.93), 'saturation': 0.68},
    'earth': {'multiply': (0.76, 0.8, 0.8), 'saturation': 0.72},
    'under': {'multiply': (0.66, 0.74, 0.7), 'saturation': 0.62},
}


# the red stones of the rim are brighter than the inside they close: they would stand like a strip pasted on
RED_RIM = {'multiply': (0.76, 0.84, 0.86), 'saturation': 0.78}


def painted(name):
    return Image.open(COURT / f'court-{name}.png').convert('RGB')


def straw(rgb):
    red, green, blue = (rgb[..., i] for i in range(3))

    return (red > 205) & (green > 158) & (blue < 150)


def inside():
    rgb = np.asarray(painted('earth')).astype(int).copy()
    pale = grown(straw(rgb), CELL * 2)
    for shift in SHIFTS:
        use = pale & ~np.roll(pale, shift, 1)
        rgb[use], pale = np.roll(rgb, shift, 1)[use], pale & ~use

    return Image.fromarray(rgb.astype(np.uint8))


def smaller(picture):
    """at full size one stone fills a terrace's whole side"""
    return picture.resize(tuple(round(side * STONES) for side in picture.size), Image.Resampling.NEAREST)


def filled(block):
    """the flat dark middle of the block shows at every inner corner of the ground, so the painted inside goes in there"""
    rgb = np.asarray(block).astype(int)
    flat = np.abs(rgb - np.array(FLAT)).sum(-1) < 40
    deep = np.roll(np.asarray(graded(inside(), **DEEP).convert('RGB')), MOVED, (0, 1))

    red = (rgb[..., 1] < 125) & (rgb[..., 2] < 125)
    calm = np.asarray(graded(block, **RED_RIM).convert('RGB'))
    rgb = np.where(red[..., None], calm, rgb)

    return Image.fromarray(np.where(flat[..., None], deep, rgb).astype(np.uint8))


def toned(name):
    picture = filled(painted(name)) if name == 'block' else painted(name)
    out = Image.new('RGBA', picture.size, MAGENTA)
    out.alpha_composite(graded(cleared(picture), **TONES[name]))

    return out.convert('RGB')


if __name__ == '__main__':
    CUT.mkdir(exist_ok=True)
    made = {
        'court-block': toned('block'),
        'court-top': end_to_end(toned('top')),
        'court-earth': smaller(going_down(graded(inside(), **TONES['earth']).convert('RGB'))),
        'court-under': hanging(toned('under')),
    }
    for name, picture in made.items():
        picture.save(CUT / f'{name}.png')
        print(name, picture.size)
