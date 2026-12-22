"""The raiders' loot on the old jetty, all of it a fisher's: two long bottle traps of split cane lying one on the other,
their mouths opposite ways, and a net thrown down in folds, its floats on it; and the same trodden flat. Seen flat from
the side, light from the upper left, as weathered as the trap that dries under the boards."""
import numpy as np

from pd_back_water_fields import tones
from pd_zone_canal_jetty_hung import ROPE
from pd_zone_canal_things import curve, drawn

INK = tones('231d18')[0]
CANE = tones('33291e', '54432d', '7c6541', 'a1875a', 'c2aa78')
NET = tones('2b2f2b', '444a42', '5f6455', '7f8370', 'a3a48e')
FLOAT = tones('6b4230', 'a8694a', 'cf9570')
SIZE, FOOT = (48, 30), 30
# half its height along a trap, from its mouth's hoop over the throat and the belly to where its tail is tied
GIRTH = [(0, 1), (0.05, 0.96), (0.15, 0.66), (0.4, 0.84), (0.62, 0.72), (0.86, 0.3), (0.92, 0.14), (1, 0.4)]


def bottle_trap(pixels, mouth, tail, half):
    """Its middle runs from `mouth` to `tail` (column, row); the canes run along it, a hoop round them here and there."""
    (x, y), (end, low) = mouth, tail
    way, reach = (1 if end > x else -1), abs(end - x)
    shares, girths = zip(*GIRTH)
    for step in range(reach + 1):
        share = step / reach
        middle = round(y + (low - y) * share)
        tall = max(1, round(np.interp(share, shares, girths) * half))
        hoop = step < 2 or (step % 6 == 4 and share < 0.84)
        for down in range(-tall, tall + 1):
            light = 2.3 - down / half * 1.4
            gap = (down + 9) % 2 == 0 and share < 0.84
            tone = light + 0.8 if hoop else light - gap * (2.2 if (step + down * 2) % 5 < 2 else 1.1)
            colour = INK if down == tall else CANE[int(np.clip(round(tone), 0, 4))]
            pixels[middle + down, x + way * step] = (*colour, 255)

    knot = round(reach * 0.92)
    row = round(y + (low - y) * 0.92)
    pixels[row - 1:row + 2, x + way * knot] = (*ROPE[1], 255)
    pixels[row - 1, x + way * knot] = (*ROPE[2], 255)


def thrown_net(pixels, left, right, tall):
    """A heap of net: folds falling every way from its top, its mesh in them, the head rope and its floats over it."""
    middle, half = (left + right) / 2 - 1, (right - left) / 2 + 1
    for x in range(left, right + 1):
        across = (x - middle) / half
        top = FOOT - round(tall * np.sqrt(max(0, 1 - across**2)) ** 0.8 + 0.8 * np.sin(x * 1.7)) - 1
        for y in range(top, FOOT):
            turn = np.arctan2(y - FOOT + tall + 4, (x - middle) * 1.2)
            fold = np.sin(turn * 8 + 0.6 * np.sin(y * 0.9))
            light = 2.5 + fold * 1.2 - across * 0.6 - (y - top) / tall * 0.8 - 0.7 * ((x + y) % 2)
            tone = 3 if y == top and across < 0.4 else int(np.clip(round(light), 0, 4))
            pixels[y, x] = (*(NET[0] if y == FOOT - 1 else NET[tone]), 255)

    rope = curve([(left + 1, FOOT - 4), (left + 5, FOOT - tall + 3), (right - 4, FOOT - tall + 4), (right, FOOT - 3)])
    for step, (x, y) in enumerate(rope):
        pixels[y, x] = (*ROPE[2 if x < middle else 1], 255)
        pixels[y + 1, x, :3] = pixels[y + 1, x, :3] // 2
        if step % 6 == 2:
            floated(pixels, x, y)


def floated(pixels, x, y):
    pixels[y - 1:y + 1, x:x + 2] = (*FLOAT[1], 255)
    pixels[y - 1, x] = (*FLOAT[2], 255)
    pixels[y, x + 1] = (*FLOAT[0], 255)


def catch():
    pixels = drawn(*SIZE)
    thrown_net(pixels, 27, 46, 12)
    bottle_trap(pixels, (39, 13), (9, 17), 5)
    bottle_trap(pixels, (2, 23), (33, 25), 6)

    return pixels


# canes sprung out of the broken traps: where each starts and ends, and its tone
SPRUNG = [((9, 25), (21, 19), 3), ((9, 27), (24, 25), 2), ((8, 24), (16, 17), 2), ((4, 28), (27, 28), 1), ((13, 29), (31, 26), 3),
          ((20, 29), (26, 22), 2)]


def trodden():
    """One trap's mouth is left whole, its canes sprung; the net is kicked out flat."""
    pixels = drawn(*SIZE)
    thrown_net(pixels, 24, 46, 6)
    for start, end, tone in SPRUNG:
        for step, (x, y) in enumerate(curve([start, end])):
            pixels[y, x] = (*CANE[tone if step % 5 else tone - 1], 255)
            if y + 1 < FOOT and not pixels[y + 1, x, 3]:
                pixels[y + 1, x] = (*INK, 255)

    whole = drawn(*SIZE)
    bottle_trap(whole, (2, 23), (33, 25), 6)
    torn = np.array([8, 7, 9, 6, 10, 8, 11, 7, 9, 12, 8, 10, 7, 9, 8])
    for row, reach in enumerate(torn, FOOT - len(torn)):
        kept = whole[row, :reach, 3] > 0
        pixels[row, :reach][kept] = whole[row, :reach][kept]

    return pixels
