"""The villagers' small oil lamp, a flame standing, leaning with the wind and sinking: `pk_hall_painted_steps.py` begins with it, and the
game shows only what that makes. A thing a hand can carry is a few pixels here, and a halving leaves mush of it, so it is drawn pixel by
pixel, as other scripts draw their smallest things with `drawn_with`.

    ~/flux3-env/bin/python pk_shared_flames.py
"""
from pk_shared_lib import set_on
from pk_sheet import ROOT, clear, picture_of
from pk_wall_painted_save import written

LAMPS = ROOT / 'concepts/stages/preah-khan-kampong-svay/build/rework/old/wall'
INKS = {'k': '23282e', 'y': 'ffe68c', 'o': 'ffa53c', 'e': 'd8561c', 'd': '3a2620', 'r': 'b05c34', 'h': 'd88a4c', 'R': '74392a'}
LAMP = (
    '...........', '...........', '...........', '.krddddrhk.', '.kRrrrrrhk.', '..kRrrrhk..', '...kRrrk...',
    '..kRrrrhk..', '..kkkkkkk..',
)
# two broad and three high, its foot over the wick: the row and the column of that
FLAMES, WICK = (('.y.', 'yo.', 'oe.'), ('y..', 'yo.', 'oe.'), ('...', 'yy.', 'oe.')), (2, 5)


def drawn_with(rows, inks):
    out = clear(len(rows), len(rows[0]))
    for y, row in enumerate(rows):
        for x, letter in enumerate(row):
            if letter != '.':
                out[y, x] = [*bytes.fromhex(inks[letter]), 255]

    return out


def lit(flame):
    row, column = WICK

    return set_on(drawn_with(LAMP, INKS), drawn_with(flame, INKS), column - 1, row - 2)


if __name__ == '__main__':
    for beat, flame in enumerate(FLAMES):
        written(picture_of(lit(flame)), LAMPS / f'oil-lamp-{beat}.png')
