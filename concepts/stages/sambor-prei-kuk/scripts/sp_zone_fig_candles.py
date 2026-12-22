"""The row of candles people leave in the Fig Ruin (`dress/fi-candles-0..3.png`): each its own stem, burnt to its
own height, a clear gap to the next, its flame amber in a dark rim and on a beat of its own.

    python3 sp_zone_fig_candles.py [--look]
"""
from PIL import Image

from sp_dress_kit import dice, grounded, save
from sp_zone_fig_draw import CLAY, blank, brick, dot, looked, only_looking

FRAMES = 4
# wax by lamplight: its lit side, its body, its shade; dim enough that the niche's glow over it leaves it whole
WAX = [(214, 188, 142), (178, 146, 106), (122, 94, 76)]
FLAME = {'r': (150, 62, 30), 'a': (226, 128, 42), 'g': (248, 190, 88), 'w': (255, 232, 166)}
# a flame's rows from its tip down, leaning a little one way and the other
STANDS = [
    ['.r.', 'rar', 'aga', 'gwg', 'rgr'],
    ['r..', 'ra.', 'rar', 'gwg', 'rgr'],
    ['...', '.r.', 'rar', 'gwg', 'rgr'],
    ['..r', '.ar', 'rar', 'gwg', 'rgr'],
]
# (left, how tall it still is) of each stem
STEMS = [(1, 4), (8, 6), (14, 3), (20, 5)]
SIZE, SHELF = (25, 15), 11


def flame(values, x, foot, stand):
    rows = STANDS[stand % len(STANDS)]
    for i, row in enumerate(rows):
        for dx, mark in enumerate(row):
            if mark != '.':
                dot(values, x + dx, foot - len(rows) + 1 + i, FLAME[mark])


def stem(values, x, tall):
    top = SHELF - tall
    for y in range(top, SHELF):
        for dx, tone in enumerate(WAX):
            dot(values, x + dx, y, tone)

    # a run of wax down its lit side, and the pool it stands in
    dot(values, x, top, WAX[1])
    dot(values, x - 1, SHELF - 1, WAX[1])
    dot(values, x + 3, SHELF - 1, WAX[2])


def row(frame):
    values = blank(*SIZE)
    for box in ((0, SHELF, 11, 3), (12, SHELF, 12, 3)):
        brick(values, box, dice('fi-candles'), CLAY, chipped=0)

    for i, (x, tall) in enumerate(STEMS):
        stem(values, x, tall)
        flame(values, x, SHELF - tall - 1, frame + i * 3 + i // 2)

    return grounded(Image.fromarray(values, 'RGBA'), 'fi', 'fi-candles', thick=0.8)


def main():
    made = {f'fi-candles-{frame}': row(frame) for frame in range(FRAMES)}
    looked(made, 10)
    if not only_looking():
        for name, image in made.items():
            save(image, name)

    print({name: image.size for name, image in made.items()})


if __name__ == '__main__':
    main()
