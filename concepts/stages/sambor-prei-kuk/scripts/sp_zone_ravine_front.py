"""What lies nearest in the Ravine, before the fight: the ground's own stones and dry growth in the near shade,
their upper left edges still in the sun. Only a stone or a tuft shows under the bed's walk line; the big ones
stand where a tall rock face is behind them.
"""
import numpy as np

from sp_layers_west_kit import HEIGHT, image, piece, rgba, strip, toned, turned
from sp_zone_ravine_planes import planed
from sp_zone_ravine_stones import stone

WARM_SHADE = (214, 206, 204)
RIM = np.array([222, 164, 104], float)
# a dry thorn bush: its twigs in the shade, inside it, and where the sun is on them
TWIG, INNER, DRY_GOLD = (104, 72, 54), (62, 44, 42), (206, 160, 88)
LENGTH = 1827
# the cracks of one stone and the next: where they start along its top, and how long they are
CRACKS = [((0.3, 0.4), (0.56, 0.6)), ((0.46, 0.62),), ((0.24, 0.55), (0.62, 0.34))]


def near(picture, light=0.74):
    """in the near shade, a line of sun along what looks up and left"""
    values = rgba(toned(picture, light, 0.86, WARM_SHADE))
    solid = values[..., 3] > 0
    inside = solid & np.roll(solid, 1, axis=0) & np.roll(solid, 1, axis=1)
    lit = inside & ~(np.roll(inside, 1, axis=0) & np.roll(inside, 1, axis=1))
    lit[:, round(solid.shape[1] * 0.72):] = False
    values[lit, :3] = values[lit, :3] * 0.35 + RIM * 0.65

    return image(values)


def growth(picture, light):
    """without the blue corner of what stood behind it on its sheet"""
    values = rgba(picture)
    values[(values[..., 2] > values[..., 0]) & (values[..., :3].mean(axis=2) < 70)] = 0

    return toned(image(values), light, 0.86, WARM_SHADE)


def branch(marks, chance, place, angle, long, forks=2):
    """one twig and the few that part from it, each shorter, until they are a few pixels long"""
    x, y = place
    parts = set(chance.choice(np.arange(3, max(5, round(long))), size=min(4, max(1, round(long / 6))))) if forks else ()
    side = chance.choice((-1, 1))
    for step in range(round(long)):
        x, y = x + np.cos(angle), y - np.sin(angle)
        marks.append((round(x), round(y), forks))
        angle += chance.normal(0, 0.12)
        if step in parts:
            side = -side
            branch(marks, chance, (x, y), angle + side * chance.uniform(0.5, 0.95), (long - step) * 0.5 + 3, forks - 1)


def bush(wide, tall, seed):
    """a dome of twigs from one root, kept inside its picture"""
    chance = np.random.default_rng(seed)
    marks = []
    for angle in np.linspace(0.22, 2.92, 8):
        reach = (tall * 0.72 * abs(np.sin(angle)) + wide * 0.36 * abs(np.cos(angle))) * chance.uniform(0.8, 1)
        branch(marks, chance, (wide / 2 + 3 * np.cos(angle), tall), angle, reach)

    solid = np.zeros((tall + 2, wide), bool)
    for x, y, forks in marks:
        if 0 <= x < wide and 0 <= y < tall + 2:
            solid[y, x] = True
            solid[y, max(0, x - (forks == 2 and y > tall * 0.5))] = True

    solid[-3:, round(wide * 0.42):round(wide * 0.58)] = True
    crowd = sum(np.roll(np.roll(solid, i, axis=0), j, axis=1).astype(int) for i in (-1, 0, 1) for j in (-1, 0, 1))
    rows, columns = np.indices(solid.shape)
    values = np.zeros((*solid.shape, 4), float)
    values[solid] = (*TWIG, 255)
    values[solid & ((crowd > 5) | (rows > tall * 0.78) | (columns > wide * 0.74)), :3] = INNER
    open_over = ~np.roll(solid, 1, axis=0) & ~np.roll(np.roll(solid, 1, axis=0), 1, axis=1)
    values[solid & open_over & (columns < wide * 0.6) & (rows < tall * 0.6), :3] = DRY_GOLD

    return image(values)


def pieces():
    grass = piece('ravine-front', (655, 490, 843, 672))
    straw = piece('tile-ravine-dress-r2b', (312, 146, 465, 318))
    stones = ('shard', 'crag', 'hump', 'dome', 'wedge', 'plank', 'long', 'low', 'peak', 'chip', 'nub')

    return {
        **{name: near(planed(stone(name), i + 5, cracks=CRACKS[i % 3])) for i, name in enumerate(stones)},
        # turned before the sun is on it, or its lit side would look away from the sun
        **{f'{name}-b': near(planed(turned(stone(name)), i + 5, cracks=CRACKS[i % 3])) for i, name in enumerate(stones)},
        'grass': growth(grass, 0.74), 'straw': growth(straw, 0.84),
        'bush': bush(50, 30, 5), 'bush-low': bush(38, 19, 8), 'bush-tall': bush(44, 36, 12),
    }


# (piece, x, the highest row it reaches, turned): x is 260 more than 1.3 times the zone's own, less where it
# stands on the screen; the bed's walk line is row 200, the arch's 192. No clump of it comes twice
LAID = [
    ('bush', 218, 194, False), ('shard', 262, 191, False), ('straw', 294, 192, False),
    ('straw', 446, 204, False), ('dome', 470, 206, False), ('low-b', 640, 205, False), ('nub', 668, 206, False),
    ('long', 806, 206, False), ('straw', 934, 204, True), ('chip-b', 954, 206, False),
    ('crag-b', 1064, 204, False), ('bush-low', 1112, 201, False), ('grass', 1156, 199, False),
    ('low', 1318, 201, False), ('straw', 1350, 200, True), ('long-b', 1440, 201, False),
    ('bush-low', 1548, 194, True), ('hump-b', 1572, 188, False), ('bush-tall', 1716, 184, False), ('grass', 1752, 192, True),
]


def corner_front():
    all_ = pieces()

    # what would end over the picture's foot goes down to it
    return strip(LENGTH, [
        (turned(all_[name]) if over else all_[name], x, max(top + all_[name].height - 1, HEIGHT)) for name, x, top, over in LAID
    ], height=HEIGHT)
