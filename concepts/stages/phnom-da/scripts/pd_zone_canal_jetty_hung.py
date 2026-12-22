"""What hangs on the old jetty: a fisher's trap drying under its boards, and the red krama its lookouts have tied round
the tall pile. Light from the left."""
import numpy as np

from pd_back_water_fields import tones

ROPE = tones('4a4030', '8b7a58', 'b8a67c')
CANE = tones('2c241a', '5c4a30', '8d7347', 'b89a62')
KRAMA = tones('4c2526', '7c3a34', 'a5604c')

# a fisher's trap hung up by its mouth to dry: a flared rim, its throat, a long belly drawn together at the tail:
# [columns to the left of its middle, to the right], row by row
TRAP = [(6, 6), (6, 6), (5, 5), (4, 4), (3, 4), (3, 4), (4, 4), (4, 5), (5, 5), (5, 5), (5, 6), (5, 6), (5, 6), (5, 5),
        (4, 5), (4, 5), (3, 4), (3, 3), (2, 3), (2, 2), (1, 1), (1, 1), (2, 2)]


def trap(pixels, corner):
    x, y = corner
    for row in range(5):
        for column in (x - 5 + row, x + 5 - row):
            pixels[y + 4 - row, column] = (*ROPE[1], 255)
    for row, (left, right) in enumerate(TRAP):
        for column in range(-left, right + 1):
            share = (column + left) / (left + right)
            rib = (column * 3 + row) % 4 == 0
            if rib and 2 < row < 16 and share > 0.3 and (column + row) % 2:
                continue

            lit = 3 if share < 0.3 else 2 if share < 0.68 else 1
            tone = 3 if row == 0 else 0 if row == 1 or row == 20 else max(0, lit - 2) if rib else lit
            pixels[y + 5 + row, x + column] = (*CANE[tone], 255)


def krama(pixels, knot):
    """A raider's red scarf tied round the tall pile, its two ends blown to the right."""
    x, y = knot
    for step in range(-3, 4):
        pixels[y - (step > 1), x + step] = (*KRAMA[2 if step < 0 else 1], 255)
        pixels[y + 1 - (step > 1), x + step] = (*KRAMA[1 if step < 1 else 0], 255)
    for step in range(13):
        row = y + round(1.6 * np.sin(step / 3.2)) + step // 5
        for down in range(3 if step < 10 else 2):
            check = (step + down) % 4 == 3
            pixels[row + down, x + 4 + step] = (*(KRAMA[0] if check else KRAMA[2 if down == 0 else 1]), 255)
    for step in range(7):
        pixels[y + 3 + step // 2, x + 4 + step] = (*KRAMA[1 if step % 3 else 0], 255)
        pixels[y + 4 + step // 2, x + 4 + step] = (*KRAMA[0], 255)
