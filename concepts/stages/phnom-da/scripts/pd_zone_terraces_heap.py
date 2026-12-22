"""Things of the hill's own put right for the Brick Terraces. The raiders' tarped loot heap on the sunk
court: its ropes tied again, a mallet left on it, and its cloth and stones a wet olive grey,
darker than the raiders' khaki and lighter than a dark cloak. The loose brickwork: in the wall's own red, its joints
no blacker than the wall's. The gecko: a soft olive line round it."""
import numpy as np
from PIL import Image

from pd_art import home
from pd_kit_matter import ramp
from pd_kit_terrace import BRICK
from pd_rides_hoist import HEMP
from pd_zone_terraces_dressing import band
from pd_zone_terraces_openings import broken, rests
from pd_zone_terraces_wall import GROUND, Wall
from pd_zone_terraces_weather import moss, stains

# the rope over the heap, from its shoulder round under its belly, `(x, row)`; and where its end is made fast
OVER = ((12, 13), (17, 20), (24, 25), (32, 26), (38, 22), (41, 15))
UNDER = ((3, 34), (12, 38), (22, 39), (33, 37), (43, 33))


WET_OLIVE = ramp('#2e2d26', '#444337', '#5b5b4b', '#72725e', '#898a72', '#a3a38a')
GECKO = ramp('#3c4228', '#5c6440', '#838a62', '#aab08a')


def onto(pixels, mine, colours, low, high):
    """The pixels in `mine` onto a ramp, each at its own lightness between `low` and `high`."""
    light = pixels[..., :3].astype(float) @ np.array([0.3, 0.59, 0.11])
    steps = np.clip(np.round((light - low) / (high - low) * (len(colours) - 1)), 0, len(colours) - 1).astype(int)
    pixels[mine, :3] = colours[steps[mine]]


def is_solid(pixels):
    return pixels[..., 3] == 255


def brickwork(name):
    """A loose piece of brick in the wall's own colours; its grass and its shade stay."""
    pixels = np.asarray(Image.open(home(f'dress/{name}.png')).convert('RGBA')).copy()
    red, green, blue = (pixels[..., i].astype(int) for i in range(3))
    dark = (red + green + blue < 150) & (green <= red + 4)
    onto(pixels, is_solid(pixels) & ((red > green * 1.3 + 4) | dark), BRICK[1:6], 34, 112)

    return Image.fromarray(pixels)


def gecko(frame):
    pixels = np.asarray(Image.open(home(f'dress/gecko-{frame}.png')).convert('RGBA')).copy()
    onto(pixels, is_solid(pixels), GECKO, 10, 150)

    return Image.fromarray(pixels)


def untied(pixels):
    """The old ropes gone: each of their pixels takes the colour beside it that is not rope."""
    rope = (pixels[..., 0].astype(int) > pixels[..., 1].astype(int) + 35) & (pixels[..., 3] > 0)
    out = pixels.copy()
    for row, x in zip(*np.nonzero(rope)):
        for step in (-1, 1, -2, 2):
            if 0 <= x + step < pixels.shape[1] and not rope[row, x + step] and pixels[row, x + step, 3]:
                out[row, x] = pixels[row, x + step]
                break

    return out


def tie(pixels, points):
    """A rope two pixels thick through `points`, lit on its left."""
    for (left, top), (right, foot) in zip(points, points[1:]):
        steps = max(abs(right - left), abs(foot - top))
        for step in range(steps + 1):
            x = round(left + (right - left) * step / steps)
            row = round(top + (foot - top) * step / steps)
            if pixels[row, x, 3] and pixels[row, x + 1, 3]:
                pixels[row, x, :3], pixels[row, x + 1, :3] = HEMP[3], HEMP[1]


# the tarp's folds on its left, from column 12: how light each is, and how much lower than its first its hem hangs there
FOLDS = (4, 4, 3, 2, 3, 3, 4, 4, 3, 2, 2, 3, 4, 3, 3, 2, 1, 2)
HEM = (0, 0, 0, 0, 1, 1, 1, 1, 1, 2, 2, 2, 2, 2, 1, 1, 1, 1)


