"""The Outer Wall out of ChatGPT's paintings: builds the pictures of its three parts, checks them, saves them to the game and
prints their lines for the dress lists.

    ~/flux3-env/bin/python pk_wall_painted.py                 # all of it
    ~/flux3-env/bin/python pk_wall_painted.py left            # one part, or two: middle, left, right

A part that is not asked for is not even read, but for the middle, which the checks need: it is laid out and not saved. So
whoever works on one end neither writes a picture of the other nor waits for its script to run.

A part is a module with these names: `PICTURES` (what each picture is made of, first drawn first, and its number of colours),
`MAKERS` (the modules those functions are in), `IN_FRONT` (the pictures that hide the ground kit), `MIDDLES` (the pictures
laid by a middle of their own), `IN_GALLERIES` (the pictures the galleries' list lays as well), `MASSES` (what the kit fills
there) and `others()`, which saves what is no such picture: the frames of what moves, a sprite, a far layer.
"""
import sys
from importlib import import_module

from pk_wall_painted_check import bare, lumps
from pk_wall_painted_cut import lay, sheet, solid
from pk_wall_painted_save import cropped, in_colours, line_of, save

PARTS = {'middle': 'pk_wall_painted_middle', 'left': 'pk_wall_left', 'right': 'pk_wall_right'}


def drawn(names, makers):
    on = sheet()
    for name in names:
        piece = next(getattr(maker, name) for maker in makers if hasattr(maker, name))()
        on[solid(piece)] = piece[solid(piece)]

    return on


def built(part, front, seen, saves):
    for name, (makers, colours) in part.PICTURES.items():
        on = drawn(makers, part.MAKERS)
        if name in part.IN_FRONT:
            front[solid(on)] = on[solid(on)]
        piece, column, row = cropped(on, part.MIDDLES.get(name))
        done = save(name, piece, colours) if saves else in_colours(piece, colours)
        lay(seen, done, column, row)
        if saves:
            print(line_of(name, piece, column, row))
        if saves and name in part.IN_GALLERIES:
            print('HALL_END:', line_of(name, piece, column, row, True))


def main(asked=()):
    wanted = [name for name in PARTS if name in (asked or PARTS)]
    if len(wanted) < len(asked):
        raise SystemExit(f'the parts are {", ".join(PARTS)}')

    front, seen, masses = sheet(), sheet(), []
    parts = {name: import_module(PARTS[name]) for name in dict.fromkeys(['middle', *wanted])}
    for name, part in parts.items():
        built(part, front, seen, name in wanted)
        masses += part.MASSES
    bare(front, masses)
    lumps(seen)
    for name in wanted:
        parts[name].others()


if __name__ == '__main__':
    main(sys.argv[1:])
