"""What lives off the raiders and off the dark: a rat on the sledge's block, gone before the man under it
leaps, and a clump of pale mushrooms by the cell, where no day comes for anything green."""
import numpy as np

from pd_hill_kit import picture_of
from pd_kit_matter import ramp

RAT = ramp('#1f1916', '#3a2d26', '#5c483b', '#806753', '#a78b70')
PINK, EYE = (150, 104, 96), (18, 14, 14)
CAP = ramp('#3a2c2a', '#64493c', '#8f6e56', '#b8977a', '#dcc7a4')
STEM = ramp('#4c4440', '#857a70', '#b5aa9a')

# facing right: at rest, his nose up, and the two beats of his run; p is bare skin, e his eye
SITS = [('................11....', '...............1431...', '........1111..1331....', '.......122332112331...', '......122333321233e1..', '.....1223333322333331p',
         '.....1233333321112111.', 'p....123333222211.....', '.pp..122322211.p......', '...pppp11pppp.pp......'),
        ('................11.1..', '...............143131.', '........1111...13333p.', '.......1223321.1333e1.', '......12233332123331..', '.....1223333322333211.',
         '.....12333333222p.....', '.....12333322221......', 'ppp..122322211.p......', '..ppppp11pppp.pp......')]
RUNS = [('.............11..', '.....11111..1431.', 'pp..1223332113331', '..pp1233333223e3p', '....122333322331.', '.....1p1..11p1...', '....p1......p....'),
        ('.............11..', '....111111..1431.', '...12233332113331', 'pppp1233333223e3p', '....1223322223331', '......1p..p11....', '.......p...p.....')]
# where he is on each beat of his flight, (across, up): off the block, down onto the coil of rope beside it, over
# its edge and away. The game lets the picture sink as it plays (the tell's `flushRise`), so `up` is over that
FLIGHT = [(0, 5), (9, 14), (18, 17), (26, 13), (32, 5), (41, 8), (50, 2)]


def drawn(rows, canvas, at):
    for y, row in enumerate(rows):
        for x, mark in enumerate(row):
            if mark != '.':
                ink = PINK if mark == 'p' else EYE if mark == 'e' else RAT[int(mark)]
                canvas[at[1] + y, at[0] + x] = (*ink, 255)

    return picture_of(canvas)


def rat(frame):
    return drawn(SITS[frame], np.zeros((10, 22, 4)), (0, 0))


def rat_off(frame):
    """He runs off to the right: every picture as wide as his way, his first place in its middle."""
    across, up = FLIGHT[frame]

    return drawn(RUNS[frame % 2], np.zeros((26, 136, 4)), (60 + across, 19 - up))


# each mushroom: (its middle, how tall, half its cap, how deep the cap)
CLUMP = [(6, 8, 3.6, 4), (21, 7, 3.4, 4), (13.5, 13, 5.6, 5), (26, 4, 2.4, 3), (2, 4, 2.0, 2), (17.5, 5, 2.4, 3)]


def mushrooms():
    """Shelves of them on thin stems, each cap lit on its left, its gills in shade."""
    pixels = np.zeros((18, 29, 4))
    foot = len(pixels) - 2
    for middle, tall, half, deep in CLUMP:
        for up in range(tall):
            column = int(middle + (0.6 if up > tall * 0.5 else 0))
            for step in range(1 + (tall > 6)):
                pixels[foot - up, column + step] = (*STEM[2 - step - (up > tall - deep - 2)], 255)
        for row in range(deep):
            wide = half * (1 - ((deep - 0.35 - row) / deep) ** 2) ** 0.62
            for column in range(int(np.ceil(middle - wide)), int(np.floor(middle + wide)) + 1):
                across = (column - middle) / half
                tone = 3.6 - across * 1.5 - (row / deep) * 0.8 + (row == 0) * 0.6
                pixels[foot - tall - deep + 2 + row, column] = (*CAP[int(np.clip(round(tone), 1, 4))], 255)
        under = foot - tall + 2
        for column in range(int(np.ceil(middle - half * 0.8)), int(np.floor(middle + half * 0.8)) + 1):
            pixels[under, column] = (*CAP[0 if column % 2 else 1], 255)
    # the wet they grow out of
    pixels[foot + 1, 1:28] = (32, 27, 29, 120)

    return picture_of(pixels)
