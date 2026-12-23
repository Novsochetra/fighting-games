"""Packs a sheet's pieces tighter than rows of falling height do. Always the lowest gap is filled, by the piece that
leaves least of it over. How much each piece is favoured is changed a little from try to try, and what makes a smaller
sheet is kept. The clear pixel round a piece is shared with its neighbours."""
import random

# how often he starts again, how many sheets are tried from each start, and of how many widths, told from a square's
STARTS, TRIES = 10, 1500
WIDTHS = (0.6, 1.7)


def lowest_gap(line):
    """The lowest stretch of the skyline, a list of `[left, wide, top]`: its place there."""
    return min(range(len(line)), key=lambda at: (line[at][2], line[at][0]))


def raised(line, at):
    """The skyline with a gap nothing fits into filled up to its lower neighbour."""
    beside = [line[place][2] for place in (at - 1, at + 1) if 0 <= place < len(line)]
    line[at][2] = min(beside)
    joined = [line[0]]
    for part in line[1:]:
        if part[2] == joined[-1][2]:
            joined[-1][1] += part[1]
        else:
            joined.append(part)

    return joined


def misfit(size, gap, walls):
    """How badly a piece fits a gap: what it leaves over beside it, and how far its top is from either wall's."""
    step = min(abs(size[1] - wall) for wall in walls) if walls else 0

    return gap - size[0] + min(step, 12) - size[1] / 6


def laid(sizes, wide, most, favour):
    """Every piece's place on a sheet so wide, and how high that comes out; nothing if it comes to `most` or more."""
    line, left, spots = [[0, wide, 0]], set(range(len(sizes))), [None] * len(sizes)
    while left:
        at = lowest_gap(line)
        start, gap, top = line[at]
        if (top + 1) * wide >= most:
            return None

        fits = [place for place in left if sizes[place][0] <= gap]
        if not fits:
            line = raised(line, at)
            continue

        walls = [line[place][2] - top for place in (at - 1, at + 1) if 0 <= place < len(line)]
        best = min(fits, key=lambda place: misfit(sizes[place], gap, walls) - favour[place])
        left.remove(best)
        piece_wide, piece_high = sizes[best]
        # against the higher wall, so the step that stays is the lower one's
        right = 0 < at < len(line) - 1 and line[at + 1][2] > line[at - 1][2] or at == 0 < len(line) - 1
        x = start + gap - piece_wide if right else start
        spots[best] = (x, top)
        rest = [[start, gap - piece_wide, top]] if right else [[start + piece_wide, gap - piece_wide, top]]
        parts = [*rest, [x, piece_wide, top + piece_high]] if right else [[x, piece_wide, top + piece_high], *rest]
        line = [*line[:at], *(part for part in parts if part[1]), *line[at + 1 :]]

    return spots, max(top for _, _, top in line)


def nested(sizes):
    """The places of all pieces on the smallest of many sheets: `(wide, high, places)`."""
    sizes = [(wide - 1, high - 1) for wide, high in sizes]
    boxes, widest = sum(wide * high for wide, high in sizes), max(wide for wide, _ in sizes)
    chance = random.Random(7)
    best = (boxes * 2, None)
    for _ in range(STARTS):
        most, wide, favour = boxes * 2, chance.uniform(*WIDTHS) * boxes**0.5, [chance.uniform(0, 12) for _ in sizes]
        for _ in range(TRIES):
            changed = [chance.uniform(0, 24) if chance.random() < 0.08 else one for one in favour]
            across = max(round(wide + chance.choice((0, 0, chance.gauss(0, 12)))), widest)
            found = laid(sizes, across, most + 1, changed)
            if found:
                most, wide, favour = across * found[1], across, changed
                best = min(best, (most, (across + 1, found[1] + 1, found[0])))

    return best[1]


def nest(sheet, pieces, blank):
    """The pieces on one sheet of its own palette, and their places."""
    wide, high, places = nested([piece.size for piece in pieces])
    packed = blank(sheet, (wide, high))
    for piece, place in zip(pieces, places):
        packed.paste(piece, place, piece.convert('RGBA').getchannel('A').point(lambda alpha: 255 if alpha else 0))

    return packed, places