def drawn_down(pixels, left=12, top=8, foot=18):
    """The tarp down over its left shoulder in plain folds: the round stone that showed there could be taken for a head."""
    for i, (fold, hang) in enumerate(zip(FOLDS, HEM)):
        for row in range(top, foot + hang + 1):
            low = foot + hang - row
            tone = 0 if low == 0 else 4 if low == 1 else fold - (low < 4) - (row == top and fold > 3)
            pixels[row, left + i, :3] = WET_OLIVE[tone]


def loot_heap():
    """Two ropes round it, each slack where it hangs and hidden where the tarp folds over it, a mallet left
    leaning on its foot."""
    pixels = untied(np.asarray(Image.open(home('dress/hide-loot.png')).convert('RGBA')))
    onto(pixels, is_solid(pixels), WET_OLIVE, 24, 158)
    drawn_down(pixels)
    tie(pixels, OVER)
    tie(pixels, UNDER)
    mallet(pixels)

    return Image.fromarray(pixels)


# the butt of its handle, up against the sacks, and the middle of its head on the ground
MALLET = ((21, 21), (33, 40))
OAK = ramp('#3a271a', '#6e4a2c', '#a0713f', '#c99a5e')


def mallet(pixels):
    """A mason's beetle stood on its head: a thick block bound with hemp, its long handle leaning back."""
    (butt, top), (x, row) = MALLET
    for step in range(row - top):
        column = round(butt + (x - butt) * step / (row - top))
        pixels[top + step, column - 1:column + 3, :3] = OAK[[0, 3, 2, 0]]
    for down in range(-5, 5):
        for across in range(-7, 8):
            edge = down in (-5, 4) or across in (-7, 7)
            if edge and down in (-5, 4) and across in (-7, 7):
                continue
            ink = OAK[0] if edge else HEMP[4 if down < 0 else 2] if across in (-5, 5) else OAK[3 if down < -2 else 2 if down < 2 else 1]
            pixels[row + down + across // 5, x + across] = (*ink.astype(int), 255)


# what stands of the gable, from its left end, on ground that climbs under it: [offset, rise]
GABLE = dict(left=364, wide=42, foot=64, ground=((364, 64), (392, 80)))


def gable():
    """What the frangipani has left of the gable over the first terrace: the wall's own bricks on the paving
    its roots have lifted, gone in steps on the gallery's side and burst on the tree's, a sandstone coping
    left on its highest course."""
    left, foot = GABLE['left'], GABLE['foot']
    wall = Wall(left, left + GABLE['wide'], [(-99, 108)], foot=foot, seed=27)
    line = np.interp(wall.x - left, (0, 5, 10, 16, 22, 30, 36, 39, 42), (67, 74, 83, 92, 101, 105, 104, 97, 88))
    broken(wall, GROUND - wall.row > line, 0.5)
    rests(wall, wall.x < left + GABLE['wide'])
    stains(wall, [(left + 18, 96, 8, 20)])
    moss(wall, [(left + 8, 76, 3, 4), (left + 34, 104, 3, 3)])
    top = GROUND - wall.row[wall.solid & (wall.x > left + 22) & (wall.x < left + 32)].min()
    band(wall, left + 21, left + 33, top + 4, 4, out=1)
    ground = np.interp(wall.x, *zip(*steps(GABLE['ground'])))
    wall.solid &= (GROUND - wall.row > ground) & (GROUND - wall.row <= 107)
    picture = wall.picture()

    return picture.crop((0, picture.height - (107 - foot), picture.width, picture.height))


def steps(ground):
    """Its corners, each climb sheer."""
    out = [ground[0]]
    for at, rise in ground[1:]:
        out += [(at - 0.5, out[-1][1]), (at, rise)]

    return out


HEAP = {
    'loot-heap': loot_heap,
    'gable': gable,
    'finial': lambda: brickwork('terrace-finial-1'),
    'gecko-0': lambda: gecko(0),
    'gecko-1': lambda: gecko(1),
}
