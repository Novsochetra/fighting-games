"""What the raiders of the camp have carried off, to break, whole and burst: on their stage the farmers' seed rice in
baskets with a sleeping mat rolled up behind, and on the boats' landing two sacks beside a basket, as the sacks on the
road dike are three. Four more frames of the mission's breakables after the first eighteen: run it again after
`pd_zone_cave_rack.py` and whatever else writes the ones before them.

    ~/flux3-env/bin/python pd_zone_fields_loads.py
"""
import numpy as np
from PIL import Image

from pd_art import GAME
from pd_kit_matter import noise, ramp
from pd_zone_fields_props import outlined
from pd_zone_fields_sackpile import bleached, spilt
from pd_zone_fields_sacks import packed, sack
from pd_zone_fields_tools import INK, blank, line, picture
from pd_zone_fields_wicker import basket

SHEET = GAME / 'sprites/lake/pd-breakables.png'
FRAME, TALL, FIRST = 48, 30, 18
SEED = ramp('#6d5128', '#96733a', '#bd9850', '#dcbc70', '#f0dc9c')
RICE = ramp('#a49474', '#c3b48c', '#dccfa8', '#eee6cc', '#f8f3e0')
MAT = ramp('#453d2b', '#6c6242', '#94895a', '#b9ae77', '#d8cf9a')
CORD = ((150, 118, 74), (92, 70, 46))
SHADED = (98, 76, 48)
INDIGO = (0.66, 0.68, 0.72)


def unlined(pixels):
    """The basket's own ink goes to its cane in shade: one brown line is laid round the whole load."""
    pixels[(pixels[..., :3] == INK).all(-1) & (pixels[..., 3] > 0), :3] = SHADED

    return pixels


def laid(out, art, left, foot):
    height, width = art.shape[:2]
    room = out[foot - height:foot, left:left + width]
    room[:] = np.where(art[..., 3:] > 0, art, room)

    return out


def heap(out, spot, colours, seed):
    """Grain heaped over a rim: its middle and foot row, half its width, how high; lit from the left."""
    middle, foot, half, high = spot
    grain = noise((64, 32), (2, 2), seed)
    for x in range(middle - half, middle + half + 1):
        crown = high * (1 - abs((x - middle) / (half + 0.5)) ** 1.8) + grain[0, x] * 0.5
        for row in range(round(foot - max(1, crown)), foot):
            down = (row - foot + crown) / max(1, crown)
            tone = 3.7 - down * 1.4 - (x > middle) * 0.8 + grain[row % 32, x] * 0.9
            out[row, x] = (*colours[int(np.clip(round(tone), 0, 4))].astype(int), 255)

    return out


def rolled_mat(out, foot_x, foot, tall, lean):
    """A reed mat rolled up and stood on end: its reeds run round it, its loose edge comes down it, two
    cords hold it, and its upper end is a little frayed."""
    for step in range(tall):
        row, left = foot - 1 - step, round(foot_x + lean * step / tall)
        for i in range(9):
            if step > tall - 2 - (i * 5 + 2) % 3:
                continue
            tone = (2.7, 3.8, 3.4, 2.9, 2.4, 2.0, 1.6, 1.0, 0.5)[i] + (0.5 if step % 3 == 0 else -0.2)
            tone += (i == 5) * 0.9 - (i == 6) * 1.4 - (step < 12) * 0.9
            out[row, left + i] = (*MAT[int(np.clip(round(tone), 0, 4))].astype(int), 255)
        if step in (5, 6, 15, 16):
            out[row, left:left + 9] = (*CORD[step % 2 == 1], 255)

    return out


def lidded(out, middle, foot):
    """A low basket with its lid on: the lid a finger wider, its rim bound, a loop to lift it by."""
    laid(out, unlined(basket(20, 10, 0.14, 21)), middle - 10, foot)
    for row in range(4):
        half = (8, 10, 11, 11)[row]
        for x in range(middle - half, middle + half):
            tone = (3.6, 3.1, 2.7, 1.2)[row] - (x - middle + half) / half * 0.9 + ((x + row * 2) % 4 == 0) * 0.6
            out[foot - 13 + row, x] = (*SEED[int(np.clip(round(tone), 0, 4))].astype(int), 255)
    out[foot - 15, middle - 1:middle + 2] = out[foot - 14, middle - 2] = out[foot - 14, middle + 2] = (*CORD[0], 255)

    return out


def seed_store():
    out = lidded(rolled_mat(blank(FRAME, TALL), 18, 29, 24, 3), 34, 29)
    heap(out, (12, 18, 8, 4), SEED, 741)
    laid(out, unlined(basket(19, 13, 0.2, 22, 0.3)), 3, 29)

    return outlined(out)


def seed_spilt():
    """The tall one on its side with its seed run out, the mat down and half unrolled, the tray against it."""
    out = blank(FRAME, TALL)
    laid(out, unlined(np.rot90(basket(12, 14, 0.2, 22, 0.3)).copy()), 3, 29)
    heap(out, (21, 29, 9, 6), SEED, 742)
    for x in (31, 34, 43):
        out[28, x] = (*SEED[3].astype(int), 255)
    for x in range(29, 46):
        for row, tone in ((26, 3.4), (27, 2.1), (28, 1.0)):
            out[row, x] = (*MAT[int(np.clip(round(tone + (x % 3 == 0) * 0.7), 0, 4))].astype(int), 255)
    for x in range(38, 46):
        for row in range(22, 26):
            tone = 3.6 - (row - 22) * 0.8 - (x % 3 == 0) * 0.6
            out[row, x] = (*MAT[int(np.clip(round(tone), 0, 4))].astype(int), 255)
    out[22:29, 41] = (*CORD[1], 255)

    return outlined(out)


# the landing's two sacks: left, breadth, height, tilt and tied end; their foot and seed (an odd one is dyed blue)
SACKS = (((2, 25, 11, 0, 1), 29, 713), ((5, 20, 10, -1, -1), 19, 717))
SLUMPED = (((3, 23, 9, 0, -1), 29, 713),)


def sacks_of(pile):
    out = blank(FRAME, TALL)
    for spec, foot, seed in pile:
        sack(out, spec, foot, seed)

    out = bleached(out)
    dyed = (out[..., 2].astype(int) > out[..., 0]) & (out[..., 3] > 0)
    out[dyed, :3] = (out[dyed, :3] * INDIGO).astype(np.uint8)

    return out


def rice_store():
    out = packed(sacks_of(SACKS))
    heap(out, (36, 16, 7, 4), RICE, 743)
    laid(out, unlined(basket(17, 14, 0.22, 23, 0.2)), 28, 29)

    return outlined(out)


def rice_spilt():
    out = spilt(sacks_of(SLUMPED))
    laid(out, unlined(np.rot90(basket(11, 13, 0.2, 23, 0.2), -1).copy()), 32, 29)
    line(out, (20, 28), (31, 28), RICE[1].astype(int))

    return outlined(out)


def frames():
    return [picture(made()) for made in (seed_store, seed_spilt, rice_store, rice_spilt)]


if __name__ == '__main__':
    sheet = Image.open(SHEET).convert('RGBA')
    done = Image.new('RGBA', (max(sheet.width, (FIRST + 4) * FRAME), TALL))
    done.paste(sheet, (0, 0))
    for i, frame in enumerate(frames()):
        done.paste(frame, ((FIRST + i) * FRAME, 0))
    done.save(SHEET, optimize=True)
    print(SHEET.name, done.size)
