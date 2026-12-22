"""The lion going to stone: grey climbs from its paws behind a crack of light, and at the end it is
a statue, whole, a garland of marigolds laid round its neck."""
import numpy as np

from sp_lions_faces import INK, drawn_on
from sp_lions_paint import CLEAR, lab, nearest
from sp_lions_warp import smooth

STONE = [(8, 6, 27), (31, 35, 62), (74, 80, 92), (108, 112, 118), (146, 148, 146), (184, 182, 170), (214, 210, 194),
         (252, 245, 211)]
# how much of its height is stone in each of the climbing frames
CLIMBED = (0.2, 0.42, 0.64, 0.86)
LIGHT = ('c', 'y', 'k')
BLOSSOM = [
    '  kyk  ',
    ' kyyyo ',
    'kyykyko',
    'yykyyot',
    'kyyykot',
    ' kokot ',
    '  ott  ',
]
DEEPER = str.maketrans('ykot', 'kotr')


def stone_table(palette, grown):
    """Every colour as grey stone; what grows on it, lichen or moss, dims but stays."""
    light = lab(palette)[..., 0]
    grey = np.array(STONE)
    steps = lab(grey)[..., 0]

    # greyer than the living stone, whose darks stay the painting's own
    at = np.interp(light, steps, np.arange(len(STONE)))
    table = np.full(CLEAR + 1, CLEAR, np.uint8)
    table[:len(palette)] = nearest(grey[np.clip(at.round().astype(int), 0, len(STONE) - 1)], palette)
    for color, dimmed in grown.items():
        table[nearest(np.array(color), palette)] = nearest(np.array(dimmed), palette)

    return table


def walked(count, seed, *, most, pull):
    """A jagged line: it wanders a pixel or two a column and is pulled back to its middle."""
    rng = np.random.default_rng(seed)
    line = np.zeros(count)
    for i in range(1, count):
        line[i] = line[i - 1] * pull + rng.choice([-2, -1, -1, 0, 0, 1, 1, 2]) * most

    return line


def climbing(awake, stone, share, *, seed, palette):
    rows, columns = np.nonzero(awake != CLEAR)
    top, bottom = rows.min(), rows.max() + 1
    across = np.arange(awake.shape[1])
    middle = columns.mean()

    # it runs up the near side first, so the edge leans
    lean = (across - middle) * 0.12 * (1 - 2 * smooth(np.array(share), 0.5, 1.0))
    edge = np.rint(bottom - share * (bottom - top) + lean + walked(len(across), seed, most=1.0, pull=0.9)).astype(int)
    down = np.arange(awake.shape[0])[:, None]
    frame = np.where(down >= edge, stone, awake)
    lit = [nearest(np.array(INK[name]), palette) for name in LIGHT]

    # a crack is as wide as its own step down, so it never breaks into dots
    step = np.maximum(np.abs(np.diff(edge, prepend=edge[0])), 1)
    core = (down >= edge - step) & (down < edge)
    glow = ((down == edge) | (down == edge - step - 1)) & ~core

    solid = awake != CLEAR
    frame[glow & solid] = lit[2]
    frame[core & solid] = lit[0]
    for branch in range(5):
        branched(frame, solid, edge, seed=seed * 31 + branch, inks=lit)

    return frame


def branched(frame, solid, edge, *, seed, inks):
    """A crack running ahead of the grey, up into the part that still lives."""
    rng = np.random.default_rng(seed)
    columns = np.flatnonzero(solid.any(0))
    x = int(rng.integers(columns[0] + 6, columns[-1] - 6))
    y = edge[x] - 2
    for i in range(int(rng.integers(6, 13))):
        if not solid[y, x]:
            return

        frame[y, x] = inks[1] if i < 5 else inks[2]
        y -= 1
        x += int(rng.choice([-1, 0, 0, 1]))


def garlanded(statue, path, palette):
    """Marigolds strung along the collar, each laid a little over the last."""
    frame = statue
    points = np.asarray(path, float)
    lengths = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(points, axis=0).T))])
    count = int(lengths[-1] // 5.6)
    for i, at in enumerate(np.linspace(0, lengths[-1], count + 1)):
        x, y = (np.interp(at, lengths, points[:, axis]) for axis in (0, 1))
        rows = BLOSSOM if i % 3 else [row.translate(DEEPER) for row in BLOSSOM]
        frame = drawn_on(frame, rows, (round(x) - 3, round(y) - 3), palette)

    return frame


def stone_strip(awake, asleep, *, palette, grown, garland):
    statue = stone_table(palette, grown)[asleep]

    return [
        awake,
        *(climbing(awake, statue, share, seed=5 + i, palette=palette) for i, share in enumerate(CLIMBED)),
        statue,
        garlanded(statue, garland, palette),
    ]
