"""The strip that passes before the fighters at the Outer Wall, close and low: the old one, kept as a picture, without what
stood before the painted stones. It is one picture for the whole zone, so it is always built out of the numbers of both ends.

    ~/flux3-env/bin/python pk_wall_painted_front.py
"""
import pk_wall_left_front as left
import pk_wall_right_front as right
from pk_wall_painted_cut import lay_on
from pk_wall_painted_old import old, saved
from pk_wall_painted_pieces import plant

# the trestle and the boards that stood before the painted ground, and the yellow grass by the breach: first column, past the
# last, past the last row
CLEAR = ((800, 1110, 312), (1240, 1290, 312), (1424, 1500, 234))


def main():
    front = old('wall-front')
    for first, past, foot in (*left.CLEAR, *CLEAR, *right.CLEAR):
        front[:foot, first:past] = 0
    for name, mirrored, column, foot in (*left.PLANTS, *right.PLANTS):
        piece = plant(name, mirrored)
        lay_on(front, piece, column, foot - len(piece))
    saved('front-open', front, '')


if __name__ == '__main__':
    main()
