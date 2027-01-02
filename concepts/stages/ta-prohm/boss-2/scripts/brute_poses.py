"""The Siege Brute's twenty-four poses on the game's pixels. ChatGPT painted two to a picture; each is brought to one size by his
fuel tank (brute_sizes.py), given the colours of the tree's bark, and all go through Pixelize on one sheet, for one
set of colours. Nothing is drawn.

    SD_CACHE=~/.cache/ta-prohm-boss PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python brute_poses.py
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageFilter

HERE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(HERE.parents[1] / 'banteay-srei-28/scripts'))
from brute_colours import LOOKS, recoloured
from calm import calm, share_alone
from sd_art import labelled, trimmed
from sd_one_sheet import pixelized

NAMES = {
    1: ('rest-1', 'rest-2'), 2: ('walk-1', 'walk-2'), 3: ('walk-3', 'walk-4'), 4: ('fist-up', 'fist-down'),
    5: ('gun-aims', 'gun-fires'), 6: ('ready', 'charge'), 7: ('tank', 'falls'), 8: ('hot', 'struck'),
    9: ('kneels', 'dead'), 10: ('fist-lifts', 'fist-strikes'), 11: ('step-1', 'step-2'), 12: ('fist-pressed', 'fist-pulled'),
}
# how large he is painted beside the first pose (brute_sizes.py: length, thickness and area of the tank's glass together)
PAINTED = {
    'rest-2': 1.02, 'walk-1': 0.95, 'walk-2': 0.96, 'walk-3': 0.98, 'walk-4': 0.99, 'fist-up': 0.97, 'fist-down': 0.97,
    'gun-aims': 0.98, 'gun-fires': 0.98, 'ready': 0.88, 'charge': 0.88, 'tank': 0.98, 'falls': 0.98, 'hot': 1.02,
    'struck': 0.91, 'kneels': 0.93, 'dead': 0.93, 'fist-lifts': 0.88, 'fist-strikes': 0.9, 'step-1': 0.95, 'step-2': 0.955,
    'fist-pressed': 0.95, 'fist-pulled': 0.94,
}
TALL = 114
# his hide is far more purple than the cold shine on his iron
HIDE = 0.14


def grown(mask, by):
    return np.asarray(Image.fromarray(mask).filter(ImageFilter.MaxFilter(2 * by + 1)))


def without_backdrop(picture):
    """sd_art's `cleared` takes his purple hide for the backdrop's rim; here only what lies at the backdrop is mended"""
    rgb = np.asarray(picture.convert('RGB')).astype(int)
    pink = np.minimum(rgb[..., 0], rgb[..., 2]) - rgb[..., 1]
    clear = pink > 110
    rim = ~clear & grown(clear, 3) & (pink > 30)
    out = np.dstack([rgb, np.where(clear, 0, 255)])
    out[rim, :3] = rgb[rim].min(-1, keepdims=True) // 2
    out[clear] = 0

    return Image.fromarray(out.astype(np.uint8))


def without_specks(sprite, least=12):
    """what is left of the shadow painted under him, in specks that touch nothing of his"""
    pixels = np.asarray(sprite.convert('RGBA'))
    labels, _ = labelled(pixels[..., 3] > 0)
    kept = np.bincount(labels.ravel())[labels] >= least

    return trimmed(Image.fromarray(np.where(kept[..., None], pixels, 0).astype(np.uint8)))


def halves(number):
    picture = np.asarray(without_backdrop(Image.open(HERE / f'chatgpt/brute-{number}.png')))
    coarse = 4
    labels, count = labelled(picture[::coarse, ::coarse, 3] > 0)
    sizes = np.bincount(labels.ravel())
    middles = np.array([np.nonzero(labels == one)[1].mean() for one in range(1, count + 1)])
    great = sorted(np.argsort(sizes[1:])[-2:], key=lambda one: middles[one])
    side = np.concatenate([[-1], np.abs(middles[:, None] - middles[great]).argmin(1)])
    mine = [np.asarray(Image.fromarray(side[labels] == one).filter(ImageFilter.MaxFilter(3))) for one in (0, 1)]
    whole = [part.repeat(coarse, 0).repeat(coarse, 1)[:picture.shape[0], :picture.shape[1], None] for part in mine]

    return [trimmed(Image.fromarray(np.where(part, picture, 0).astype(np.uint8))) for part in whole]


def poses():
    found = {name: half for number in NAMES for name, half in zip(NAMES[number], halves(number))}
    scale = TALL / found['rest-1'].height
    sized = [(half, scale / PAINTED.get(name, 1)) for name, half in found.items()]
    parts = [(recoloured(half, LOOKS['bark'], HIDE), (round(half.width * by), round(half.height * by))) for half, by in sized]
    done = pixelized('brute-poses', parts, HERE / 'palettes/brute-bark.hex', agent='Ta Prohm boss')

    return {name: (raw, calm(without_specks(raw) if name == 'dead' else raw)) for name, raw in zip(found, done)}


if __name__ == '__main__':
    (HERE / 'art/brute').mkdir(exist_ok=True)
    inks = set()
    for name, (raw, sprite) in poses().items():
        sprite.save(HERE / f'art/brute/{name}.png')
        inks |= {colour[:3] for _, colour in sprite.getcolors() if colour[3]}
        print(f'{name:10} {sprite.size} lone {100 * share_alone(raw):.0f}% -> {100 * share_alone(sprite):.0f}%')
    print('colours in all', len(inks))
