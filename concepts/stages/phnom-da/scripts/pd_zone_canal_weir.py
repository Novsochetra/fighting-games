"""The fishers' weir in the old canal: stakes driven in a row to lead the fish, split canes laced
between them, a cast net hung to dry and a cormorant on a stake's head. Light from the left."""
import numpy as np

from pd_back_water_kit import picture_of
from pd_zone_canal_things import cane, drawn, net_between


# a stake stands straight, or one in six leans a full step in four rows, so that its steps read as a
# slant and never as a kink
LEANS = (-1, 0, 0, 0, 0, 0, 0, 1)


def weir(width, height, tones, seed, gaps=(), cord=None, perch=False):
    """Stakes driven in a row to lead the fish: no two of one height, a few leaning, some gone, a few
    split canes laced along them low over the water; a net hung to dry between the two tallest."""
    chance = np.random.default_rng(seed)
    pixels = drawn(width, height)
    stakes = []
    x = 3
    while x < width - 5:
        inside = all(not left <= x <= right for left, right in gaps)
        if inside:
            tall = int(height * chance.uniform(0.42, 0.98))
            lean = int(chance.choice(LEANS)) * (tall // 4)
            thick = 2 if chance.random() < 0.72 else 3
            cane(pixels, [(x, height - 1), (x + lean, height - tall)], tones, thick, 7 + x % 4)
            stakes.append((x + lean, height - tall))

        x += int(chance.integers(4, 10))

    for left, right in fenced(width, gaps):
        slats(pixels, (left, right), tones, chance)

    if cord:
        hung_net(pixels, stakes, cord)

    if perch:
        cormorant(pixels, min((stake for stake in stakes[-7:] if stake[1] >= 10), key=lambda stake: stake[1]))

    return picture_of(pixels)


def hung_net(pixels, stakes, cord):
    """A cast net hung over two neighbouring stakes to dry, slack between their heads."""
    pairs = [(first, second) for first, second in zip(stakes[:6], stakes[1:6]) if 8 <= second[0] - first[0] <= 16]
    first, second = min(pairs, key=lambda pair: pair[0][1] + pair[1][1])
    net_between(pixels, (first[0] + 1, first[1] + 2), (second[0], second[1] + 2), (3, 15), cord)


# a cormorant drying its wings, its feet on the last row and column 5: # body, + sheen, o beak
CORMORANT = ['....##o....',
             '....#......',
             '....#......',
             '+...##...+.',
             '##.####.##.',
             '.#+#####+..',
             '...####....',
             '...###.....',
             '....##.....',
             '....#.#....']


def cormorant(pixels, head):
    """A cormorant on a stake's head, dark against the water, its wings held out to dry."""
    x, y = head
    tones = {'#': (32, 36, 35), '+': (74, 82, 74), 'o': (150, 132, 88)}
    for row, line in enumerate(CORMORANT):
        for column, mark in enumerate(line):
            if mark in tones:
                pixels[y - len(CORMORANT) + row, x - 4 + column] = (*tones[mark], 255)


def fenced(width, gaps):
    edges = [0, *[edge for gap in gaps for edge in gap], width]

    return [(left + 2, right - 2) for left, right in zip(edges[::2], edges[1::2]) if right - left > 14]


def slats(pixels, between, tones, chance):
    """Split canes stood side by side between the stakes, their heads uneven, one here and there gone."""
    height = pixels.shape[0]
    head = 7
    for x in range(*between):
        head = int(np.clip(head + chance.integers(-1, 2), 4, 9))
        if chance.random() < 0.12:
            continue

        for y in range(height - head, height):
            if pixels[y, x, 3] == 0:
                tone = tones[2] if y == height - head else tones[1] if x % 3 else tones[0]
                pixels[y, x] = (*tone, 255)
