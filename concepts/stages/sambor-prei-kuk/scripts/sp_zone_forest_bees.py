"""The wild comb under the tunnel's deck and the bees round it:

    dress/fo-comb.png       a comb hanging from an underside, its top row in it
    dress/fo-bees-0..7.png  the bees going round the comb's foot, each on its own ring, their wings a blur up and down

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_zone_forest_bees.py
"""
import math

from sp_zone_forest_ink import RUST, TEAL, canvas, chances, outlined, put, saved

COMB = ['d8a048', 'b07830', '8a5424', '5a3418']
BEE = ['2a2014', 'd8a040']
WINGS = ['e4d8b0', 'b8b496']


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


# each bee's ring: (how wide, how tall, where on it at first, rounds in the eight frames)
RINGS = [(11, 7, 0.4, 1), (7, 8, 2.3, -1), (4, 5, 4.1, 1), (10, 4, 5.2, -1), (6, 9, 1.2, 1), (12, 9, 3.4, 1)]


def bees(frame, size=(28, 24)):
    array = canvas(*size)
    for i, (wide, tall, start, rounds) in enumerate(RINGS):
        turn = start + rounds * frame * math.pi / 4
        x, y = round(size[0] / 2 + math.cos(turn) * wide), round(size[1] / 2 + math.sin(turn) * tall)
        ahead = 1 if -math.sin(turn) * rounds > 0 else -1
        put(array, x, y, BEE[1])
        put(array, x + ahead, y, BEE[0])
        raised = (frame + i) % 2
        put(array, x, y - 1 - raised, WINGS[0])
        put(array, x - ahead, y - 1, WINGS[1])

    return array


if __name__ == '__main__':
    saved(comb(), 'dress/fo-comb.png')
    for frame in range(8):
        saved(bees(frame), f'dress/fo-bees-{frame}.png')
