"""The galleries' wall: the painter's own coursed sandstone with its peg holes and stains, his cracked block and his
carved scroll among it. Each stone is fitted at the painter's size and halved after, so no line of it is laid twice.
"""
import numpy as np

from pk_gallery_paving import native
from pk_sheet import clear, cut, halved, regions
from pk_sheet_edges import SIDE_CELLS
from pk_sheet_runs import CELL
from pk_sheet_stones import INK, bared, framed, is_dark, relit, rounded, stones_of, toned
from pk_sheet_wall import Mason, Wall, laid_wall, lay_thin

WIDTH, HALF = 512, CELL // 2
# at the painter's own size, twice the game's; the one joint he slanted
WALL, SLANTED = (10, 24, 216, 134), [(30, 167)]
CRACKED, SCROLL = (94, 229, 175, 258), (210, 229, 302, 258)
# (share of the stones, brightness, tint, its share), from the damp end of a drift to the dusty one
TONES = (
    *[(1.5, 0.88, (84, 100, 96), 0.26), (2.2, 0.93, (112, 112, 98), 0.18), (5.5, 0.99, None, 0)],
    *[(1.8, 1.05, (204, 164, 108), 0.18), (0.9, 0.95, (158, 104, 60), 0.2)],
)
LIT = {'sun': 0.62, 'shade': 0.42, 'top': 0.18}


def nearest(art, width, height):
    """The art at another size near its own, whole rows and columns of it, evenly."""
    rows = np.linspace(0, art.shape[0] - 1, height).round().astype(int)
    columns = np.linspace(0, art.shape[1] - 1, width).round().astype(int)

    return art[rows][:, columns]


def healed(art, kept, random):
    """Some of a stone's square peg holes filled with the rock a little way beside them, or every third stone had one."""
    out = art.copy()
    height, width = art.shape[:2]
    for left, top, right, bottom, count in regions(is_dark(art)):
        inside = left > 5 and right < width - 5 and top > 4 and bottom < height - 4
        if not inside or count < 20 or random.random() < kept:
            continue
        across = 14 if right + 16 < width else -14
        spot = np.s_[top - 1:bottom + 1, left - 1:right + 1]
        out[spot] = art[top - 1:bottom + 1, left - 1 + across:right + 1 + across]

    return out


class Carver(Mason):
    """A mason who works from the stones at the painter's own size, twice the game's: the planner sees them halved.
    `whole` ones are already the size they are laid at."""

    fine, whole = {}, {}

    def finished(self, stone, size, place=(0, 0)):
        _, brightness, tint, share = self.tone_at(*place)
        width, height = size
        if id(stone) in self.whole:
            art = nearest(self.whole[id(stone)], width, height)
        else:
            art = halved(nearest(healed(self.fine[id(stone)], self.pits, self.random), width * 2, height * 2))
        lit = relit(bared(art), **self.lit)

        return rounded(toned(lit, brightness * self.random.uniform(0.95, 1.05), tint, share), steps=(2, 1))


def mason(stones, seed, whole=(), carved=(), **more):
    """`stones`, `whole` and `carved` are at the painter's size; `whole` ones are laid at it, two courses tall."""
    small = [stone[::2, ::2] for stone in stones]
    big = [[stone[:, :44] if stone.shape[1] > 44 else stone, stone] for stone in whole] + [[stone[::2, ::2], None] for stone in carved]
    layer = Carver(small, seed=seed, tones=TONES, lit=LIT, big=[plan for plan, _ in big], **more)
    layer.fine = {id(one): stone for one, stone in zip(small, stones)}
    layer.fine |= {id(plan): stone for (plan, _), stone in zip(big[len(whole):], carved)}
    layer.whole = {id(plan): stone for plan, stone in big[:len(whole)]}
    # the lowest of the painter's stones, for the thin courses
    layer.short = [one for one, stone in zip(small, stones) if len(stone) < 26]

    return layer


def painted_stones():
    return stones_of(native(), WALL, SLANTED)


def gallery_wall(stones):
    """The seamless wall, 512 by 160: whole stones in courses, big ones and patches of thin courses among them."""
    flat = sum(stones, [])
    cracked, scroll = (cut(native(), box) for box in (CRACKED, SCROLL))
    whole = [stones[0][2], stones[1][2], stones[2][0]]
    layer = mason(flat, 6, whole=whole, carved=[cracked, scroll, cracked.copy()], thin=(58, 76, 50), pits=0.4)

    return laid_wall(layer, WIDTH, courses=10)


def low_course(stones, seed, rows=HALF):
    """A thin course of stones on a joint of their own, over the beam of a ceiling."""
    wall = Wall(mason(sum(stones, []), seed, pits=0.2), WIDTH, 1)
    lay_thin(wall, (0, WIDTH - 1), 0, rows - 1)

    return wall.canvas[:rows]


def corner_stone(layer, stone, hand, size, inset):
    """A whole stone at an open side, in a cell of its own: as round as its neighbours, its line all round it. The line
    over it is the joint of the stone above."""
    made = framed(layer.finished(stone, size))[1:1 + CELL]
    cell = clear(CELL, CELL)
    left = inset if hand == 'l' else CELL - inset - made.shape[1]
    cell[:len(made), left:left + made.shape[1]] = made

    return cell


def sides(stones):
    """Eight whole corner stones a hand, long and short in turn, a column in or out of the last."""
    plain = [stones[1][1], stones[2][1], stones[3][2], stones[0][0], stones[2][2], stones[3][0], stones[1][3], stones[2][0]]
    out = {}
    for i, hand in enumerate('lr'):
        layer = mason(plain, 31 + i, pits=0.5)
        order = layer.stones if hand == 'l' else layer.stones[3:] + layer.stones[:3]
        cells = []
        for at in range(SIDE_CELLS):
            inset = int(at % 3 != 1)
            width = min(CELL - 2 - inset, (14, 14, 9, 14)[at % 4])
            cells.append(corner_stone(layer, order[at], hand, (width, CELL - 1), inset))
        out[hand] = np.concatenate(cells)

    return out


def low_corner(stones, hand, seed=43):
    """The end of a ceiling's thin course: one small stone, a column in, its joint under it."""
    layer = mason([stones[2][1]], seed)
    cell = corner_stone(layer, layer.stones[0], hand, (13, HALF - 1), 1)[:HALF]
    inner = np.s_[:, -1] if hand == 'l' else np.s_[:, 0]
    cell[inner] = [*INK, 255]

    return cell
