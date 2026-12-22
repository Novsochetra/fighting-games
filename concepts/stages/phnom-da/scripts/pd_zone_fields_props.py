"""Small things of the fields, drawn at the game's pixel with a brown outline, as the rest of the
dressing: a hoe left against its stake, a plain crate roped shut, the beam that caps a post, a fish trap
that leans on the sacks, the boatman's paddle, the watchman's gourd."""
import numpy as np

from pd_dress_water_bamboo import BAMBOO
from pd_dress_water_motion import shadowed
from pd_kit_fields import CLAY
from pd_kit_matter import noise, paint
from pd_zone_fields_tools import blank, line, picture, ringed
from pd_zone_fields_warm import read

EDGE = (58, 44, 34)
WOOD = ((206, 188, 150), (170, 152, 118), (132, 116, 90), (96, 84, 68), (66, 58, 50))
IRON = ((150, 146, 136), (104, 100, 94), (70, 66, 62), (120, 80, 56))
ROPE = ((168, 146, 106), (122, 100, 70))
# how far the fish trap goes to the right for each row up
TIPPED = 0.27
GREY = ((148, 138, 118), (120, 111, 95), (94, 87, 75), (70, 64, 56), (50, 45, 41))


def outlined(pixels):
    return ringed(pixels, EDGE, foot=False)[1:-1, 1:-1]


def hoe():
    """A hoe stood against the stake it is hung from by night: its long worn handle leans on the stake's
    head, tied there, and the broad iron blade rests flat on the dike with clay still on it."""
    out = blank(26, 36)
    for row in range(8, 36):
        out[row, 3:7] = [(*BAMBOO[letter], 255) for letter in 'hmsd']
    for row in (8, 16, 27):
        out[row, 3:7] = [(*BAMBOO[letter], 255) for letter in 'hhms']
        out[row + 1, 3:7] = (*BAMBOO['d'], 255)
    line(out, (4, 2), (19, 31), WOOD[0])
    line(out, (5, 2), (20, 31), WOOD[1])
    line(out, (6, 2), (21, 31), WOOD[3])
    for row, (start, end) in enumerate(((17, 22), (16, 23), (15, 24), (15, 25), (15, 25))):
        out[31 + row, start:end] = (*IRON[1 if row < 3 else 2], 255)
        out[31 + row, start] = (*IRON[0], 255)
    out[34, 17:21] = (*IRON[3], 255)
    out[35, 16:25] = (*CLAY[3].astype(int), 255)
    for x in range(2, 9):
        out[9:12, x] = [(*ROPE[0], 255), (*ROPE[1], 255), (*ROPE[0], 255)]

    return shadowed(picture(outlined(out)))


def crate():
    """Three plain slats a side between two corner posts, a rope tied round it twice."""
    width, height = 26, 19
    out = blank(width, height)
    for top in (1, 7, 13):
        grain = noise((32, 8), (9, 2), top)[:6, :width]
        tones = 2.2 + grain * 0.5 + np.linspace(0.8, -0.6, width)[None]
        tones[0] += 1.0
        tones[-1] -= 1.3
        out[top:top + 6] = paint(tones, np.array(WOOD[::-1], float))
    for left in (0, width - 4):
        out[:, left:left + 4] = paint(np.full((height, 4), 1.0) + [[0.9, 0.6, 0, -0.6]], np.array(WOOD[::-1], float))
    out[0, :] = (*WOOD[1], 255)
    for x in (9, 16):
        out[:, x] = (*ROPE[1], 255)
        out[::3, x] = (*ROPE[0], 255)

    return shadowed(picture(outlined(out)))


def beam():
    """The timber that caps the shored post: one squared beam gone grey, its top worn pale, checks
    along its grain, its sawn right end lighter with the rings in it, two turns of rope round it."""
    width, height = 44, 9
    grain = noise((64, 16), (14, 2), 81)[:height, :width] * 0.9 + noise((64, 16), (5, 1), 82)[:height, :width] * 0.4
    tones = 2.5 + grain + np.array([1.5, 0.9, 0.2, 0, 0, -0.2, -0.4, -0.9, -1.4])[:, None]
    for left, right, row in ((6, 19, 4), (22, 35, 3), (27, 38, 6)):
        tones[row, left:right] = 0.4
    out = paint(tones, np.array(GREY[::-1], float))
    ends = np.array([1, 0, 0, 2, 1, 0, 1, 3, 2])
    for row in range(height):
        out[row, : ends[row]] = 0
    out[1:8, 40:44] = (*GREY[1], 255)
    out[2:7, 41:43] = (*GREY[0], 255)
    out[4, 41:43] = (*GREY[3], 255)
    for x in (11, 33):
        for row in range(height):
            out[row, x:x + 2] = (*ROPE[(row + x) % 2], 255)

    return picture(outlined(np.pad(out, ((1, 1), (1, 1), (0, 0)))))


def leaning_trap():
    """The dressing's fish trap, tipped to the right against what stands beside it."""
    art = read('fish-trap')
    solid = art[..., 3] > 200
    trap = np.where(solid[..., None], art, 0)[np.flatnonzero(solid.any(1))]
    reach = round(len(trap) * TIPPED)
    out = blank(trap.shape[1] + reach, len(trap))
    for row, cells in enumerate(trap):
        shift = round((len(trap) - 1 - row) * TIPPED)
        out[row, shift:shift + len(cells)] = cells
    out = out[:, np.flatnonzero(out[..., 3].any(0))]

    return shadowed(picture(out))


def paddle():
    """The boatman's paddle stood blade up against the levee's pillar."""
    out = blank(15, 32)
    for row in range(1, 32):
        middle = round(3 + 8 * row / 31)
        half = (0, 1, 1, 2, 2, 2, 2, 2, 2, 1, 1, 0)[row - 1] if row < 13 else 0
        out[row, middle - half:middle + half + 2] = (*WOOD[1], 255)
        out[row, middle - half] = (*WOOD[0], 255)
        out[row, middle + half + 1] = (*WOOD[3], 255)
        if 2 < row < 10:
            out[row, middle] = (*WOOD[2], 255)

    return shadowed(picture(outlined(out)))


GOURD = {'k': (44, 32, 24), 'c': (168, 126, 76), 'l': (202, 164, 106), 's': (120, 86, 54), 'w': (230, 204, 152), 'r': ROPE[0], 'd': ROPE[1]}
CALABASH = (
    '.....kkk.....', '.....kddk....', '....kkrdkk...', '...kllccsk...', '...klwccssk..', '...klcccssk..', '....kccssk...',
    '....krdrdkk..', '...kllccsskd.', '..kllccccsskr', '.kllwccccssskd', '.klwccccccssk', '.klcccccccssk', '.klcccccccssk', '..kcccccsssk.',
    '...kkssssskk.', '.....kkkkk...',
)


def gourd():
    """The watchman's water gourd, stood on the boards: two round bellies, a stopper, a cord at its waist."""
    out = blank(14, len(CALABASH))
    for y, row in enumerate(CALABASH):
        for x, letter in enumerate(row):
            if letter != '.':
                out[y, x] = (*GOURD[letter], 255)

    return picture(out)


def prop_pieces():
    return {'fields-hoe': hoe(), 'fields-crate': crate(), 'fields-beam': beam(), 'fields-trap-lean': leaning_trap(),
            'fields-paddle': paddle(), 'fields-gourd': gourd()}
