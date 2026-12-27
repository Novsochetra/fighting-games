"""A whole stone of the plain wall a few columns or rows shorter or longer, so that the joint beside it stays thin: whole painted
columns inside it are left out, or stand there and back once more. Its worn ends and corners are never touched."""
import numpy as np

from pk_wall_painted_cut import LUMA, solid

# so much at each end of a stone is its own corner, and so many lines at the most go at one place
CORNER, AT_ONE = 5, 9
# what a pixel counts where the outline would jump, one of a hole or a crack that would be there twice, and one of any mark that
# would grow longer, beside one whose tone changes
OUTLINE, HOLE, HOLE_LIGHT, MARK = 4, 30, 50, 2
# so much at either end of a line is the stone's own light and dark edge
EDGE = 4


def apart(piece, one, other):
    """How ill two lines go side by side, as pixels."""
    here, there = piece[one], piece[other]
    outline = solid(here) != solid(there)

    return OUTLINE * outline.sum() + (np.abs(here - there).max(-1) > 1).sum()


def marks(piece, lines):
    """What is not of the stone's own plain tone in these lines."""
    light = piece[..., :3] @ LUMA
    own, part, on = np.median(light[solid(piece)]), light[lines][:, EDGE:-EDGE], solid(piece)[lines][:, EDGE:-EDGE]

    return MARK * (on & (np.abs(part - own) > 1)).sum() + HOLE * (on & (part < HOLE_LIGHT)).sum()


def corner_of(lines):
    """Less of a corner on a stone so small that it has no more."""
    return min(CORNER, lines // 2)


def without(piece, many):
    """So many lines left out where those that then meet are most alike."""
    if many > AT_ONE:
        return without(without(piece, many // 2), many - many // 2)
    corner = corner_of(len(piece) - many)
    firsts = range(corner, len(piece) - corner - many + 1)
    first = min(firsts, key=lambda line: apart(piece, line - 1, line + many))

    return np.delete(piece, slice(first, first + many), 0)


def with_again(piece, many):
    """So many lines there and back once more, where the stone is plainest."""
    if many > AT_ONE:
        return with_again(with_again(piece, many // 2), many - many // 2)
    back, corner = many // 2, corner_of(len(piece) - many // 2 - 1)
    lasts = range(corner + back, len(piece) - corner)
    last = min(lasts, key=lambda line: marks(piece, slice(line - back, line + 1))
               + sum(apart(piece, step, step + 1) for step in range(line - back, line)))
    lines = [*range(last + 1), *([last] * (many % 2)), *range(last - 1, last - back - 1, -1), *range(last - back + 1, len(piece))]

    return piece[lines]


def changed(piece, by):
    return piece if not by else with_again(piece, by) if by > 0 else without(piece, -by)


def fitted(piece, wider=0, higher=0):
    return changed(changed(piece, higher).swapaxes(0, 1), wider).swapaxes(0, 1)
