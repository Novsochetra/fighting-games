"""The parts of the quarrymen's wares no painting has flat from the side: their rack of old bamboo, a long saw with
a grip at either end, a splitter's iron wedge, a carrying basket and a heap of charcoal."""
import numpy as np

from pd_zone_cut_wood import ROPE, pole

CANE = [(40, 30, 22), (70, 54, 34), (102, 82, 50), (134, 110, 68), (164, 140, 92), (190, 168, 118)]
STEEL = [(40, 38, 44), (70, 70, 76), (108, 112, 114), (152, 158, 156), (198, 202, 194)]
GRIP = [(52, 32, 22), (92, 58, 36), (134, 90, 56)]
COAL = [(18, 14, 18), (34, 28, 34), (58, 50, 58), (92, 86, 96)]
WICKER = [(46, 32, 22), (82, 58, 36), (120, 88, 52), (156, 120, 74), (184, 150, 98)]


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


def basket(pixels, box):
    """Of split bamboo: a rolled rim, bands of weave aslant, two pixels wide, in three tones, narrower at its foot."""
    left, top, wide, tall = box
    for down in range(tall):
        inset = round(down / tall * 3)
        for x in range(left + inset, left + wide - inset):
            side = (x - left) / wide
            woven = ((x + down) // 2) % 3
            tone = 3.3 - side * 1.5 - woven * 0.65 - down / tall * 0.6
            if down < 2:
                tone = 4 - down * 2 - side
            pixels[top + down, x] = (*WICKER[int(np.clip(round(tone), 0, 4))], 255)


def coals(pixels, span, foot, high, seed):
    """A heap of charcoal over columns `span`: broken sticks of it, no two laid alike, the topmost last, each with
    a cold light on its upper left."""
    left, right = span
    rng = np.random.default_rng(seed)
    middle, half = (left + right) / 2, (right - left) / 2
    lumps = [(rng.uniform(-1, 1), rng.uniform(0, 1)) for _ in range(round(half * high * 0.62))]
    for across, share in sorted(lumps, key=lambda lump: lump[1]):
        up = round(share * high * (1 - across ** 2))
        x, wide, tall = round(middle + across * (half - 2)) - 1, int(rng.integers(2, 6)), int(rng.integers(2, 4))
        lump = pixels[foot - up - tall:foot - up, max(x, left):min(x + wide, right)]
        lump[:] = (*COAL[1], 255)
        lump[-1] = (*COAL[0], 255)
        lump[:, -1:] = (*COAL[0], 255)
        lump[0, :max(wide - 2, 1)] = (*COAL[3 if rng.random() < 0.4 else 2], 255)

    return pixels
