"""The wild comb under the tunnel's deck (the bees round it are cut in sp_painted_small.py):

    dress/fo-comb.png       a comb hanging from an underside, its top row in it

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_zone_forest_comb.py
"""
import math

from sp_zone_forest_ink import RUST, TEAL, canvas, chances, outlined, put, saved

COMB = ['d8a048', 'b07830', '8a5424', '5a3418']


def comb(width=10, height=15):
    """a tongue of comb, wide at its root and round at its tip, its cells catching the light"""
    chance = chances(71)
    array = canvas(width + 2, height + 2)
    for y in range(height):
        reach = (width / 2 + 1) * math.sin(math.pi * (0.35 + 0.65 * (y + 0.5) / height)) ** 0.8
        middle = width / 2 + 1
        for x in range(round(middle - reach), round(middle + reach)):
            share = (x - (middle - reach)) / (2 * reach)
            tone = COMB[0] if share < 0.25 else COMB[1] if share < 0.6 else COMB[2]
            if (x + (y // 2) % 2) % 3 == 0 and y % 2 and chance.random() < 0.8:
                tone = COMB[3]

            put(array, x, y + 1, tone)

    for x in range(width + 2):
        put(array, x, 0, RUST[6])

    return outlined(array, TEAL[4])


if __name__ == '__main__':
    saved(comb(), 'dress/fo-comb.png')
