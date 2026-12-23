"""A broad lock of her hair: several locks side by side with the hair between them filled, so it is one
body from its roots, falls apart in its last third and ends in as many tips as it has locks."""
import numpy as np

from bm_ap_curve import line_through, measured, smooth
from bm_ap_edges import unbroken
from bm_ap_inks import CLEAR, HAIR_INKS, LINE, WARM_INKS
from bm_ap_lock import LIGHT_FROM, fading, haired, lock_on, shone, streaks

# two locks part no later than so far down
LAST = 0.78
# and beside a lock that ends short, sooner by up to so much: the hair runs out toward the longer one
SLANT = 0.22
# so far down, where many thin ends lie side by side, a line of shade parts them and no longer a dark one
ENDS = 0.55
# how much wider on either side the dark gap between two locks that strike is
OPENS = 1
# from so far along it the shade of a lock that strikes falls on the hair it lies over, and so many pixels down
CASTS, DEEP = 0.24, 3
# the pixels of her line past the end of a lock that is pale to its tip
DARK_END = 2
# each ink of her hair one step darker, short of her line
DARKER = np.arange(max(WARM_INKS) + 1)
for ramp in (HAIR_INKS, WARM_INKS):
    DARKER[list(ramp[2:])] = ramp[1:-1]


def between(first, second):
    """Every spot between two curves: x, y, how far across, how far along, how wide it is there and
    which way across is."""
    one, two = smooth(first, 18), smooth(second, 18)
    gaps = np.hypot(*(two - one).T)
    across = np.linspace(0, 1, int(gaps.max() * 1.6) + 3)[:, None]
    along = np.broadcast_to(measured(one)[0], (len(across), len(one)))
    spots = one + (two - one) * across[..., None]
    way = (two - one) / np.maximum(gaps, 0.5)[:, None]

    return spots, np.broadcast_to(across, along.shape), along, np.broadcast_to(gaps, along.shape), way @ LIGHT_FROM


def web(layer, pair, locks, leans, light_on):
    """The hair between two locks of one body, with the crease that opens into the notch."""
    shine, warm = light_on
    spots, across, along, gaps, light = between(*pair)
    closed = 1 - 0.75 * np.abs(2 * across - 1) ** 1.5
    runs_out = SLANT * (across * locks[1].short + (1 - across) * locks[0].short)
    filled = (gaps * closed < min(lock.parts for lock in locks)) & (along < LAST - 0.16 * closed - runs_out)
    lean = leans[0] + (leans[1] - leans[0]) * across
    tone = np.where(across < 0.5, locks[0].tone, locks[1].tone)
    tone = tone + (lean * light > 0.5) - (lean * light < -0.5) - fading(across * gaps, along, gaps)
    tone = tone + ((np.abs(across - 0.2) * gaps < 0.5) & (gaps > 4) & (along > 0.2) & (along < 0.56))
    # between two that strike the crease opens into a dark gap before they part
    opens = OPENS * np.clip((along - 0.24) / 0.3, 0, 1) if locks[0].flashes and locks[1].flashes else 0
    tone = np.maximum(tone, 1) - ((np.abs(across - 0.5) * gaps < 0.6 + opens) & (along > 0.14))

    tone = shone(tone, across * gaps, along, shine)
    x, y = np.round(spots[filled]).astype(int).T
    on = (y >= 0) & (y < layer.shape[0]) & (x >= 0) & (x < layer.shape[1])
    layer[y[on], x[on]] = haired(tone, across * gaps, along, warm)[filled][on]


def beside(mask, *ways):
    """What lies one pixel off the mask, each of the ways."""
    wide = np.pad(mask, 1)
    out = np.zeros_like(mask)
    for down, along in ways:
        out |= np.roll(wide, (down, along), (0, 1))[1:-1, 1:-1]

    return out & ~mask


def add_lock(layer, far, points, lock, lean, light_on):
    """One of the locks over the ones before it, parted from them by a line of shade; `far` takes how far along it
    each of its pixels is."""
    (rows, columns, inks, along), tail = lock_on(layer, points, lock, lean, *light_on)
    body = np.zeros(layer.shape, bool)
    body[rows, columns] = True
    crease = beside(body, (1, 0), (0, 1)) & (layer != CLEAR)
    layer[crease] = DARKER[layer[crease]]
    layer[rows, columns] = inks
    far[rows, columns] = along
    for x, y, step in streaks(points, lock):
        if 0 <= y < len(body) and 0 <= x < len(body[0]) and body[y, x]:
            layer[y, x] = HAIR_INKS[step]

    dots = line_through(tail) if len(tail) else []
    if not lock.flashes:
        return dots

    # the light of a blow runs out to the end of the lock, and only the last of it is her line
    for x, y in dots[:-DARK_END]:
        if 0 <= y < len(body) and 0 <= x < len(body[0]):
            layer[y, x] = HAIR_INKS[lock.flashes[-1]]

    return dots[-DARK_END:]


def draw(grid, curves, locks, shine=0, warm=0):
    """Lays a broad lock over what is on the grid; every curve runs from the root to the tip.
    `shine` is where on it the light on her crown begins and how far it runs, and `warm` the green-grey she goes home in."""
    layer, far = np.full(grid.shape, CLEAR), np.zeros(grid.shape)
    leans = np.linspace(-1, 1, len(curves)) if len(curves) > 1 else [0]
    for i in range(len(curves) - 1):
        web(layer, curves[i : i + 2], locks[i : i + 2], leans[i : i + 2], (shine, warm))

    tails = [dot for points, lock, lean in zip(curves, locks, leans) for dot in add_lock(layer, far, points, lock, lean, (shine, warm))]
    layer = unbroken(layer)
    body = layer != CLEAR
    if any(lock.flashes for lock in locks):
        over = beside(body & (far > CASTS), *((down, 0) for down in range(1, DEEP + 1)))
        grid[over & np.isin(grid, HAIR_INKS[1:])] = HAIR_INKS[1]

    # a hair's breadth of shade parts it from the hair behind, the deeper line on its far side
    grid[beside(body, (-1, 0), (0, -1)) & (grid != CLEAR)] = HAIR_INKS[1]
    soft = beside(far > ENDS, (1, 0), (0, 1)) & (grid != CLEAR)
    grid[beside(body, (1, 0), (0, 1))] = LINE
    grid[soft & ~body] = HAIR_INKS[1]
    grid[beside(body, (-1, 0), (0, -1)) & (grid == CLEAR)] = LINE
    grid[body] = layer[body]
    high, wide = grid.shape
    for column, row in tails:
        if 0 <= row < high and 0 <= column < wide and grid[row, column] == CLEAR:
            grid[row, column] = LINE
