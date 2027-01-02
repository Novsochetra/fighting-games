"""The Siege Brute in the colours of the court. Each spot of the painting is of one material (hide, iron, plate, light);
it takes the same step, dark to light, of that material's own ramp. Pixelize then sets the pixels with exactly those inks.
Nothing is drawn.

    SD_CACHE=~/.cache/ta-prohm-boss PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python brute_colours.py court.png
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(HERE.parents[1] / 'banteay-srei-28/scripts'))
from calm import calm, share_alone
from sd_art import cleared, trimmed
from sd_one_sheet import pixelized

TALL, MIDDLE, FEET = 114, 288, 171
IRON = '0f0e14 1b1b24 292a2e 3a3834 50483b 6b5c47 8b7656'
PLATE = '54493c 766650 9c8765 bfa679 dcc48e f5e0ad'
LOOKS = {
    # the court's wet blue-green stone, with the light of moss in the sun
    'stone': {'hide': '121a1f 1d2c30 294044 37585a 4f7570 73978a', 'light': '3f4f14 6b7f16 9db01f ccd93c f2f5a0'},
    # the bark of the great tree, with the amber light of the afternoon
    'bark': {'hide': '1f1316 351f1e 4e2f28 6c4633 8d6544 b08a5e', 'light': '6b2f0c b05210 ec8f22 ffc759 fff0bd'},
}


def ramp(inks):
    return np.array([list(bytes.fromhex(ink)) for ink in inks.split()], float)


def stepped(grey, inks, low, high):
    at = np.clip((grey - low) / (high - low), 0, 1) * (len(inks) - 1)
    lower = np.floor(at).astype(int).clip(0, len(inks) - 2)
    share = (at - lower)[..., None]

    return inks[lower] * (1 - share) + inks[lower + 1] * share


def materials(rgb, least_purple=0):
    red, green, blue = (rgb[..., i].astype(float) for i in range(3))
    grey = 0.3 * red + 0.59 * green + 0.11 * blue
    light = (green > red * 0.85) & (green > blue * 1.6) & (green > 45)
    hide = ~light & (blue - green > 1.5) & (red - green > 3) & (grey > 14)
    hide &= np.minimum(red, blue) - green >= least_purple * grey
    plate = ~light & ~hide & (grey > 104)

    return grey, {'light': light, 'hide': hide, 'plate': plate, 'iron': ~(light | hide | plate)}


def recoloured(painting, look, least_purple=0):
    picture = np.asarray(painting.convert('RGBA'))
    grey, found = materials(picture[..., :3], least_purple)
    inks = {**look, 'iron': IRON, 'plate': PLATE}
    spans = {'light': (50, 210), 'hide': (12, 120), 'plate': (80, 205), 'iron': (4, 125)}
    out = np.zeros((*grey.shape, 3))
    for name, where in found.items():
        out[where] = stepped(grey, ramp(inks[name]), *spans[name])[where]

    return Image.fromarray(np.dstack([out.round(), picture[..., 3]]).astype(np.uint8))


def in_court(court, sprite):
    shot = court.copy()
    big = sprite.resize((sprite.width * 2, sprite.height * 2), Image.NEAREST)
    shot.alpha_composite(big, (MIDDLE * 2 - sprite.width, FEET * 2 - big.height))

    return shot


if __name__ == '__main__':
    court = Image.open(sys.argv[1]).convert('RGBA')
    painting = trimmed(cleared(Image.open(HERE / 'chatgpt/design-d.png')))
    size = round(painting.width * TALL / painting.height), TALL
    for name, look in LOOKS.items():
        file = HERE / f'palettes/brute-{name}.hex'
        file.write_text('\n'.join(f'{IRON} {PLATE} {look["hide"]} {look["light"]}'.split()) + '\n')
        [raw] = pixelized(f'brute-{name}', [(recoloured(painting, look), size)], file, agent='Ta Prohm boss')
        sprite = calm(raw)
        sprite.save(HERE / f'art/brute-{name}.png')
        print(name, 'colours', len(sprite.getcolors()) - 1, 'lone %.1f%% -> %.1f%%' % (100 * share_alone(raw), 100 * share_alone(sprite)))
        in_court(court, sprite).save(HERE / f'shown/brute-{name}.png')
