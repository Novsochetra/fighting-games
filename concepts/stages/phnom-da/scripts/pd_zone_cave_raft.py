"""The loot in the Cave's sump: a small roped crate, dull in the arch's shade, on a raft of lashed bamboo run aground
against the arch's foot, a cold edge on the side the crack's day comes from. Two more frames at the end of the
mission's breakables, whole and broken; run it after `pd_zone_cave_rack.py`, which writes the ones before them.

    ~/flux3-env/bin/python pd_zone_cave_raft.py
"""
import numpy as np
from PIL import Image

from pd_art import graded, painting, pieces
from pd_hill_kit import fewer_colours, picture_of, rgba
from pd_kit_matter import noise
from pd_zone_cave_jars import CLOTH, COOL, FRAME, TALL
from pd_zone_cave_rack import CANE, SHEET, outlined

FIRST = 16
FOOT = 29
# the painting so wide that its crate is 25 pixels across
CRATE_WIDTH = 113
DULL = dict(multiply=(0.86, 0.88, 1.0), saturation=0.7)
# the raft's two long canes, (first column, last column, top row), and the butts of those that lie across them
CANES = [(5, 41, 22), (3, 39, 25)]
BUTTS = [(8, 26), (17, 27), (24, 26), (34, 27)]
LASHED = [8, 27, 37]


def raft():
    pixels = np.zeros((TALL, FRAME, 4))
    grain = noise((FRAME, 8), (5, 8), 681)[0]
    for x, y in BUTTS:
        for row, line in enumerate(('.121.', '13421', '12321', '.110.')):
            for column, tone in enumerate(line):
                if tone != '.' and y + row < FOOT:
                    pixels[y + row, x + column - 2] = (*CANE[int(tone)], 255)
    for i, (first, last, top) in enumerate(CANES):
        for x in range(first, last + 1):
            knot = (x + i * 5) % 11
            for row, tone in enumerate((4, 3, 1)):
                level = tone + (knot == 3) - (knot == 4) * 2 - (grain[x] > 0.55)
                pixels[top + row, x] = (*CANE[int(np.clip(level, 0, 4))], 255)
    for x in LASHED:
        for row in range(6):
            for column, tone in ((0, 2), (1, 1)):
                pixels[CANES[0][2] + row, x + column + row // 3] = (*CLOTH[tone - (row % 3 == 2)], 255)

    return pixels


def dull(number):
    return rgba(graded(pieces(painting('breakables-crates-r2', CRATE_WIDTH))[number], **DULL)).astype(float)


def edged(pixels):
    """The day off the sump's water on what turns to it: the right edges of the crate and the canes' upper one."""
    solid = pixels[..., 3] > 0
    right = solid & ~np.roll(solid, -2, 1)
    right[:, -2:] = False
    share = np.where(right, 0.34, 0)[..., None] * (np.arange(TALL)[:, None, None] > 3)
    pixels[..., :3] = pixels[..., :3] * (1 - share) + COOL * share

    return pixels


def laid(pixels, piece, left, foot):
    top = foot - len(piece)
    window = pixels[top:foot, left : left + piece.shape[1]]
    seen = piece[..., 3] > 0
    window[seen] = piece[seen]

    return pixels


def whole():
    crate = dull(0)
    out = laid(edged(raft()), edged(np.pad(crate, ((TALL - len(crate), 0), (0, 4), (0, 0))))[TALL - len(crate) :, :-4], 11, 23)

    return fewer_colours(picture_of(outlined(out)), 20)


def broken():
    """Three of its boards left standing, one bowl of the temple's bronze upside down beside them."""
    boards = dull(1)
    keep = np.array([9, 10, 8, 12, 12, 11, 13, 13, 6, 5, 5, 7, 4, 4, 10, 11, 9, 9, 10, 3, 3, 5, 4, 3, 3])[: boards.shape[1]]
    boards[np.arange(len(boards))[:, None] < len(boards) - keep[None]] = 0
    out = laid(raft(), boards, 7, 23)

    return fewer_colours(picture_of(outlined(edged(laid(out, dull(4)[:, 2:-3], 22, 23)))), 20)


if __name__ == '__main__':
    sheet = Image.open(SHEET).convert('RGBA')
    out = Image.new('RGBA', (max(sheet.width, (FIRST + 2) * FRAME), TALL))
    out.paste(sheet, (0, 0))
    for i, picture in enumerate((whole(), broken())):
        out.paste(picture, ((FIRST + i) * FRAME, 0))
    out.save(SHEET, optimize=True)
    print(SHEET.name, out.size)
