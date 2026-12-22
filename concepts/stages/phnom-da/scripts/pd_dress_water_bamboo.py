"""Bamboo, drawn: poles, and small pictures out of letters."""
import numpy as np
from PIL import Image

BAMBOO = {'i': (30, 28, 22), 'h': (222, 206, 148), 'm': (184, 160, 96), 's': (124, 104, 62), 'd': (78, 64, 42), 'k': (30, 26, 24)}


def letters(rows, colours):
    pixels = np.zeros((len(rows), len(rows[0]), 4), np.uint8)
    for j, row in enumerate(rows):
        for i, letter in enumerate(row):
            if letter != '.':
                pixels[j, i] = (*colours[letter], 255)

    return Image.fromarray(pixels)


def bamboo_pole(length, across=False, node=17, start=5):
    """A bamboo pole five pixels thick, lit from the left, or from above when it lies."""
    pixels = np.zeros((length, 6, 4), np.uint8)
    pixels[...] = [(*BAMBOO[letter], 255) for letter in 'ihmmsi']
    for row in range(start, length, node):
        pixels[row, 1:5] = [(*BAMBOO[letter], 255) for letter in 'ssdd']
        pixels[max(row - 1, 0), 1:5] = [(*BAMBOO[letter], 255) for letter in 'hhms']

    pole = Image.fromarray(pixels)

    return pole.rotate(-90, expand=True).transpose(Image.Transpose.FLIP_LEFT_RIGHT) if across else pole


ROPE = {'i': (52, 42, 30), 'r': (150, 122, 80), 'l': (196, 168, 116)}
LASHING = ['ilrrlrri', 'irrlrrli', 'irlrrlri', 'ilrrlrri']
