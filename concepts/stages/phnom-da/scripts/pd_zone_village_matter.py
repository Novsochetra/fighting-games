"""What the stilt village's own pieces are made of: straw, boards, bamboo and lit rooms, drawn on the
game's pixels in the colours of the paintings and of the village's tile kit. Arrays are rows x
columns x RGBA; light comes from the left."""
import numpy as np
from PIL import Image

INK = (17, 17, 23)
STRAW = [(34, 29, 36), (52, 42, 44), (71, 57, 50), (92, 74, 57), (115, 93, 67), (138, 113, 79),
         (161, 134, 95), (184, 157, 112), (206, 181, 135), (226, 207, 168)]
BOARD = [(27, 23, 30), (42, 34, 38), (58, 46, 45), (76, 58, 50), (96, 72, 57), (117, 89, 68),
         (139, 109, 82), (163, 133, 101)]
CANE = [(58, 44, 34), (96, 76, 48), (136, 112, 68), (174, 148, 92), (206, 182, 122), (232, 214, 162)]
FIRE = [(100, 46, 32), (148, 74, 36), (196, 108, 46), (234, 152, 66), (252, 196, 104), (255, 232, 164)]


def blank(width, height):
    return np.zeros((height, width, 4), np.uint8)


def tone(ramp, level):
    """A ramp's colour for each level, as whole steps: no blends, so a piece keeps few colours."""
    steps = np.clip(np.round(level), 0, len(ramp) - 1).astype(int)

    return np.array(ramp, np.uint8)[steps]


def paint(canvas, where, colour):
    canvas[where] = (*colour, 255)


def box(canvas, left, top, right, bottom, colour):
    paint(canvas, (slice(max(top, 0), bottom), slice(max(left, 0), right)), colour)


def lay(canvas, piece, left, top):
    """Lays a piece's solid pixels over the canvas, cut at its edges."""
    height, width = canvas.shape[:2]
    fromx, fromy = max(0, -left), max(0, -top)
    tox, toy = min(piece.shape[1], width - left), min(piece.shape[0], height - top)
    part = piece[fromy:toy, fromx:tox]
    spot = canvas[top + fromy:top + toy, left + fromx:left + tox]
    solid = part[..., 3] > 0
    spot[solid] = part[solid]

    return canvas


def strands(rng, width, spread):
    """One number a column, in strands one to three columns wide."""
    out = np.zeros(width)
    x = 0
    while x < width:
        wide = rng.choice([1, 1, 2, 2, 3])
        out[x:x + wide] = rng.uniform(-spread, spread)
        x += wide

    return out


