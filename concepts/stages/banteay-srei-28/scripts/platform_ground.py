"""The four paintings of the Central Platform's ground, toned and cut for Pixelize's tile maker (`chatgpt/platform/cut/`).

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python platform_ground.py
"""
import numpy as np
from PIL import Image

from sd_art import MISSION, cleared, graded
from way_ground import MAGENTA, end_to_end, going_down, hanging

PLATFORM = MISSION / 'chatgpt/platform'
CUT = PLATFORM / 'cut'
FLAT = (63, 29, 22)
MOVED = (400, 420)
STONES = 0.7
# the walk was painted on sky blue; the inside with a paved top, the underside below a whole temple
SKY = (153, 205, 253)
INSIDE_FROM, UNDER_FROM = 196, 632
DEEP = {'multiply': (0.84, 0.87, 0.9), 'saturation': 0.72}
RED_RIM = {'multiply': (0.88, 0.94, 0.94), 'saturation': 0.72}
# the inside is the quiet part: a hero fights before it
TONES = {
    'block': {'multiply': (0.89, 0.88, 0.82), 'saturation': 0.96},
    'top': {'multiply': (0.89, 0.88, 0.82), 'saturation': 0.96},
    'earth': {'multiply': (0.78, 0.79, 0.76), 'saturation': 0.7},
    'under': {'multiply': (0.68, 0.7, 0.68), 'saturation': 0.74},
}


def painted(name):
    picture = Image.open(PLATFORM / f'platform-{name}.png').convert('RGB')
    if name == 'top':
        rgb = np.asarray(picture).copy()
        rgb[np.abs(rgb.astype(int) - np.array(SKY)).sum(-1) < 90] = MAGENTA
        picture = Image.fromarray(rgb)

    return picture


def inside():
    whole = painted('earth')

    return going_down(whole.crop((0, INSIDE_FROM, whole.width, whole.height)))


def under():
    whole = painted('under')
    strip = Image.new('RGB', whole.size, MAGENTA)
    strip.paste(whole.crop((0, UNDER_FROM, whole.width, whole.height)), (0, 150))

    return strip


def smaller(picture):
    """at full size one stone fills a terrace's whole side"""
    return picture.resize(tuple(round(side * STONES) for side in picture.size), Image.Resampling.NEAREST)


def filled(block):
    """the flat dark middle of the block shows at every inner corner of the ground, so the painted inside goes in there"""
    rgb = np.asarray(block).astype(int)
    flat = np.abs(rgb - np.array(FLAT)).sum(-1) < 30
    stones = np.asarray(graded(inside(), **DEEP).convert('RGB'))
    rows = np.arange(len(rgb)) % len(stones)
    deep = np.roll(stones, MOVED, (0, 1))[rows]

    red = rgb[..., 1] < rgb[..., 0] * 0.66
    calm = np.asarray(graded(block, **RED_RIM).convert('RGB'))
    rgb = np.where(red[..., None], calm, rgb)

    return Image.fromarray(np.where(flat[..., None], deep, rgb).astype(np.uint8))


def toned(name, picture):
    out = Image.new('RGBA', picture.size, MAGENTA)
    out.alpha_composite(graded(cleared(picture), **TONES[name]))

    return out.convert('RGB')


if __name__ == '__main__':
    CUT.mkdir(exist_ok=True)
    block = painted('block')
    pink = np.asarray(cleared(block))[..., 3] == 0
    rgb = np.asarray(filled(block)).copy()
    rgb[pink] = MAGENTA
    made = {
        'platform-block': toned('block', Image.fromarray(rgb)),
        'platform-top': end_to_end(toned('top', painted('top'))),
        'platform-earth': smaller(graded(inside(), **TONES['earth']).convert('RGB')),
        'platform-under': hanging(toned('under', under())),
    }
    for name, picture in made.items():
        picture.save(CUT / f'{name}.png')
        print(name, picture.size)
