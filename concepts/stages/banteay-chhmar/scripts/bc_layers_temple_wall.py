"""The gallery's carved wall in tones: footing, registers, plain bays, the many-armed panel, a cornice,
the corbel roof that is left, and the broken line of its top.
"""
import numpy as np

from bc_layers_temple_carving import carving
from bc_layers_temple_kit import field, light_of, nth, pixels
from bc_layers_temple_masonry import CLEAR, block, courses, laid, moulding, petals
from bc_layers_temple_registers import BAY, BAY_ROWS, BAYS, REGISTERS, ROAD, register

PAD = 320
ZONE = 1536
WIDE = ZONE + PAD
TALL = 216
PANEL = {'middle': 1024, 'scale': 0.66, 'foot': 151}
# where the wall's top line stands: (offset, row), a stair of broken courses between them
TOP = [(-320, 92), (-310, 74), (-298, 56), (-284, 40), (-190, 26), (-60, 34), (-8, 46), (44, 62), (62, 88), (150, 90), (166, 40), (186, -4),
       (326, -4), (344, 34), (352, 70), (366, 104), (392, 128), (452, 130), (464, 92), (476, 40), (492, -4),
       (700, -4), (728, 22), (748, 58), (764, 96), (836, 104), (852, 60), (866, 24), (940, 24), (952, 12), (1096, 12), (1108, 24), (1190, 26), (1206, 44),
       (1228, 58), (1240, 82), (1262, 104), (1284, 124), (1300, 160), (1536, 160)]
PILASTERS = [-198, -24, 356 - 10, 470 - 10, 748, 856, 1200]


def pilaster(rows):
    band = np.tile(np.array([0, 3, 2, 3, 1, 2, 2, 3, 2, 1, 1, 0])[None], (rows, 1))
    leaf = [(0, 5), (1, 4), (1, 6), (2, 3), (2, 5), (2, 7), (3, 4), (3, 6), (4, 5)]
    for y in range(2, rows - 6, 9):
        for down, across in leaf:
            band[y + down, across] = 4 if across < 5 else 3

    return band


def plain_bay(rows, wide, seed):
    """A panel of smooth ground in a thin frame, ready for a figure."""
    rng = np.random.default_rng(seed)
    tones = np.full((rows, wide), 2)
    tones[field((rows, wide), (9, 6), seed) > 0.72] = 3
    tones[rng.random((rows, wide)) < 0.03] = 1
    tones[:, :2], tones[:2] = (0, 3), 0
    tones[2], tones[:, -1], tones[:, -2] = 1, 0, 4
    tones[-1] = 0

    return tones


def many_armed(wall):
    """The panel is a round: the painting's own blocks outside its ring of petals stay out. Gives its mask."""
    scale, middle, foot = PANEL['scale'], PANEL['middle'], PANEL['foot']
    tones = carving('wall-lokesvara-b', (0, 200), scale)
    size = tones.shape[0]
    down, across = np.mgrid[:size, :tones.shape[1]]
    away = np.hypot(down - size / 2 + 0.5, across - tones.shape[1] / 2 + 0.5)
    tones = np.where(away < size / 2 - 0.5, np.where(away > size / 2 - 2, 0, tones), CLEAR)
    left, top = middle - tones.shape[1] // 2 + PAD, foot - size
    laid(wall, tones, left, top)
    calm = np.zeros(wall.shape, bool)
    calm[top:top + size, left:left + tones.shape[1]] = tones != CLEAR

    return calm


def niche(wall):
    """Plain stone round the many-armed panel, in larger blocks than the wall's own: its calm."""
    left, right = PANEL['middle'] - 74, PANEL['middle'] + 74
    laid(wall, courses(right - left, ROAD - 12, 64, (15, 20), (30, 52), 2), left + PAD, 12)


def cornice(wall, left, right, foot, seed):
    """Lotus petals between two rolls, the register's upper end."""
    wide = right - left
    for tones, up in ((moulding(wide, [4, 3, 2, 0], seed), 13), (petals(wide, seed), 9), (moulding(wide, [3, 1], seed + 1), 2)):
        laid(wall, tones, left + PAD, foot - up)


def ledges(wall):
    """The plinth's own moulding right behind the walk line, and what stands under it."""
    laid(wall, courses(WIDE, TALL - ROAD, 61, (9, 14), (18, 40)), 0, ROAD)
    laid(wall, moulding(WIDE, [4, 2, 3, 1, 2, 0], 62), 0, ROAD - 6)
    laid(wall, petals(WIDE, 63, 11, 8), 0, ROAD + 6)


