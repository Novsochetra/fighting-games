"""What the masons of the terraces left on their work: raw bricks drying two courses high, the double mould they were
struck in stood on them with one brick still in it, and two baskets of lime with the paddle in one. Two more frames at
the end of the mission's breakables, whole and broken; run it again after `pd_zone_cut_wares.py`, which writes the ones
before them.

    ~/flux3-env/bin/python pd_zone_terraces_lime.py
"""
import numpy as np
from PIL import Image

from pd_art import GAME
from pd_hill_kit import picture_of
from pd_kit_matter import noise, ramp
from pd_zone_cut_wares_kit import FLOOR, FRAME, TALL, edged, empty, put

SHEET, FIRST = GAME / 'sprites/lake/pd-breakables.png', 32
RAW = ramp('#5b3a2c', '#7d5340', '#9c6d54', '#b7886a', '#cda483')
WOOD = ramp('#3a2718', '#5c4026', '#856036', '#ad844e', '#d0ab6e')
CANE = ramp('#3d2b18', '#5f4526', '#87673a', '#ae8b54', '#cfb079')
LIME = ramp('#8b8a80', '#b0afa2', '#cfcdbd', '#e6e3d3', '#f3efe0')


def laid(pixels, box, colours, seed, base=2.6):
    """One brick or board flat from the side: its top edge lit, its foot and right end dark."""
    left, top, wide, tall = box
    grain = noise((64, 32), (5, 3), seed)[:tall, :wide] * 0.5
    tones = np.full((tall, wide), base) + grain
    tones[0], tones[-1] = base + 1.3, base - 1.2
    tones[:, -1] -= 0.8
    steps = np.clip(np.round(tones), 0, 4).astype(int)
    pixels[top:top + tall, left:left + wide, :3], pixels[top:top + tall, left:left + wide, 3] = colours[steps], 255


def bricks(pixels, left):
    """Raw ones drying with air between them, the upper course half a brick over the lower."""
    for i, (over, course, long) in enumerate(((0, 0, 9), (10, 0, 9), (0, 1, 4), (5, 1, 9), (15, 1, 4))):
        laid(pixels, (left + over, FLOOR - (course + 1) * 5, long, 5), RAW, 71 + i)


def mould(filled=True):
    """Two cells side by side, a grip at each end, the clay it struck last still in one of them."""
    pixels = empty()
    left, top = 12, 8
    laid(pixels, (left, top, 19, 2), WOOD, 81, 3)
    laid(pixels, (left, top + 7, 19, 2), WOOD, 82, 2.2)
    for x in (left, left + 9, left + 17):
        laid(pixels, (x, top, 2, 9), WOOD, 83 + x, 2.8)
    for x in (left - 2, left + 19):
        laid(pixels, (x, top + 3, 2, 3), WOOD, 90 + x, 3)
    if filled:
        laid(pixels, (left + 2, top + 2, 7, 5), RAW, 88, 2.2)

    return picture_of(pixels)


def basket(pixels, box, seed):
    """Split cane, wider at its lip than at its foot, white where lime has run over."""
    left, top, wide, tall = box
    random = np.random.default_rng(seed)
    runs = {int(x): int(random.integers(2, tall - 1)) for x in random.integers(left + 1, left + wide - 1, 3)}
    for row in range(tall):
        inset = round(row / tall * 2.4)
        for x in range(left + inset, left + wide - inset):
            weave = (x + (row // 2) * 2) % 4 < 2
            tone = 2.2 + weave * 1.1 - (x - left) / wide * 1.8 + (row < 2) * 0.9 - (row == tall - 1)
            ink = LIME[2 if (x - left) / wide < 0.6 else 1] if row < runs.get(x, 0) else CANE[int(np.clip(round(tone), 0, 4))]
            pixels[top + row, x] = (*ink, 255)


def heap(pixels, left, right, foot, tall, seed):
    """Slaked lime, lit from the upper left, in soft lumps."""
    lumps = noise((FRAME, TALL), (5, 4), seed)
    middle, half = (left + right) / 2, (right - left) / 2
    for x in range(left, right):
        across = (x + 0.5 - middle) / half
        rise = round(tall * (1 - abs(across) ** 2.2) + lumps[0, x] * 0.8)
        for up in range(max(rise, 1)):
            tone = 2.6 - across * 1.5 + (up + 1) / tall * 1.1 + lumps[up, x] * 0.7
            pixels[foot - 1 - up, x] = (*LIME[int(np.clip(round(tone), 0, 4))], 255)


def paddle(pixels, x, top, long):
    """The mason's: a round grip, a blade white to the neck."""
    for row in range(long):
        wide = 2 if row < long - 5 else 4
        for step in range(wide):
            tone = 3 - step * 1.4 + (row == 0)
            pixels[top + row, x - (wide > 2) + step + row // 6] = (*(LIME if row > long - 4 else WOOD)[int(np.clip(round(tone), 0, 4))], 255)


def before(pixels, thing):
    """Laid over what is there, with the dark line round it that parts the two."""
    lined = np.asarray(edged(thing.copy())).astype(float)
    seen = lined[:FLOOR, :, 3] == 255
    pixels[:FLOOR][seen] = lined[:FLOOR][seen]


def whole():
    pixels = empty()
    bricks(pixels, 3)
    put(pixels, mould(), 2, FLOOR - 10)
    heap(pixels, 31, 44, FLOOR - 10, 4, 91)
    paddle(pixels, 35, FLOOR - 23, 13)
    basket(pixels, (30, FLOOR - 10, 15, 10), 5)
    small = empty()
    heap(small, 25, 34, FLOOR - 6, 3, 92)
    basket(small, (24, FLOOR - 6, 11, 6), 6)
    before(pixels, small)

    return edged(pixels)


def broken():
    pixels = empty()
    for i, (left, turn) in enumerate(((3, 0), (13, 0), (9, 24))):
        lone = empty()
        laid(lone, (10, 10, 9, 5), RAW, 95 + i)
        put(pixels, picture_of(lone), left, FLOOR - (5 if turn else 0), turn)
    put(pixels, mould(False).crop((8, 0, 25, TALL)), 1, FLOOR - 4, 62)
    heap(pixels, 22, 45, FLOOR, 5, 93)
    tipped = empty()
    basket(tipped, (12, 9, 13, 9), 7)
    put(pixels, picture_of(tipped), 33, FLOOR, -70)
    lone = empty()
    paddle(lone, 20, 6, 13)
    put(pixels, picture_of(lone), 20, FLOOR - 3, 78)

    return edged(pixels)


if __name__ == '__main__':
    sheet = Image.open(SHEET).convert('RGBA')
    frames = (whole(), broken())
    out = Image.new('RGBA', (max(sheet.width, (FIRST + len(frames)) * FRAME), TALL))
    out.paste(sheet, (0, 0))
    for i, frame in enumerate(frames):
        out.paste(frame, ((FIRST + i) * FRAME, 0))
    out.save(SHEET, optimize=True)
    print(SHEET.name, out.size)
