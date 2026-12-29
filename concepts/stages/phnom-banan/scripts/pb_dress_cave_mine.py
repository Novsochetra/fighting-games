"""The diggers' works, drawn: rails and sleepers, torch stakes, a pick and a stack of planks. All flat side view.
"""

from pb_dress_cave_draw import IRON, TIMBER, bar, block, dot, line, pole
from pb_dress_cave_flame import lit
from pb_dress_cave_tools import canvas, moving, outlined, still


def rails(width):
    out = canvas(width, 7)
    for x in range(3, width - 4, 11):
        block(out, (x, 3, x + 6, 7), TIMBER, x)
    bar(out, (0, 0, width, 1), IRON[4])
    bar(out, (0, 1, width, 2), IRON[2])
    bar(out, (0, 2, width, 3), IRON[0])
    for x in range(5, width - 3, 11):
        dot(out, x, 1, IRON[4])

    return out


def torch_stake():
    out = canvas(9, 26)
    pole(out, (3, 6), (3, 25), TIMBER, 3, 0)
    bar(out, (2, 4, 7, 8), IRON[2])
    bar(out, (2, 4, 7, 5), IRON[4])
    frames, spots = lit(out, [(4, 3)], 'torch')

    return frames, spots


def pick():
    out = canvas(16, 24)
    pole(out, (3, 23), (10, 3), TIMBER, 2, 0)
    for start, end in (((2, 6), (7, 1)), ((7, 1), (12, 2)), ((12, 2), (15, 7))):
        line(out, start, end, IRON[3])
        line(out, (start[0], start[1] + 1), (end[0], end[1] + 1), IRON[1])
    dot(out, 8, 1, IRON[4])

    return outlined(out)


def plank_stack():
    out = canvas(36, 13)
    for index, (left, right) in enumerate(((0, 34), (2, 36), (1, 30), (5, 33))):
        block(out, (left, 9 - index * 3, right, 12 - index * 3 + 1), TIMBER, index + 2)

    return outlined(out)


def mine_pieces():
    out = {f'dp-rail-{width}': still(rails(width), sink=1) for width in (32, 64, 96)}
    frames, spots = torch_stake()
    out |= {
        'dp-torch-stake': moving(frames, 6, lit=spots, sink=1),
        'dp-pick': still(pick(), sink=1),
        'dp-plank-stack': still(plank_stack(), sink=1),
    }

    return out
