"""Whole stones out of a painted wall: found by its own courses and joints, given an exact size by repeating
or dropping lines of their middle, and lit from the right, as the mission's sun is.
"""
import numpy as np

from pk_sheet import LINE, clear, cut, light, regions, solid

# the mission's sun and its shade, which no zone's grade changes much
SUN = np.array([244.0, 176.0, 96.0])
SHADE = np.array([44.0, 66.0, 74.0])
INK = np.array([22.0, 24.0, 32.0])


def between(flags, least):
    """The runs of False between runs of True, at least so long."""
    edges = [-1, *np.flatnonzero(flags), len(flags)]

    return [(low + 1, high) for low, high in zip(edges, edges[1:]) if high - low - 1 >= least]


def is_dark(values):
    return ~solid(values) | (light(values) < LINE)


def stones_of(values, box, joints=(), share=0.75):
    """Each stone of a painted wall, course by course, without the lines round it. `joints` names columns
    the painter slanted too much to be found."""
    wall = cut(values, box)
    dark = is_dark(wall)
    courses = []
    for top, bottom in between(dark.mean(1) > 0.6, 7):
        upright = dark[top + 2:bottom - 2].mean(0) >= share
        upright[[x - box[0] for y, x in joints if top <= y - box[1] < bottom]] = True
        courses.append([wall[top:bottom, low:high] for low, high in between(upright, 6)])

    return courses


def bared(stone):
    """A stone with its corners' background and its own ink filled as shade, so it can lie on any mortar."""
    out = stone.copy()
    out[~solid(out)] = [*INK, 255]

    return out


def grain_moved(line, by, margin):
    """A line of rock with its speckle shifted along, its dark pixels (a crack, a joint) kept where they are."""
    out = line.copy()
    inner = np.arange(margin, len(line) - margin)
    rock = inner[~is_dark(line[inner])]
    if len(rock) > 2:
        out[rock] = line[np.roll(rock, by % len(rock))]

    return out


def spread(values, size, axis, margin=3):
    """The stone at an exact size along an axis. To grow, its plainest middle lines come again with their grain
    shifted, so nothing streaks; to shrink, its plainest go."""
    lines = values if axis == 0 else values.transpose(1, 0, 2)
    more = size - len(lines)
    # a stone shrunk to a cobble has to give up nearly all of its middle
    margin = min(margin, size // 2)
    inner = np.arange(margin, len(lines) - margin)
    lined = is_dark(lines).mean(1)
    unlike = np.abs(np.diff(light(lines), axis=0, append=light(lines)[-1:])).mean(1)
    plain = sorted(inner, key=lambda at: lined[at] * 400 + unlike[at])
    order = [plain[i % len(plain)] for i in range(abs(more))]
    out = []
    for at, line in enumerate(lines):
        if more >= 0 or at not in order:
            out.append(line)
        if more > 0:
            out += [grain_moved(line, 5 + 4 * turn, margin) for turn in range(order.count(at))]
    out = np.array(out)

    return out if axis == 0 else out.transpose(1, 0, 2)


def sized(stone, width, height):
    return spread(spread(stone, height, 0), width, 1)


def mixed(values, mask, colour, share):
    out = values.copy()
    out[mask, :3] += (colour - out[mask, :3]) * share

    return out


def edges_in(rock):
    """How many pixels each one lies in from the stone's own left, right and lower edge."""
    height, width = rock.shape
    across, down = np.arange(width)[None], np.arange(height)[:, None]
    some_row, some_column = rock.any(1), rock.any(0)
    first = np.where(some_row, rock.argmax(1), width)[:, None]
    last = np.where(some_row, width - 1 - rock[:, ::-1].argmax(1), -1)[:, None]
    foot = np.where(some_column, height - 1 - rock[::-1].argmax(0), -1)[None]

    return across - first, last - across, foot - down


def relit(stone, sun=0.42, shade=0.42, top=0.0, shade_ink=SHADE, sun_ink=SUN):
    """The stone lit from the right: a warm line down its right, dusty teal down its left and under it. `top`
    calms the painter's bright upper rim toward the stone's own middle tone."""
    rock = ~is_dark(stone)
    left, right, foot = edges_in(rock)
    out = stone.copy()
    if top:
        tone = np.median(stone[rock][:, :3], axis=0)
        bright = rock & (light(stone) > tone @ [0.299, 0.587, 0.114] + 26)
        out = mixed(out, bright, tone, top)

    out = mixed(out, rock & (right == 0) & (foot > 2), sun_ink, sun)
    out = mixed(out, rock & (right == 1) & (foot > 3), sun_ink, sun * 0.4)
    for reach, share in ((0, shade), (1, shade * 0.5)):
        out = mixed(out, rock & (left == reach), shade_ink, share)
        out = mixed(out, rock & (foot == reach) & (left > reach), shade_ink, share)

    return out


def toned(stone, brightness=1.0, tint=None, share=0.0):
    out = stone.copy()
    out[..., :3] = np.clip(out[..., :3] * brightness, 0, 255)

    return out if tint is None else mixed(out, ~is_dark(stone), np.array(tint, float), share)


def rounded(stone, corners='tl tr bl br', steps=(3, 1, 1)):
    """The named corners taken off, clear, so the stone ends round."""
    out = stone.copy()
    for corner in corners.split():
        for i, count in enumerate(steps):
            y = i if corner[0] == 't' else len(out) - 1 - i
            across = slice(0, count) if corner[1] == 'l' else slice(out.shape[1] - count, None)
            out[y, across] = 0

    return out


def framed(stone, ink=INK):
    """The stone with a line drawn round it, one pixel out, so its own size is kept inside the line."""
    height, width = stone.shape[:2]
    out = clear(height + 2, width + 2)
    out[1:-1, 1:-1] = stone
    paint = solid(out)
    near = np.zeros_like(paint)
    for down, across in ((0, 1), (0, -1), (1, 0), (-1, 0)):
        near |= np.roll(paint, (down, across), (0, 1))
    out[near & ~paint] = [*ink, 255]

    return out


def mended(stone, kept, random):
    """Some of a stone's small dark holes filled with the rock beside them: two holes a side make a face."""
    out = stone.copy()
    dark = is_dark(stone)
    dark[:2] = dark[-2:] = dark[:, :2] = dark[:, -2:] = False
    for left, top, right, bottom, count in regions(dark):
        is_hole = count <= 9 and left > 2 and right < stone.shape[1] - 2 and top > 2 and bottom < len(stone) - 1
        if is_hole and random.random() > kept:
            rock = [tuple(at) for at in np.argwhere(~is_dark(stone)) if abs(at[0] - top) <= 3 and abs(at[1] - left) <= 5]
            for y, x in zip(*np.nonzero(dark[top:bottom, left:right])):
                out[top + y, left + x] = stone[rock[int(random.integers(len(rock)))]]

    return out


def grained(stone, least=9):
    """The rock's grain calmed: a pixel lighter or darker than all four beside it takes the colour of one of them.
    Every other pixel only, so a chequer becomes one tone and not its opposite."""
    out = stone.copy()
    tone, dark = light(stone), is_dark(stone)
    for y in range(1, stone.shape[0] - 1):
        for x in range(1 + y % 2, stone.shape[1] - 1, 2):
            around = [(y - 1, x), (y + 1, x), (y, x - 1), (y, x + 1)]
            unlike = [tone[y, x] - tone[at] for at in around]
            alone = min(unlike) > least or max(unlike) < -least
            if alone and not dark[y, x] and not any(dark[at] for at in around):
                out[y, x] = stone[around[(x + y // 2) % 4]]

    return out
