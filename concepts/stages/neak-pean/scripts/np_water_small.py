"""The painted water's two smallest places: the foam that heaves where the False Naga is about to come up on the lake
behind the island's paving (`dress/is-wake-0..5`, its last row the one above the paving), and the splash of
a leaping fish (`fx/air-splash-0..4`, its last row on the water).

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python np_water_small.py
"""
from PIL import Image

from np_art import save
from np_spray import tinted
from np_water_join import turned
from np_water_pieces import crowns, low_foam
from np_water_ring import hushed

WAKE = (84, 11)
SPLASH = (21, 13)


def wake(beat):
    """The low foam before a second one behind it, that goes out to both sides from it and fades."""
    wide, tall = WAKE
    out = Image.new('RGBA', WAKE)
    near, far = low_foam()
    out_by = (beat * 2) % 12
    for side, one in ((-1, far), (1, turned(far))):
        half = one.crop((0, 0, 37, one.height)) if side < 0 else one.crop((one.width - 37, 0, one.width, one.height))
        left = 4 - out_by if side < 0 else wide - 41 + out_by
        half = tinted(half, alpha=1 - beat / 8)
        out.alpha_composite(half, (max(0, left), tall - 3 - one.height), (max(0, -left), 0))

    out.alpha_composite(near, ((wide - near.width) // 2 + (0, 1, 2, 3, 2, 1)[beat], 0))

    return out


def splash(beat):
    out = Image.new('RGBA', SPLASH)
    crown = crowns()[(1, 3, 2, 0, 0)[beat]]
    crown = turned(crown) if beat == 4 else crown
    out.alpha_composite(crown, ((SPLASH[0] - crown.width) // 2, SPLASH[1] - crown.height))

    return tinted(out, alpha=0.6) if beat == 4 else out


def keep():
    for beat in range(6):
        save(hushed(wake(beat), roof=190, over=0.5), f'dress/is-wake-{beat}.png')

    for beat in range(5):
        save(hushed(splash(beat), roof=190, over=0.5), f'fx/air-splash-{beat}.png')


if __name__ == '__main__':
    keep()
