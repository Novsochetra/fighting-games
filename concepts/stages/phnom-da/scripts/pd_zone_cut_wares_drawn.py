"""The parts of the quarrymen's wares no painting has flat from the side: their rack of old bamboo, a long saw with
a grip at either end and a splitter's iron wedge."""
import numpy as np

from pd_zone_cut_wood import ROPE, pole

CANE = [(40, 30, 22), (70, 54, 34), (102, 82, 50), (134, 110, 68), (164, 140, 92), (190, 168, 118)]
STEEL = [(40, 38, 44), (70, 70, 76), (108, 112, 114), (152, 158, 156), (198, 202, 194)]
GRIP = [(52, 32, 22), (92, 58, 36), (134, 90, 56)]


def rack(pixels):
    """Two posts and two rails of bamboo gone grey, tied at their crossings."""
    tall = pixels.shape[0]
    pole(pixels, (2, 9), (45, 8), (3, 2.6), CANE, 3)
    pole(pixels, (2, tall - 6), (45, tall - 6), (3, 2.8), CANE, 5)
    for x, seed in ((4, 8), (42, 9)):
        pole(pixels, (x + 0.5, tall - 2), (x + 0.5, 6), (3, 2.6), CANE, seed)
        for row in (8, tall - 7):
            pixels[row, x - 1:x + 2, :3] = ROPE[2]
            pixels[row + 1, x - 1:x + 2, :3] = ROPE[0]

    return pixels


def handsaw(pixels, start, long, slope=0):
    """A two-man saw: its back straight, its belly deepest in the middle, teeth along it, a wooden grip upright
    at each end; its right end `slope` rows lower."""
    left, top = start
    for i in range(2, long - 2):
        share = (i - 2) / (long - 5)
        row = top + round(slope * i / long)
        deep = 3 + round(1.4 * np.sin(np.pi * share))
        for down in range(deep):
            tone = 4 if down == 0 else 3 if share < 0.6 else 2
            pixels[row + down, left + i] = (*STEEL[tone - (down == deep - 1)], 255)
        if i % 2:
            pixels[row + deep, left + i] = (*STEEL[2], 255)
    for x in (left, left + long - 2):
        row = top + round(slope * (x - left) / long)
        for down in range(-3, 5):
            pixels[row + down, x:x + 2] = [(*GRIP[2 if down < 1 else 1], 255), (*GRIP[0], 255)]


def iron_wedge(pixels, x, foot, tall):
    """Driven in at `foot`: a thick head the mallet has blunted, lit on its left, narrower the lower it goes."""
    for up in range(tall):
        half = up / (tall - 1) * 2.2
        left, right = round(x + 2 - half), round(x + 2 + half) + 1
        for column in range(left, right):
            tone = 3 if column == left else 0 if column == right - 1 and right - left > 2 else 2
            pixels[foot - 1 - up, column] = (*STEEL[tone], 255)
    pixels[foot - tall, x:x + 5] = [(*STEEL[tone], 255) for tone in (3, 4, 4, 3, 2)]
