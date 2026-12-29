"""What breaks for a prize: a jar, a crate and a basket, and the strapped box the rations come in, each whole and
broken, cut out of one painting (chatgpt/break-things); the user's Pixelize makes the pixels, in one set of colours.
The sacks stay as they are in the sheet.

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python pb_break_things.py
"""
from PIL import Image

from pb_art import GAME, MISSION, cleared
from pb_one_sheet import pixelized
from pb_painted_parts import boxes

SHEET = GAME / 'sprites/lake/pb-breakables.png'
FRAME, SACKS = (48, 30), (6, 7)
COLOURS = 24
# as they lie in the painting, row by row: the frame in the sheet and how wide in the game
WHOLE = [(2, 26), (4, 28), (0, 23), (8, 24)]
BROKEN = [(3, 33), (5, 32), (1, 30), (9, 30)]


def parts():
    painted = cleared(Image.open(MISSION / 'chatgpt/break-things.png'))
    found = boxes(painted)
    rows = [sorted(box for box in found if (box[3] > painted.height * 0.6) == low) for low in (False, True)]
    assert [len(row) for row in rows] == [4, 4], rows

    named = [(frame, wide, painted.crop(box)) for (frame, wide), box in zip([*WHOLE, *BROKEN], [*rows[0], *rows[1]])]

    return [(frame, (piece, (wide, round(wide * piece.height / piece.width)))) for frame, wide, piece in named]


def build():
    wide, tall = FRAME
    old = Image.open(SHEET).convert('RGBA')
    sheet = Image.new('RGBA', (wide * 10, tall))
    for frame in SACKS:
        sheet.paste(old.crop((frame * wide, 0, (frame + 1) * wide, tall)), (frame * wide, 0))

    named = parts()
    for (frame, _), piece in zip(named, pixelized('break-things', [part for _, part in named], COLOURS)):
        piece = piece.crop(piece.getbbox())
        sheet.paste(piece, (frame * wide + (wide - piece.width) // 2, tall - piece.height))
        print(frame, piece.size)

    sheet.save(SHEET)


if __name__ == '__main__':
    build()
