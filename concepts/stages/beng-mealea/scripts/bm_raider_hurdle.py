"""The Thorn Bearer's hurdle: canes lashed side by side with two ropes, drawn anew for every lean.

A leaning bundle turned or slid from an upright one breaks its canes into a chequer. Here each cane is an
unbroken line, its joints and the ropes square to it, and the light stays in the upper left however it lies.
Aslant, a line one pixel wide is a row of dashes: there it has five broad canes for its six, two light, two of the
middle tone and one dark, two joints on each, and between them lines that take a step whole.
`tilt` is degrees back towards him: 0 upright, 90 flat with his side of it underneath.
"""
import numpy as np

from bm_raider_inks import CLEAR
from bm_raider_thorns import stamped, thorn

# each cane: its width, its height, how far up its first joint is
CANES = ((4, 60, 7), (4, 63, 14), (3, 57, 4), (4, 65, 10), (3, 59, 16), (3, 63, 6))
BROAD = ((4, 60, 18), (4, 64, 34), (4, 58, 12), (4, 65, 26), (5, 61, 40))
STARTS = np.cumsum([0, *(wide for wide, *_ in CANES)])
# how far apart a cane's joints are, and a broad one's
JOINT, JOINT_BROAD = 15, 30
ROPES = (10, 42)
KEY = dict(c='cane', m='cane_mid', s='cane_shade', d='cane_dark')
LIGHTER = dict(c='c', m='c', s='m', d='s')
# the inks across each cane from his side to the thorns': lit from the left, or lying and lit from above
LEFT = ('ccms', 'cmms', 'cmd', 'mmsd', 'msd', 'ssd')
LEFT_BROAD = ('ccmm', 'dccm', 'dmmm', 'dmms', 'dssss')
ABOVE_BROAD = ('ssss', 'dssm', 'dmmm', 'dmcc', 'dmmcc')
# half way over, the light on its way from the one edge to the other
HALF_WAY = ('smmm', 'dmmm', 'dccm', 'dmcc', 'dmmms')
TURNING = 30, 50
# the same six canes lying flat, his side of them underneath
ABOVE = ('dsss', 'dssm', 'dsm', 'dmmm', 'dmc', 'mcc')
# the thorns: how far up the bundle and across it each has its root, and how long it is
SIDE = ((4, 11), (11, 8), (18, 11), (25, 8), (31, 11), (37, 8), (45, 11), (51, 8), (57, 10))
OVER = ((58, 1, 8), (60, 5, 9), (55, 9, 8), (61, 12, 9), (57, 16, 8))
# where the bundle's foot, on his side, is in the grid
PIVOT = 90


class Lie:
    """How the grid's pixels lie to a bundle tilted so far: whole rows or columns, whichever cross the canes."""

    def __init__(self, tilt):
        down, along = np.mgrid[0 : 2 * PIVOT, 0 : 2 * PIVOT]
        self.x, self.y = along - PIVOT, PIVOT - 1 - down
        self.sine, self.cosine = np.sin(np.radians(tilt)), np.cos(np.radians(tilt))
        self.tilt, self.steep = tilt, tilt <= 45
        self.across, self.run = (self.x, self.y) if self.steep else (self.y, self.x)
        self.long, self.short = (self.cosine, self.sine) if self.steep else (self.sine, self.cosine)

    def edge(self, start, beside=0):
        """The first pixel, in each row or column or in the one `beside` it, of what begins `start` across the bundle.
        The canes step together: apart, their steps are a chequer again."""
        return np.floor(start / self.long + 0.5) + np.floor(0.5 - (self.run + beside) * self.short / self.long)

    def over(self, up):
        """How many pixels each lies over a line drawn square across the bundle, `up` from its foot."""
        if self.steep:
            return self.y - np.floor((self.x * self.sine + up) / self.cosine + 0.5)

        return np.floor((self.y * self.cosine - up) / self.sine + 0.5) - self.x

    def spot(self, up, across):
        """The pixel of a point of the bundle: its column and row in the grid."""
        x, y = across * self.cosine - up * self.sine, across * self.sine + up * self.cosine

        return PIVOT + int(np.floor(x + 0.5)), PIVOT - 1 - int(np.floor(y + 0.5))


