"""What lies along the low fields: the stakes that hold a bank, lilies on the water, and the ducks lit
up for the water nearest the eye."""
import numpy as np
from PIL import Image

from pd_art import BACKDROPS, graded
from pd_dress_water_bamboo import BAMBOO
from pd_kit_matter import paint, ramp
from pd_zone_fields_tools import blank, picture

PEWTER = (196, 200, 188)

LILY = ramp('#21301f', '#33502c', '#4c6f36', '#6c8f42', '#93ad55', '#bccb7c')


RATTAN = ((168, 140, 92), (112, 88, 58), (58, 46, 34))


def stake(out, left, top, wet, lean=0):
    """One bamboo stake from `top` down into the water, `lean` pixels off its foot at the top; below `wet`
    it is dark with the flood's silt."""
    height = out.shape[0]
    for row in range(top, height):
        at = left + round(lean * (1 - (row - top) / (height - top)))
        shades = 'ihmsi' if (row - top) % 11 != 8 else 'issdi'
        for i, letter in enumerate(shades):
            colour = np.array(BAMBOO[letter], float)
            if row >= wet:
                colour = colour * 0.55 + np.array((40, 34, 26)) * 0.3
            if 0 <= at + i < out.shape[1]:
                out[row, at + i] = (*colour.round().astype(int), 255)
        if row == top:
            out[row, at + 1:at + 4] = (*BAMBOO['h'], 255)
            out[row, at + 4] = 0
        if row == wet:
            out[row, at:at + 5] = (52, 44, 32, 255)

    return out


def lashed(out, left, row, lean_at, turns=3):
    """Rattan wound round one stake and no wider than it: each turn a slant, lit on its left."""
    at = left + lean_at
    for i in range(turns):
        for across in range(5):
            down = row + i * 2 + (across > 2)
            out[down, at + across] = (*RATTAN[2 if across in (0, 4) else (0 if across < 3 else 1)], 255)

    return out


def stake_spots(width, height, seed, band_row, wet):
    """Each stake's left column, top row and the row its wet foot starts at."""
    random = np.random.default_rng(seed)
    spots, x = [], 1
    while x < width - 6:
        spots.append((x, int(random.integers(0, band_row - 3)), height - int(random.integers(*wet))))
        x += int(random.choice((7, 8, 10, 11)))

    return spots


LEANS = (3, -1, -4, 2, -2, 4)


def stakes(width, height, seed, band_row=10, wet=(32, 37)):
    """Bamboo stakes driven into the paddy to hold a washed-out bank, of every height, each pushed over
    its own way, their lower third dark and wet; rattan wound round one or two where they split."""
    out = blank(width, height)
    spots = stake_spots(width, height, seed, band_row, wet)
    for i, (left, top, wet_row) in enumerate(spots):
        lean = LEANS[i % len(LEANS)]
        stake(out, left, top, wet_row, lean)
        if i % 2 == 0:
            row = top + 7 + i * 3
            lashed(out, left, row, round(lean * (1 - (row - top) / (height - top))))

    return picture(out)


def stake_rings(width, height, seed, band_row=10, wet=(32, 37)):
    """Four frames of the rings round the stakes' feet, on the line of the water they stand in; laid
    as the flood's floats, so they rise with it. The line is the picture's last row."""
    frames = []
    for beat in range(4):
        out = blank(width + 8, 2)
        for left, _, _ in stake_spots(width, height, seed, band_row, wet):
            reach = 3 + beat % 2 + (left + beat) % 3 // 2
            for x in range(left + 2 - reach, left + 7 + reach):
                if not left <= x - 4 < left + 5 and 0 <= x + 4 < out.shape[1]:
                    out[1, x + 4] = (*PEWTER, 210 - abs(x - left - 2) * 18)
            out[0, left + 4:left + 9] = (*PEWTER, 120)
        frames.append(picture(out))

    return frames


def lilies(width, seed):
    """Leaves of water lilies seen edge on, flat on the water, and one white bud."""
    random = np.random.default_rng(seed)
    tones = np.full((12, width), np.nan)
    x = 2
    while x < width - 10:
        wide = int(random.integers(8, 15))
        for column in range(wide):
            edge = min(column, wide - 1 - column)
            tones[10, x + column] = 3.4 + (edge > 1) * 0.8 - column / wide * 1.4
            if edge > 1:
                tones[9, x + column] = 4.8 - column / wide * 1.6
        x += wide + int(random.integers(1, 7))
    out = paint(tones, LILY)
    middle = width // 2
    for y, row in enumerate(('.wo.', 'wwwo', 'wwow', '.gg.', '.g..', '.g..')):
        for i, letter in enumerate(row):
            if letter != '.':
                out[3 + y, middle + i] = (*{'w': (244, 240, 220), 'o': (222, 196, 190), 'g': (76, 111, 54)}[letter], 255)

    return picture(out)


def in_sight(name, multiply):
    """The ducks are as brown as the flood they swim on: lit up for the water nearest the eye."""
    frames = [Image.open(BACKDROPS / f'dress/{name}-{i}.png').convert('RGBA') for i in range(4)]
    out = []
    for frame in frames:
        lit, plain = np.asarray(graded(frame, multiply, 1.1)).copy(), np.asarray(frame)
        dark = plain[..., :3].max(-1) < 60
        lit[dark] = plain[dark]
        out.append(picture(lit))

    return {f'fields-{name}-{i}': frame for i, frame in enumerate(out)}


def softened(name, dark=(44, 54, 34)):
    """A float of water weeds in the fields' olive: no ink round it, less blue in it."""
    pixels = np.asarray(graded(Image.open(BACKDROPS / f'dress/{name}.png').convert('RGBA'), (1.06, 1.0, 0.8), 0.8)).copy()
    pixels[(pixels[..., 3] > 0) & (pixels[..., :3].max(-1) < 52), :3] = dark

    return picture(pixels)
