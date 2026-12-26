"""Scraps of palm leaf torn off by the storm over the old canal, turning over as they go."""
from pd_back_water_kit import picture_of
from pd_zone_canal_things import drawn

LEAF = {'#': (52, 74, 46), '+': (92, 118, 62), 'o': (148, 156, 92)}
LEAVES = [['.......+o', '....#++o.', '..#++#...', '##+#.....'],
          ['.........', '#+++ooo+.', '..###....'],
          ['##.......', '.#+++....', '...#++o..', '......+o.'],
          ['...#.....', '...++....', '....+o...', '....#+...', '.....o...']]


def marked(lines, colours):
    pixels = drawn(max(len(line) for line in lines), len(lines))
    for row, line in enumerate(lines):
        for column, mark in enumerate(line):
            if mark in colours:
                pixels[row, column] = (*colours[mark], 255)

    return picture_of(pixels)


def torn_leaf(frame):
    return marked(LEAVES[frame], LEAF)