def letters_across(letters, place, wide):
    """Which of a cane's letters each pixel has: its edges are lines, and its middle takes up what is over."""
    middle = len(letters) // 2
    from_end = len(letters) - (wide - place)

    return np.where(place < middle, place, np.maximum(from_end, middle)).clip(0, len(letters) - 1).astype(int)


def bundle(lie, laid=CANES):
    """The canes as they lie, the inks across each, and how far apart their joints are."""
    if not round(lie.short, 6):
        return laid, LEFT if lie.steep else ABOVE, JOINT

    if TURNING[0] < lie.tilt < TURNING[1]:
        return BROAD, HALF_WAY, JOINT_BROAD

    return BROAD, LEFT_BROAD if lie.steep else ABOVE_BROAD, JOINT_BROAD


def between_canes(lie, starts):
    """The lines between broad canes: where one takes a step, both pixels of it, so it is never a row of dashes."""
    lines = np.zeros(lie.x.shape, bool)
    for start in starts:
        here = lie.edge(start)
        beyond = np.maximum(lie.edge(start, 1), lie.edge(start, -1))
        lines |= (lie.across >= here) & (lie.across <= np.maximum(here, beyond))

    return lines


def canes(inks, lie, whole=CANES):
    grid = np.full(lie.x.shape, CLEAR)
    laid, tones, apart = bundle(lie, whole)
    starts = np.cumsum([0, *(wide for wide, *_ in laid)])
    edges = [lie.edge(start) for start in starts]
    for place, (_, high, first) in enumerate(laid):
        mine = (lie.across >= edges[place]) & (lie.across < edges[place + 1]) & (lie.over(0) >= 0) & (lie.over(high) < 0)
        letter = letters_across(tones[place], lie.across - edges[place], edges[place + 1] - edges[place])
        plain, light = (np.array([inks.at[KEY[key]] for key in keys])[letter] for keys in (tones[place], [LIGHTER[key] for key in tones[place]]))
        tone = np.where(lie.over(high) == -1, light, plain)
        for joint in range(first, high - 2, apart):
            tone = np.where(lie.over(joint) == 0, inks.at['cane_dark'], np.where(lie.over(joint) == 1, light, tone))

        grid[mine] = tone[mine]

    if laid is BROAD:
        grid[between_canes(lie, starts[1:-1]) & (grid != CLEAR)] = inks.at['cane_dark']

    return grid


def lashed(grid, inks, lie, ropes=ROPES):
    """Two turns of rope to a band, darker where it goes down between two canes, its own dark line under it."""
    dim = np.isin(grid, [inks.at['cane_dark'], inks.at['cane_shade']])
    bright = grid == inks.at['cane']
    for rope in ropes:
        over = np.where(grid == CLEAR, -9, lie.over(rope))
        top = np.where(bright, inks.at['skin_light'], np.where(dim, inks.at['brown'], inks.at['skin']))
        for row, ink in ((1, top), (0, np.where(bright, inks.at['skin'], inks.at['brown'])), (-1, 0), (-2, inks.at['cane_dark'])):
            grid = np.where(over == row, ink, grid)

    return grid


def hurdle(inks, tilt):
    """The whole hurdle on a grid whose middle is the foot of his side of it."""
    lie = Lie(tilt)
    grid = lashed(canes(inks, lie), inks, lie)
    for up, across, long in OVER:
        stamped(grid, inks, lie.spot(up, across), thorn(tilt + 80, tilt + 34, long))

    for up, long in SIDE:
        stamped(grid, inks, lie.spot(up, STARTS[-1] - 2), thorn(tilt + 8, tilt + 36, long))

    return grid


def point_of(tilt, up, across=0):
    """How far a point of the bundle is from its foot: `(ahead, up)` in pixels."""
    column, row = Lie(tilt).spot(up, across)

    return column - PIVOT, PIVOT - 1 - row


def lean(over, up):
    """The tilt of a bundle that goes `over` pixels to him for each `up`: whole numbers give even steps."""
    return float(np.degrees(np.arctan2(over, up)))
