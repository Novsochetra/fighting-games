"""The river behind the road: long level strokes in the painted river's own rhythm, thin at the horizon
and broad toward the eye, straw glints that crowd under the light, and the broken image of what
stands in it."""
from pb_layers_day_kit import LIGHT, Image, blank, folded, mix, np, rgb
from pb_art import painting

HORIZON = 108
RIVER = [(108, '#e4ebd0'), (113, '#d2dfc2'), (124, '#bccfae'), (142, '#a6bb96'), (166, '#90a781'),
         (190, '#7b936d'), (216, '#677f5d')]
GLINT = '#fbf0c4'
STRETCH = 1.15


def strokes_of(width, rows, seed):
    """The painted river's rows, each band slid along by its own chance, as tones from -1 to 2."""
    body = np.asarray(painting('river-body', keyed=False).convert('RGB')).astype(float) @ LIGHT
    low, middle, high = np.quantile(body, [0.3, 0.86, 0.965])
    tones = np.select([body > high, body > middle, body < low], [2, 1, -1], 0)
    chance = np.random.default_rng(seed)
    out = np.zeros((rows, width), int)
    row = 0
    while row < rows:
        band = 1 if row < 12 else int(chance.integers(1, 3 + row // 20))
        source = int(chance.integers(0, 128 - band))
        across = (np.arange(width) + int(chance.integers(0, 128)) + (np.arange(width) // 128) * 37) % 128
        out[row:row + band] = tones[source:source + band][:rows - row][:, across]
        row += band

    return out


def river(width, colours, seed=1, road=(150, 90)):
    """The whole river from the horizon down; `road` is where the light lies on it, and how wide."""
    rows = 216 - HORIZON
    tones = strokes_of(width, rows, seed)
    chance = np.random.default_rng(seed + 50)
    out = np.zeros((rows, width, 3))
    for row in range(rows):
        base = colours(row + HORIZON)
        near = row / rows
        out[row] = base
        out[row, tones[row] == -1] = mix(base, rgb('#4a7462'), 0.08 + 0.12 * near)
        out[row, tones[row] == 1] = mix(base, rgb('#e4ecc8'), 0.16)
        away = np.abs(np.arange(width) - road[0]) / (road[1] * (0.6 + near))
        lit = (tones[row] == 2) & (chance.random(width) < np.clip(1.15 - away, 0.1, 0.95) * 0.6)
        out[row, lit] = mix(base, rgb(GLINT), 0.8)

    return out


def glints(width, seed=21, foot=196):
    """The light on the open water alone, on a layer of its own so that it can slide to and fro."""
    rows = foot - HORIZON - 5
    tones = strokes_of(width, rows, seed)
    chance = np.random.default_rng(seed)
    out = np.zeros((216, width, 4), np.uint8)
    for row in range(rows):
        lit = np.repeat(chance.random(width // 14 + 1) < 0.42, 14)[:width] & (tones[row] == 2)
        colour = mix(rgb('#e9efcf'), rgb(GLINT), min(1, row / 40))
        out[HORIZON + 5 + row, lit] = (*colour.astype(int), 255)

    return folded(Image.fromarray(out, 'RGBA'), 6)


def shown_columns(chance, width, deep):
    shown = np.zeros(width, bool)
    x = -int(chance.integers(0, 6))
    while x < width:
        run = int(chance.integers(3, 8 + 10 * deep))
        if chance.random() < 1 - 0.72 * deep:
            shown[max(0, x):max(0, x + run)] = True

        x += run + int(chance.integers(0, 2 + 5 * deep))

    return shown


def reflect(canvas, piece, x, line, look):
    """The thing upside down in the water under it, more water than thing with every row down."""
    water, share, depth = look
    pixels = np.asarray(piece.convert('RGBA'))
    height, width = pixels.shape[:2]
    depth = min(depth or round(height * STRETCH), canvas.height - line)
    out = np.asarray(canvas).copy()
    chance = np.random.default_rng((x % 9973) * 31 + line)

    for step in range(depth):
        deep = step / depth
        if deep > 0.4 and chance.random() < deep * 0.55:
            continue

        row = pixels[height - 1 - min(int(step / STRETCH), height - 1)]
        solid = np.flatnonzero((row[:, 3] > 0) & (shown_columns(chance, width, deep) | (step < 2)))
        columns = solid + x + int(round(np.sin(step * 0.9 + x * 0.3) * min(1.6, step / 14)))
        keep = (columns >= 0) & (columns < canvas.width)
        colour = mix(row[solid[keep], :3].astype(float), water(line + step) * 0.88, min(0.92, share + 0.4 * deep))
        out[line + step, columns[keep], :3] = colour.round()
        out[line + step, columns[keep], 3] = 255

    canvas.paste(Image.fromarray(out))


def foam(canvas, piece, x, row, colour, seed):
    """The pale line where a thing meets the water, nicked, with loose dashes past its ends."""
    chance = np.random.default_rng(seed)
    foot = np.asarray(piece.convert('RGBA'))[-2:, :, 3].max(axis=0) > 0
    out = np.asarray(canvas).copy()
    wet = np.zeros(canvas.width + 64, bool)
    for column in np.flatnonzero(foot):
        wet[max(0, column + x - 1):max(0, column + x + 2)] = True

    for _ in range(int(foot.sum()) // 12):
        nick = max(0, x + int(chance.integers(0, piece.width)))
        wet[nick:nick + int(chance.integers(1, 5))] = False

    for end in (x - int(chance.integers(6, 12)), x + piece.width + int(chance.integers(3, 8))):
        wet[max(0, end):max(0, end + int(chance.integers(3, 7)))] = True

    columns = np.flatnonzero(wet[:canvas.width])
    under = out[row, columns]
    light = np.where(under[:, 3:] > 0, mix(under[:, :3].astype(float), colour, 0.7), colour)
    out[row, columns] = np.column_stack([light.round(), np.full(len(columns), 255)])
    canvas.paste(Image.fromarray(out))


class Afloat:
    """A layer of things in the river: `add` them in any order; `painted` lays every image first, then
    every thing from the farthest to the nearest, each on its pale line."""

    def __init__(self, width, water, seed=1, line='#f2f2d4'):
        self.canvas = blank(width)
        self.water, self.seed, self.line = water, seed, rgb(line)
        self.things = []

    def add(self, piece, x, line, share=0.45, foamy=True, deep=None):
        self.things.append((line, x, piece, share, foamy, deep))

    def painted(self, colours=32):
        ordered = sorted(self.things, key=lambda thing: thing[0])
        for line, x, piece, share, _, deep in ordered:
            if share is not None:
                reflect(self.canvas, piece, x, line, (self.water, share, deep))

        for i, (line, x, piece, _, foamy, _) in enumerate(ordered):
            top = line - piece.height
            self.canvas.alpha_composite(piece, (max(x, 0), max(top, 0)), (max(-x, 0), max(-top, 0)))
            if foamy:
                foam(self.canvas, piece, x, line, self.line, self.seed * 97 + i)

        return folded(self.canvas, colours)
