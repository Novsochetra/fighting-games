"""What the openings of the gallery under the Gallery Roofs show: the room behind its door, with the evening in
the next one, and the shrine where somebody has lit a candle again."""
import numpy as np

from bm_kit_matter import noise, ramp
from bm_scene_roofs_courses import COLD, SUNLIT
from bm_scene_roofs_lamplight import glow
from bm_scene_roofs_roots import COLD_ROOT, root

FLOWERS = ramp('#a04512', '#e07614', '#fca621', '#ffd257')
WAX = ramp('#8a775c', '#d9c08a', '#fbeec4')


def tones(out, box, tone, colours=COLD):
    left, top, right, bottom = box
    area = out[top:bottom, left:right]
    area[..., :3] = colours[np.clip(np.round(tone), 0, len(colours) - 1).astype(int)]
    area[..., 3] = 255


def jointed(size, base, seed, course=7):
    """A wall in the shade: how light it is, its joints a step darker."""
    wide, tall = size
    y, x = np.mgrid[0:tall, 0:wide]
    joint = (y % course == course - 1) | ((x + (y // course) * 11 + seed) % 19 == 0)

    return base + noise((wide, tall), (9, 6), seed) * 0.45 - joint * 0.9


def way_on(out, box, under=20):
    """A door in the shade, and past it a room with a door of its own: the evening stands in that one and
    lies along the step before it. A root has come down before it. What is above `under` the roof hides."""
    left, top, right, bottom = box
    wide, tall = right - left, bottom - top - under
    y, x = np.mgrid[0:tall, 0:wide]
    face = 3.0 - (x > wide - 6) * 0.8 + (x == 1) * 2 - ((x == 0) | (x == wide - 1)) * 3
    face = face + (np.abs(y - 5) < 1) * 1.4 - (np.abs(y - 7) < 1) * 1.6 + noise((wide, tall), (9, 5), 3) * 0.4
    tones(out, (left, top + under, right, bottom), face)

    room = (left + 9, top + under + 9, right - 9, bottom)
    across, high = room[2] - room[0], room[3] - room[1]
    y, x = np.mgrid[0:high, 0:across]
    floor = high - 8
    wall = jointed((across, high), 2.1, 6) + np.clip(1 - np.abs(x - 24) / 18, 0, 1) * 1.2 - (y < 3) - (x < 3) * 1.2
    step = 3.4 - (y - floor) * 0.35 + (y == floor) * 1.4 - ((x + 4) % 15 == 0) * 1.6 - (y == high - 1) * 2
    tones(out, room, np.where(y < floor, wall, step))

    beyond(out, (room[0] + 14, room[1] + 5, room[0] + 33, room[1] + floor))
    # the low sun through it lies on the step's edge, and a little of it down its face
    lying = out[room[1]:room[3], room[0]:room[2], :3]
    lying[floor, 15:39] = SUNLIT[3]
    lying[floor + 1, 17:35] = SUNLIT[1]
    crossing(out, [(left + 13, top + under + 4), (left + 17, top + under + 20), (left + 14, bottom - 14), (left + 23, bottom + 1)])


# the court past the next door in the haze of the evening: the sky, the crown of one tree, its trunk
COURT = dict(a='#f0cd84', b='#e0c486', c='#c3bb88', L='#dfba5d', M='#a3a063', D='#5d8a7a', T='#446a80', t='#c4a971', f='#41767c')
SEEN = (
    'bbLLMMDDMMDDb', 'bLLMMMDDDMMDD', 'LLMMDMMDDDDDD', 'bLMDDDTDDDDDb', 'aabDDbtTDDbba', 'aaaabbtTbaaaa', 'aaaaaabtTaaaa',
    'aaaaaabtTaaaa', 'aaaaaaabtTaaa', 'aaaaaaaatTaaa', 'bbaaaaaatTaab', 'cbbaaaaatTabb', 'cccbaaaatTbbM', 'McccbbbbtTbMD',
    'DMcMccbctTTDD', 'DDMDDMDfTTfDD',
)


def beyond(out, box):
    """The next door, its frame pale on the left, and a court in the evening behind it."""
    left, top, right, bottom = box
    wide, tall = right - left, bottom - top
    y, x = np.mgrid[0:tall, 0:wide]
    frame = np.where(x < 3, 4.6, np.where(y < 3, 4.0, 3.2)) - ((x == 0) | (x == wide - 1) | (y == 0)) * 2.4
    tones(out, box, frame)
    inks = {name: ramp(colour)[0] for name, colour in COURT.items()}
    for row, line in enumerate(SEEN[:tall - 3]):
        for column, name in enumerate(line):
            out[top + 3 + row, left + 3 + column, :3] = inks[name]

    # what comes past the jamb is on its inner edge
    out[top + 3:bottom, right - 3, :3] = SUNLIT[1]


def crossing(out, points):
    """A root in front, with its own line of shade along the right."""
    pixels = np.zeros_like(out)
    root(pixels, points, (4, 1.6), COLD_ROOT, 0.7, 31)
    there = pixels[..., 3] > 0
    beside = np.pad(there, ((0, 0), (1, 0)))[:, :-1] & ~there
    out[beside, :3] = COLD[0]
    out[there] = pixels[there]


# the pedestal's three plain steps from its top down: [half as wide, how many rows, how light]
STEPS = ((9, 4, 4.4), (7, 6, 3.4), (12, 5, 3.9))
# the candle's wick over the shrine's foot, and how far it lights the inside of it
WICK, GLOW = 21, 23


def shrine(out, box):
    """A small shrine in the wall, seen from the front: two square posts under a moulded lintel, and in its
    shade the plinth of what once stood here, with a stub of candle that burns again and marigolds."""
    left, top, right, bottom = box
    wide, tall = right - left, bottom - top
    y, x = np.mgrid[0:tall, 0:wide]
    aside = np.minimum(x, wide - 1 - x)
    face = jointed((wide, tall), 2.2, 14, 8) - np.clip(1 - (y - 9) / 8, 0, 1) * 1.2
    # what is inside lies deep in the shade, so the candle has it all to itself
    face = np.where(aside >= 8, face - 1.1, face)
    face = np.where((aside < 11) & (aside >= 8), np.where(x < wide / 2, 0.4, 2.6), face)

    post = aside < 8
    capped = (y < 13) | (y >= tall - 5)
    turned = 3.6 + (aside == 2) * -1.1 + (x == 0) * 1.4 - (x > wide - 3) * 1.3 - ((x > 5) & (x < 8)) * 0.8
    turned = turned + capped * 0.7 - ((y == 13) | (y == tall - 6)) * 2.2 + noise((wide, tall), (5, 4), 7) * 0.5
    face = np.where(post, turned, face)

    lintel = np.array((5.4, 4.4, 3.2, 3.4, 3.2, 1.0, 4.2, 2.6, 0.6))[np.minimum(y, 8)] + noise((wide, tall), (8, 3), 11) * 0.7
    face = np.where((y < 9) & (aside > 0), lintel - (x > wide * 0.72) * 0.6, face)
    tones(out, box, face)

    middle, row = (left + right) // 2, bottom
    for half, rows, light in reversed(STEPS):
        row -= rows
        across = np.arange(-half, half + 1)
        for down in range(rows):
            level = light - (across + half) / (2 * half) * 1.9 + (down == 0) * 1.5 - (down == rows - 1) * 1.1
            out[row + down, middle - half:middle + half + 1, :3] = COLD[np.clip(level.round(), 0, 7).astype(int)]

        out[row:row + rows, middle + half + 1, :3] = COLD[0]

    inside = out[top + 9:bottom, left + 8:right - 8]
    glow(inside, (middle - left - 8, bottom - WICK - top - 9), GLOW, 11)
    offered(out, middle, row)


def offered(out, middle, head):
    for row in range(1, 6):
        out[head - row, middle - 1:middle + 2, :3] = WAX[[2, 1, 0]] if row < 5 else WAX[[1, 2, 1]]

    for across, row, tone in ((-7, 1, 1), (-6, 2, 3), (-5, 1, 2), (-4, 1, 0), (4, 1, 2), (5, 2, 3), (6, 1, 1), (7, 1, 2), (8, 0, 1), (8, -1, 2), (7, -2, 1)):
        out[head - row, middle + across, :3] = FLOWERS[tone]