def top_line():
    """The broken top: whole blocks gone, so it goes down in steps of a course and a block's width."""
    rows = np.interp(np.arange(-PAD, ZONE), [x for x, _ in TOP], [row for _, row in TOP])
    rng = np.random.default_rng(5)
    x = 0
    while x < WIDE:
        wide = int(rng.integers(8, 19))
        middle = rows[min(x + wide // 2, WIDE - 1)]
        rows[x:x + wide] = round(middle / 8) * 8 + int(rng.integers(-1, 2)) * 2
        x += wide

    return rows.astype(int)


def broken(wall, line):
    """Opens the air over the top line, and shows the block's own thickness along the break."""
    rows = np.arange(TALL)[:, None]
    edge = rows - line[None]
    wall[edge < 0] = CLEAR
    capped = (line > 6)[None]
    wall[(edge == 0) & capped] = 0
    wall[(edge == 1) & capped] = 4
    wall[(edge == 2) & capped] = 3
    wall[(edge == 5) & capped] = 1
    step = np.diff(line, prepend=line[0])
    for x in np.flatnonzero(step):
        high, low = sorted((line[x - 1], line[x]))
        lit = step[x] < 0
        side = slice(x, min(x + 3, WIDE)) if lit else slice(max(x - 3, 0), x)
        wall[max(high, 0):low, side] = (0, 4, 3) if lit else (1, 1, 0)


def roof(wall, left, right, seed):
    """What is left of the corbel vault: three courses that step out over the wall, their broken ends
    hanging lower and higher, each with its own shade under it."""
    rng = np.random.default_rng(seed)
    x = left
    while x < right:
        wide = int(rng.integers(13, 25))
        wide = min(wide, right - x)
        deep = int(rng.integers(1, 4))
        for row in range(deep):
            high = 9 - row
            laid(wall, block(wide - row, high, rng, 2 + (row == 0)), x + PAD + row,
                 sum(9 - course for course in range(row)) - 3)

        foot = sum(9 - row for row in range(deep)) - 3
        laid(wall, np.zeros((2, wide), int), x + PAD, foot)
        shade = wall[foot + 2:foot + 9, x + PAD:x + PAD + wide]
        shade[shade > 1] -= 1
        x += wide


def corner(wall):
    """The wall's end over the moat: long and short corner stones, each a little proud of the next."""
    rng = np.random.default_rng(17)
    y = 0
    while y < TALL:
        high = int(rng.integers(9, 13))
        proud = int(rng.integers(0, 4))
        stone = block(20 - proud if (y // 11) % 2 else 13 - proud, high, rng, 3)
        wall[y:y + high, :5] = CLEAR
        laid(wall, stone, proud, y)
        y += high


def water_gate(wall):
    """The doorway one comes to from the moat: a carved frame, its inside a dim wall a little further back."""
    frame = nth('gallery-mid', 0).crop((234, 104, 312, 203))
    values = pixels(frame)
    solid = values[..., 3] > 0
    tones = np.where(solid, np.digitize(light_of(values), (60, 92, 122, 156)), 1)
    inside = np.zeros(solid.shape, bool)
    inside[20:96, 18:60] = ~solid[20:96, 18:60]
    tones[~solid & ~inside] = CLEAR
    tones[inside & (np.arange(tones.shape[0])[:, None] % 13 == 4)] = 0
    laid(wall, tones, -288 + PAD, ROAD - tones.shape[0])


def wall_tones():
    wall = np.full((TALL, WIDE), CLEAR)
    carved = np.zeros(wall.shape, bool)
    laid(wall, courses(WIDE, ROAD, 60, (9, 13), (16, 34)), 0, 0)
    for entry in REGISTERS:
        tones, left, top = register(entry)
        laid(wall, tones, left + PAD, top)
        carved[max(top, 0):top + tones.shape[0], left + PAD:left + PAD + tones.shape[1]] = True

    for x in PILASTERS:
        laid(wall, pilaster(ROAD), x + PAD, 0)

    water_gate(wall)
    cornice(wall, -186, -24, 66, 71)
    cornice(wall, 868, 1200, 41, 72)
    niche(wall)
    calm = many_armed(wall)
    for index, (x, foot) in enumerate(BAYS):
        laid(wall, plain_bay(BAY_ROWS, BAY, 80 + index), x + PAD, foot - BAY_ROWS)

    ledges(wall)
    corner(wall)
    line = top_line()
    broken(wall, line)
    roof(wall, 190, 326, 91)
    roof(wall, 496, 704, 92)

    return wall, line, carved, calm