def noise(rng, width, height, across, down):
    """Soft patches, `across` x `down` pixels each, from -1 to 1."""
    grid = rng.uniform(-1, 1, (height // down + 3, width // across + 3))
    ys, xs = np.arange(height) / down, np.arange(width) / across
    y0, x0 = ys.astype(int), xs.astype(int)
    fy, fx = (ys - y0)[:, None], (xs - x0)[None]
    top = grid[y0][:, x0] * (1 - fx) + grid[y0][:, x0 + 1] * fx
    low = grid[y0 + 1][:, x0] * (1 - fx) + grid[y0 + 1][:, x0 + 1] * fx

    return top * (1 - fy) + low * fy


def stalks(rng, width, height, spread):
    """A number for every spot: stalks a column or two wide, each broken here and there into lengths
    of another tone."""
    out = np.repeat(strands(rng, width, spread)[None], height, 0)
    for x in range(width):
        for _ in range(1 + height // 9):
            row, tall = int(rng.integers(0, height)), int(rng.integers(2, 6))
            out[row:row + tall, x] += rng.uniform(-spread, spread) * 0.8

    return out


def course(rng, width, height, bright):
    """One layer of straw: dark where the layer over it shades it, light at its combed ends."""
    share = np.arange(height)[:, None] / max(1, height - 1)
    level = bright + 3.8 * np.minimum(share * 1.7, 1) - 2.3

    return level + stalks(rng, width, height, 1.6) + noise(rng, width, height, 16, 6) * 0.7


def thatch(rng, width, courses, bright=4.4, fall=2.2, ragged=3):
    """A roof's straw slope, `courses` layer heights from the ridge down, each layer's ends over the
    next. `fall`: how much darker its right end is than its left."""
    height = sum(courses)
    level = np.full((height + ragged, width), -9.0)
    top = height
    for i, tall in reversed(list(enumerate(courses))):
        top -= tall
        ends = tall + np.round(np.abs(strands(rng, width, ragged + 0.4))).astype(int).clip(0, ragged)
        layer = course(rng, width, tall + ragged, bright + 0.4 * i)
        rows = np.arange(tall + ragged)[:, None]
        part = level[top:top + tall + ragged]
        mine = rows < ends[None]
        part[mine] = layer[mine]
        for down, shade in ((0, 2.7), (1, 1.5)):
            under = (rows == ends[None] + down) & (part > -8)
            part[under] -= shade
    level[level > -8] -= np.repeat(np.linspace(-0.7, fall, width)[None], height + ragged, 0)[level > -8]
    out = blank(width, height + ragged)
    solid = level > -8
    out[solid] = np.dstack([tone(STRAW, level), np.full(level.shape, 255, np.uint8)])[solid]

    return out


def boards(rng, width, height, bright=4.0, shade=7, ramp=BOARD, wide=(5, 9)):
    """An upright plank wall: each board a tone of its own with its grain and a dark joint, in the
    eave's shade for its first `shade` rows."""
    level = np.zeros((height, width))
    x = 0
    while x < width:
        span = int(rng.integers(*wide))
        own = rng.uniform(-0.9, 0.9)
        grain = strands(rng, span, 0.7)
        level[:, x:x + span] = bright + own + grain[: max(0, width - x)][None]
        level[:, x + span - 1:x + span] = 0.6
        level[:, x:x + 1] += 0.7
        for _ in range(int(rng.integers(1, 3))):
            row = int(rng.integers(0, height))
            column = x + int(rng.integers(1, max(2, span - 2)))
            level[row:row + int(rng.integers(2, 6)), min(column, width - 1)] -= 1.6
        x += span
    rows = np.arange(height)[:, None]
    level -= np.clip((shade - rows) / 2.4, 0, 3).round()
    level -= np.linspace(-0.3, 0.7, width)[None]
    out = blank(width, height)
    out[...] = np.dstack([tone(ramp, level), np.full(level.shape, 255, np.uint8)])

    return out


def cane(canvas, left, top, right, bottom, thick=3, node=11, start=4):
    """A bamboo pole, lying if it is wider than tall: light on its upper left, a ring each `node`."""
    lying = right - left > bottom - top
    length = right - left if lying else bottom - top
    levels = {2: (4, 1), 3: (4, 3, 1), 4: (4, 3, 2, 0)}[thick]
    for along in range(length):
        ring = (along + start) % node
        for across, level in enumerate(levels):
            lit = level + (1 if ring == 1 else 0) - (2 if ring == 0 else 0)
            x, y = (left + along, top + across) if lying else (left + across, top + along)
            if 0 <= y < canvas.shape[0] and 0 <= x < canvas.shape[1]:
                canvas[y, x] = (*CANE[max(0, min(5, lit))], 255)


def lashing(canvas, left, top, wide=4, tall=3):
    for row in range(tall):
        box(canvas, left, top + row, left + wide, top + row + 1, CANE[3 if row % 2 == 0 else 1])


def inked(canvas, sides='lrtb', colour=INK):
    """A one pixel outline round what is solid, laid outside it on the sides named."""
    solid = canvas[..., 3] > 0
    ring = np.zeros_like(solid)
    if 'l' in sides:
        ring[:, :-1] |= solid[:, 1:]
    if 'r' in sides:
        ring[:, 1:] |= solid[:, :-1]
    if 't' in sides:
        ring[:-1] |= solid[1:]
    if 'b' in sides:
        ring[1:] |= solid[:-1]
    paint(canvas, ring & ~solid, colour)

    return canvas


def letters(rows, colours):
    """A little picture written out a letter a pixel; a dot is clear."""
    out = blank(max(len(row) for row in rows), len(rows))
    for y, row in enumerate(rows):
        for x, letter in enumerate(row):
            if letter in colours:
                out[y, x] = (*colours[letter], 255)

    return out


def glow_on(canvas, spot, reach, strength=0.5, colour=(255, 176, 88), only=None):
    """Lamplight painted on what stands round a flame, in three whole steps."""
    ys, xs = np.mgrid[: canvas.shape[0], : canvas.shape[1]]
    away = np.hypot(xs - spot[0], (ys - spot[1]) * 1.15) / reach
    # each column's grain takes the light a little nearer or further, so no edge of a disc shows
    away += ((xs * 7) % 5 - 2) * 0.035
    share = np.select([away < 0.3, away < 0.5, away < 0.72, away < 1], [1.0, 0.72, 0.42, 0.18], 0) * strength
    solid = canvas[..., 3] > 0
    if only is not None:
        solid &= only
    rgb = canvas[..., :3].astype(float)
    lit = rgb + (np.array(colour) * (0.35 + rgb / 255 * 0.9) - rgb * 0.35) * share[..., None]
    canvas[solid, :3] = np.clip(lit, 0, 255).round().astype(np.uint8)[solid]

    return canvas


def picture(canvas):
    return Image.fromarray(canvas)
