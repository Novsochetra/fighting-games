"""The small things that fill a ledge: stones, ferns, fallen flowers, goods, kegs, and what hangs
from a branch or a beam (creepers, roots, a frangipani string)."""
import numpy as np
from PIL import Image

from pb_dress_day_tools import bit, canvas, keep, noise, play, small, stand, swayed, trim


def stair_small():
    things = {0: ('dry-grass', 0.62), 1: ('frangipani-fallen', 0.62), 2: ('bamboo-tubes', 0.55),
              3: ('incense-bowl', 0.5), 5: ('oil-jar', 0.6), 7: ('boundary-stone', 0.68),
              8: ('pebbles', 0.62), 9: ('coconut', 0.48), 10: ('leaf-heap', 0.7), 11: ('fern', 0.72)}
    for index, (name, factor) in things.items():
        keep(name, small(bit('tile-stair-dress', index), factor=factor), 'stair', sink=1)
    keep('stone-post', bit('stair-front', 1), 'stair', sink=1)
    keep('fern-boulder', small(bit('stair-front', 5), factor=0.82), 'stair', sink=1)
    grass = bit('stair-front', 3)
    play('tall-grass', [swayed(grass, shift) for shift in (0, 1, 0, -1)], 'stair', 22, sink=1)


def goods():
    things = {0: ('sticky-rice', 0.55), 1: ('coconut-drink', 0.55), 2: ('palm-sugar', 0.55),
              4: ('rice-bowl', 0.62), 6: ('banana-hand', 0.6)}
    for index, (name, factor) in things.items():
        keep(name, small(bit('loot', index), factor=factor), 'stair', sink=1)


def boulder(area, seed):
    """One painted boulder of the rockfall, taken by a rounded rag so that no cut shows."""
    piece = bit('rockfall', 0).crop(area)
    pixels = np.asarray(piece).copy()
    for y in range(piece.height):
        for x in range(piece.width):
            out_x = (x + 0.5) / piece.width * 2 - 1
            out_y = (y + 0.5) / piece.height * 2 - 1
            out_y *= 1 if out_y < 0 else 0.45
            if out_x ** 2 + out_y ** 2 > 0.9 + 0.2 * noise(x // 3, y // 3, seed):
                pixels[y, x] = 0
    base = np.nonzero(pixels[..., 3].any(axis=1))[0][-1]
    pixels[base - 1:base + 1][pixels[base - 1:base + 1, :, 3] > 0] = (38, 30, 40, 255)

    return trim(Image.fromarray(pixels))


def boulders():
    keep('boulder', small(boulder((39, 32, 76, 60), 3), factor=0.95), 'river', sink=2)
    keep('boulder-small', small(boulder((15, 57, 45, 80), 5), factor=0.66), 'river', sink=1)
    keep('boulder-big', boulder((32, 25, 80, 66), 8), 'river', behind=True, sink=3)


def barrel(width, height):
    """A stave keg with two cane hoops, lit from the upper left."""
    out = canvas(width, height)
    tones = ((226, 172, 96), (188, 126, 66), (142, 88, 50), (102, 60, 40), (66, 40, 34))
    ink = (34, 22, 24, 255)
    for y in range(height):
        bulge = 1 if y < 2 or y > height - 3 else 0
        for x in range(bulge, width - bulge):
            tone = tones[min(4, max(0, (x - bulge) * 5 // (width - 2 * bulge)))]
            if (x % 4 == 3) or y in (0, 1):
                tone = tones[3] if x > width // 3 else tones[1]
            if y in (3, 4, height - 5, height - 4):
                tone = (232, 208, 140) if x < width // 3 else (150, 122, 70)
            edge = x in (bulge, width - 1 - bulge) or y in (0, height - 1)
            out.putpixel((x, y), ink if edge else (*tone, 255))

    return out


def kegs():
    keep('keg', barrel(13, 17), 'river', sink=1)
    pile = canvas(40, 30)
    stand(pile, barrel(13, 17), 0)
    stand(pile, barrel(14, 18), 13)
    stand(pile, barrel(13, 16), 27)
    stand(pile, barrel(13, 16), 7, 13)
    keep('keg-stack', pile, 'river', sink=1)
    sacks = small(bit('breakables-crates-r2b', 3), factor=0.55)
    keep('rice-sacks', sacks, 'river', sink=1)


LEAF = (('dl..', 'mml.', '.mmd'), ('..ld', '.lmm', 'dmm.'))


def leaf(out, x, y, side, inks):
    tones = {'d': inks[0], 'm': inks[1], 'l': inks[2]}
    for row, line in enumerate(LEAF[side > 0]):
        for column, mark in enumerate(line):
            if mark != '.':
                out.putpixel((x + column - (0 if side > 0 else 3), y + row), (*tones[mark], 255))


def strand(out, lie, inks):
    """One hanging strand (left, length, shift, seed), bending more the lower it goes: a vine with
    its leaves side by side, or with no leaf colours a root, thick at the top."""
    left, length, shift, seed = lie
    leafy = len(inks) == 3
    for y in range(length):
        bend = round(shift * (y / length) ** 2 * 3 + np.sin(y / 7 + seed) * 1.4)
        x = left + bend
        out.putpixel((x, y), (*inks[0], 255))
        if not leafy and y < length * 0.7:
            out.putpixel((x + 1, y), (*inks[1], 255))
        if not leafy and y % 11 == seed % 11 and y > 4:
            out.putpixel((x - 1, y + 1), (*inks[1], 255))
            out.putpixel((x - 2, y + 2), (*inks[0], 255))
        if leafy and y % 4 == seed % 4 and y > 1:
            leaf(out, x, y, 1 if (y // 4 + seed) % 2 else -1, inks)


def hanging(name, lengths, inks, group):
    frames = []
    for shift in (0, 0.5, 1, 0.5):
        out = canvas(9 * len(lengths) + 10, max(lengths) + 3)
        for i, length in enumerate(lengths):
            strand(out, (7 + i * 9, length, shift, i * 3 + 1), inks)
        frames.append(out)
    play(name, frames, group, 16)


def hangings():
    vine = ((74, 82, 44), (112, 124, 52), (196, 186, 84))
    hanging('creepers', (34, 22, 40), vine, 'stair')
    hanging('creepers-long', (58, 40, 66, 30), vine, 'stair')
    hanging('creepers-short', (16, 24), vine, 'stair')
    root = ((92, 60, 44), (176, 128, 80))
    hanging('roots', (30, 42, 18, 36), root, 'stair')
    hanging('roots-short', (14, 22, 10), root, 'bridge')
    string = bit('stair-front', 2)
    play('frangipani-string', [swayed(string, shift, fixed=0.15, hung=True)
                               for shift in (0, 1, 2, 1)], 'stair', 18)
    leaves = small(bit('stair-front', 0), factor=0.8)
    play('leaf-bough', [swayed(leaves, shift, fixed=0.2, hung=True) for shift in (0, 1, 0, -1)],
         'stair', 24)


def build():
    stair_small()
    goods()
    boulders()
    kegs()
    hangings()
