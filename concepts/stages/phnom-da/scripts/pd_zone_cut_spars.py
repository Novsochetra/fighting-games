"""What years of rain have done to the shear legs' poles: the sky's light on their wet upper sides, their
undersides darker, knots, long checks, moss and mud at their feet; and the lashings that hold them, no two
turns alike, one slack, one end blown loose."""
import numpy as np

from pd_fx_tools import wavy
from pd_zone_cut_stone import LEAF
from pd_zone_cut_wood import DARK, ROPE

WET = np.array((172, 186, 190), float)
MUD = np.array((92, 44, 28), float)
MOSSY = 26


def places(shape, start, end, thick):
    """Of every pixel: how far along a pole it lies, how far across it from its under edge (-1) to its upper
    (1), and whether it is on it."""
    start, along = np.array(start, float), np.array(end, float) - np.array(start, float)
    length = np.hypot(*along)
    along /= length
    up = np.array([-along[1], along[0]])
    up = up if up[1] < 0 else -up
    rows, columns = np.mgrid[0:shape[0], 0:shape[1]] + 0.5
    place = (columns - start[0]) * along[0] + (rows - start[1]) * along[1]
    half = (thick[0] + (thick[1] - thick[0]) * place / length) / 2
    turn = ((columns - start[0]) * up[0] + (rows - start[1]) * up[1]) / half

    return place, turn, (place >= 0) & (place <= length) & (abs(turn) <= 1)


def weather(pixels, spar, seed, knots, checks):
    """A pole `(start, end, thick)` as the rain leaves it, with `knots` at so far along it and `checks` as
    `(from, to, how far across)`."""
    place, turn, on = places(pixels.shape[:2], *spar)
    lie = wavy((8, 160), 7, 8, seed)[0][np.clip(place, 0, 159).astype(int)]
    colour = pixels[..., :3]
    shiny = on & (turn > 0.38) & (turn < 0.86) & (lie > -0.25)
    colour[shiny] += (WET - colour[shiny]) * np.where(lie[shiny] > 0.35, 0.72, 0.4)[:, None]
    colour[on & (turn < -0.3)] *= 0.74
    for at in knots:
        away = np.hypot((place - at) / 2.2, (turn - 0.05) / 0.36)
        colour[on & (away < 1.5) & (place > at)] = (140, 120, 92)
        colour[on & (away < 1)] = (62, 46, 36)
    for first, last, across in checks:
        split = on & (place > first) & (place < last) & (abs(turn - across - lie * 0.12) < 0.17)
        colour[split] = DARK
    foot = on & (place < 9 + lie * 3)
    colour[foot] += (MUD - colour[foot]) * 0.55
    clumps = wavy(pixels.shape[:2], 3, 3, seed + 9) + wavy(pixels.shape[:2], 7, 6, seed + 10)
    grown = on & (place / MOSSY + clumps * 0.34 - turn * 0.3 < 0.42)
    tones = np.clip(np.round(1.5 + turn * 1.1 + clumps * 0.9), 0, 3).astype(int)
    colour[grown] = np.array(LEAF, float)[tones[grown]]

    return pixels


def bound_head(pixels, left, right, top, turns, lean=1):
    """Turns of wet rope round a joint, each with a thickness and a slant of its own, `turns` as
    `(row, thick, slant)`; the last slack enough to show the wood between."""
    for i, (row, thick, slant) in enumerate(turns):
        for x in range(left, right):
            share = (x - left) / max(right - left - 1, 1)
            sag = round(slant * lean * share + (1.6 * 4 * share * (1 - share) if i == len(turns) - 1 else 0))
            strand = (x + row) % 4 == 0
            tone = (3 if 0.12 < share < 0.5 else 2 if share < 0.8 else 1) - strand
            for down in range(thick + 1):
                y = top + row + sag + down
                if 0 <= y < pixels.shape[0] and 0 <= x < pixels.shape[1] and pixels[y, x, 3]:
                    colour = DARK if down == thick else ROPE[max(tone - down, 0)]
                    pixels[y, x, :3] = np.array(colour) * (1, 0.96, 0.9)

    return pixels


def loose_end(pixels, x, row, long, blown):
    """The tail of a lashing, frayed at its tip, streaming to the right as the storm has it."""
    for down in range(long):
        share = down / long
        column = x + round(blown * share ** 0.7)
        pixels[row + down, column] = (*ROPE[2 if down % 3 else 1], 255)
        if share > 0.75:
            pixels[row + down, column + 1 + down % 2] = (*ROPE[1], 255)

    return pixels
