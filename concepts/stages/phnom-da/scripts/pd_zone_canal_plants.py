"""What has rooted at the water's edge of the old canal, each plant with a shape of its own: a stand of reeds, a fern
that arches over, taro's broad leaves on their stalks. Light from the left; the storm has them all to the right."""
import numpy as np

from pd_back_water_fields import tones

GREEN = tones('1d2c22', '2f4732', '4b673e', '71894d', '99a866')
REED = tones('28352b', '4a5a3c', '76804f', 'a39f68')
TARO = ['.....33...',
        '..334432..',
        '.34444321.',
        '3444332210',
        '.33322211.',
        '...2211...',
        '....0.....']


def dot(pixels, x, row, tone):
    if 0 <= row < pixels.shape[0] and 0 <= x < pixels.shape[1]:
        pixels[row, x] = (*tone, 255)


def reeds(pixels, x, foot, chance, tall=12):
    """Thin blades of every height, one bent over at its middle, a brown head on the tallest."""
    for blade in range(6):
        high = max(3, tall - int(chance.integers(0, tall // 2 + 1)))
        root = x + blade * 2 - 5 + int(chance.integers(0, 2))
        for step in range(high):
            share = step / high
            column = root + round(share ** 2 * (2 + blade * 0.5))
            tone = 3 if share > 0.6 and blade < 3 else 2 if share > 0.3 else 1
            dot(pixels, column, foot - step, REED[tone])
        if blade == 2:
            for step in range(3):
                dot(pixels, root + 2, foot - high - step, (112, 78, 50))


def fern(pixels, x, foot, chance, tall=8):
    """Fronds that rise and arch over to both sides, their leaflets under them."""
    for reach in (-9, -5, 4, 8, 11):
        high = tall - abs(reach) // 4 + int(chance.integers(-1, 2))
        for step in range(abs(reach) + 1):
            share = step / abs(reach)
            row = foot - round(high * np.sin(share * 2.2) * 0.98)
            column = x + (step if reach > 0 else -step)
            dot(pixels, column, row, GREEN[3 if reach < 0 or share < 0.5 else 2])
            if step % 2 and share > 0.2:
                dot(pixels, column, row + 1, GREEN[1])


def taro(pixels, x, foot, chance, tall=9):
    """Two broad leaves, each nodding on its stalk, and one still furled."""
    for left, high in ((-9, tall), (1, tall - 3)):
        for step in range(high - 3):
            dot(pixels, x + round((left + 5) * step / high), foot - step, GREEN[1])
        for row, line in enumerate(TARO):
            for column, mark in enumerate(line):
                if mark != '.':
                    dot(pixels, x + left + column, foot - high - 2 + row, GREEN[int(mark)])
    for step in range(tall - 1):
        dot(pixels, x + 1 + step // 5, foot - step - int(chance.integers(0, 1)), GREEN[2 if step > 3 else 1])
