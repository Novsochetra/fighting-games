"""What the village has left on the causeway, at the size of a hand: thin candles on a flat stone by the spirit
house, a tray with three of them and incense in the gate house, a bowl of lotus."""
import numpy as np

from bm_props_matter import blank, drawn, grounded, lay, painted, put
from bm_props_shapes import stone
from bm_props_worn import stained, sunlit

FRAMES = 4
# a flame no wider than the candle's own light, in four beats
FLAMES = (('.y.', 'yw.', '.o.'), ('.y.', '.wy', '.o.'), ('...', '.y.', '.w.'), ('y..', '.w.', '.o.'))
FLAME = dict(w=('flame', 0.96), y=('flame', 0.76), o=('flame', 0.52))
SMOKE = ((0, 0.9), (1, 0.8), (1, 0.7), (0, 0.62), (-1, 0.52), (-1, 0.44))


def candle(out, x, foot, tall, burns=True):
    """Two pixels thick: one in the light, one in its own shade, the wax by the flame lit through."""
    for row in range(tall):
        y = foot - 1 - row
        lit = burns and row >= tall - 3
        ink = 'lamp' if lit else 'lotus'
        out.light[y, x], out.ink[y, x] = 0.96, ink
        out.light[y, x + 1], out.ink[y, x + 1] = 0.66 if lit else 0.52, ink


def flames(out, wicks, beat):
    for i, (x, foot, tall) in enumerate(wicks):
        lay(out, drawn(FLAMES[(beat + i) % 4], FLAME), x - 1, foot - tall - 3)


def warm_top(out, row, spots, reach=3):
    """The stone's edge under the flames in their amber."""
    x = np.arange(out.width)
    near = np.min([np.abs(x - spot - 0.5) for spot, *_ in spots], axis=0)
    for down in range(2):
        mine = (near < reach - down) & (out.ink[row + down] == 'stone') & (out.light[row + down] > 0.1)
        out.ink[row + down, mine], out.light[row + down, mine] = 'lamplit', 0.84 - 0.16 * down


BANK = ((4, 9, 6), (8, 9, 10), (12, 9, 4), (15, 9, 8), (20, 9, 5))


def by_the_spirit_house(beat):
    """Five thin candles, each its own height, on a low flat stone, the last one burnt down to a stub."""
    top = 17
    out = blank(26, top + 6)
    put(out, stone(26, 6, 5, base=0.56, wear=2), 'stone', 0, top)
    sunlit(stained(out, 9, top + 1, 4, 5), 5, 0.4)
    wicks = [(x, top + 1, tall) for x, _, tall in BANK]
    for x, foot, tall in wicks:
        candle(out, x, foot, tall)
        out.light[foot, x:x + 3], out.ink[foot, x:x + 3] = (0.86, 0.7, 0.6), 'lotus'

    warm_top(out, top + 1, wicks)
    flames(out, wicks, beat)

    return grounded(painted(out, 'moat'), 'moat')


TRAY = ('ybbbbbbbbbbbd', '.ybbbbbbbbd.', '...kbbbdk...', '..ybbbbbbd..')
TRAY_INKS = dict(y=('bronze', 0.95), b=('bronze', 0.66), d=('bronze', 0.4), k=('bronze', 0.2))
FLOWER = ('.gG.', 'GgYg', 'oGgo', '.lo.')
FLOWER_INKS = dict(g=('marigold', 0.7), G=('marigold', 0.86), Y=('marigold', 0.98), o=('marigold', 0.42), l=('leaf', 0.5))
STONE_TOP = 18


def in_the_gate(beat):
    """A bronze tray on a low stone: three candles, three sticks of incense, marigolds at its foot."""
    out = blank(18, STONE_TOP + 5)
    put(out, stone(18, 5, 9, base=0.5, wear=1), 'stone', 0, STONE_TOP)
    lay(out, drawn(TRAY, TRAY_INKS), 3, STONE_TOP - 4)
    wicks = [(4, STONE_TOP - 4, 5), (7, STONE_TOP - 4, 8), (10, STONE_TOP - 4, 4)]
    for x, foot, tall in wicks:
        candle(out, x, foot, tall)

    warm_top(out, STONE_TOP, wicks, 4)
    for x, tall in ((13, 8), (15, 10)):
        for row in range(tall):
            out.light[STONE_TOP - 4 - row, x], out.ink[STONE_TOP - 4 - row, x] = (0.9, 'flame') if row == tall - 1 else (0.5, 'clay')

    lay(out, drawn(FLOWER, FLOWER_INKS), 0, STONE_TOP - 2)
    for step in range(3):
        away, light = SMOKE[(step + beat) % 6]
        y = STONE_TOP - 15 - step
        if y >= 0:
            out.light[y, 15 + away], out.ink[y, 15 + away] = light, 'iron'

    flames(out, wicks, beat)

    return grounded(painted(out, 'moat'), 'moat')


BOWL = (
    '.....wW...........',
    '...w.Wwww.........',
    '..wWwwWwWw..w.....',
    '..wwWgggww.wWc....',
    '...cwwgwc..wWc....',
    '.....cs.....wc....',
    '......s.....s.....',
    '..LLL.s....s......',
    '.LlllLs....s.LL...',
    '..mmml.s..s.LlllL.',
    '.....ml.s.s.mmlm..',
    '......m.ssm.m.....',
    '...kCCcccccmmk....',
    '...kCccccccmdk....',
    '....kcccccmmk.....',
    '....kccccmmdk.....',
    '.....kkcmmkk......',
)
BOWL_INKS = dict(
    w=('lotus', 0.86), W=('lotus', 1.0), c=('lotus', 0.6), g=('marigold', 0.76), s=('leaf', 0.42), L=('leaf', 0.76), l=('leaf', 0.56),
    m=('leaf', 0.36), k=('clay', 0.14), C=('clay', 0.92), d=('clay', 0.4),
)


def lotus_bowl():
    """One open lotus, one bud and two leaves in a clay bowl, 18 wide."""
    rows = [row if i < 12 else row.replace('c', 'n').replace('m', 'v') for i, row in enumerate(BOWL)]
    legend = {**BOWL_INKS, 'n': ('clay', 0.7), 'v': ('clay', 0.5)}

    return grounded(painted(drawn(rows, legend), 'moat'), 'moat')
