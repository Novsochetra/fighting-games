"""What the dressing of the four eclipse zones shares: cuts of the paintings at the game's size,
the ramps the code-drawn pieces are painted in, and the few brushes (stone, timber, rope, flame).
Light always comes from the upper left.
"""
import random

import numpy as np
from PIL import Image, ImageDraw

from bc_art import MISSION, painting, pieces, trimmed
from bc_fit import folded, onto, palette_of, shrunk

GIVEN = MISSION / 'chatgpt'

OUT = (14, 14, 28)
# darkest first; five or six tones each, the darkest the outline
RAMPS = {
    'timber': [OUT, (52, 32, 32), (90, 50, 40), (132, 76, 52), (172, 110, 72), (206, 150, 98)],
    'gallery': [(16, 25, 37), (40, 68, 74), (76, 100, 96), (122, 134, 116), (176, 172, 142), (232, 226, 194)],
    'yard': [(10, 18, 34), (48, 64, 88), (92, 104, 106), (146, 138, 112), (194, 188, 150), (236, 232, 200)],
    'heart': [(10, 20, 28), (28, 50, 54), (52, 76, 66), (88, 108, 82), (132, 146, 104), (192, 196, 148)],
    'root': [(22, 30, 36), (58, 70, 70), (104, 114, 102), (150, 156, 134), (196, 196, 166), (236, 230, 196)],
    'rope': [(24, 18, 22), (78, 48, 34), (130, 88, 50), (182, 134, 76), (224, 186, 118), (248, 224, 164)],
    'moss': [(12, 26, 28), (28, 52, 40), (56, 82, 44), (92, 112, 52), (134, 146, 70), (186, 186, 104)],
    'leaf': [(20, 18, 24), (82, 42, 26), (134, 72, 30), (182, 110, 38), (222, 158, 58), (246, 204, 100)],
    'sand': [(52, 62, 84), (102, 108, 106), (152, 140, 112), (194, 182, 138), (228, 216, 168), (248, 242, 206)],
    'bronze': [OUT, (24, 56, 62), (64, 82, 70), (122, 104, 66), (188, 152, 84), (244, 218, 142)],
    'flame': [(128, 38, 22), (196, 66, 22), (236, 122, 26), (255, 182, 52), (255, 232, 140), (255, 250, 214)],
    'water': [(18, 48, 62), (30, 82, 96), (52, 122, 128), (100, 170, 164), (166, 214, 196), (232, 250, 232)],
    'honey': [(24, 20, 30), (78, 56, 48), (128, 94, 62), (178, 138, 84), (220, 186, 120), (248, 228, 170)],
    'cloth': [(24, 18, 28), (86, 40, 30), (140, 92, 52), (184, 140, 84), (214, 178, 114), (242, 218, 158)],
}


def cut(name, index=0, width=None):
    """The index-th thing of a painting on its own pixels (or `width` pixels across)."""
    return pieces(painting(name, width=width))[index]


def given(name, width=None):
    """A picture the lead ordered, copied to chatgpt/, cleaned to the game's pixels."""
    return trimmed(painting(str(GIVEN / f'{name}.png'), width=width))


def small(piece, scale, colours=16):
    """A painted thing brought down to the size a hero of 30 w asks for, whole colours only."""
    flat = folded(piece, colours)
    if scale >= 0.999:
        return flat

    return trimmed(shrunk(flat, width=max(1, round(piece.width * scale))))


def blank(width, height):
    return Image.new('RGBA', (width, height))


def put(canvas, piece, x, y):
    canvas.alpha_composite(piece, (x, y), (0, 0))

    return canvas


def stand(canvas, piece, x, foot):
    """Lays a piece with its left edge at x and its last row on row `foot - 1`."""
    top = foot - piece.height
    canvas.alpha_composite(piece, (max(x, 0), max(top, 0)), (max(-x, 0), max(-top, 0)))

    return canvas


def flipped(piece):
    return piece.transpose(Image.FLIP_LEFT_RIGHT)


def rows_of(piece, wanted, band):
    """The piece `wanted` rows tall: rows are dropped from, or repeated in, the plain band
    (first row, last row) only, so its head and foot stay as painted."""
    values = np.asarray(piece)
    low, high = band
    spare = list(range(low, high))
    missing = wanted - piece.height
    if missing < 0:
        gone = set(spare[len(spare) // 2 + missing // 2:len(spare) // 2 + missing // 2 - missing])
        keep = [row for row in range(piece.height) if row not in gone]
    else:
        more = [spare[i % len(spare)] for i in range(missing)]
        keep = sorted([*range(piece.height), *more])

    return Image.fromarray(values[keep], 'RGBA')


def cols_of(piece, wanted, band):
    turned = piece.transpose(Image.TRANSPOSE)

    return rows_of(turned, wanted, band).transpose(Image.TRANSPOSE)


def luma(rgb):
    return rgb @ np.array([0.3, 0.59, 0.11])


def reramp(piece, ramp, stops=None):
    """Repaints a cut in one of the ramps by the brightness of what was painted."""
    values = np.asarray(piece.convert('RGBA')).copy()
    solid = values[..., 3] > 0
    light = luma(values[..., :3].astype(float))
    stops = stops or np.percentile(light[solid], [14, 34, 56, 78, 93])
    tone = np.searchsorted(stops, light)
    colours = np.array(RAMPS[ramp], np.uint8)
    values[solid, :3] = colours[np.clip(tone, 0, 5)][solid]

    return Image.fromarray(values, 'RGBA')


def only(piece, keep):
    """The pixels whose colour passes `keep(red, green, blue)`; the rest cleared."""
    values = np.asarray(piece.convert('RGBA')).copy()
    red, green, blue = [values[..., i].astype(int) for i in range(3)]
    values[~keep(red, green, blue)] = 0

    return Image.fromarray(values, 'RGBA')


def outlined(piece, colour=OUT):
    """A one pixel dark edge round a drawn thing, never under its last row."""
    wide = blank(piece.width + 2, piece.height + 1)
    wide.alpha_composite(piece, (1, 1))
    values = np.asarray(wide).copy()
    solid = values[..., 3] > 0
    near = np.zeros_like(solid)
    near[1:] |= solid[:-1]
    near[:-1] |= solid[1:]
    near[:, 1:] |= solid[:, :-1]
    near[:, :-1] |= solid[:, 1:]
    values[near & ~solid] = (*colour, 255)

    return Image.fromarray(values, 'RGBA')


def capped(frames, colours=16):
    """All frames of a piece in one palette of at most `colours`."""
    seen = {colour for frame in frames for _, colour in frame.getcolors(65536) if colour[3]}
    if len(seen) <= colours:
        return frames

    palette = palette_of(frames, colours)

    return [onto(frame, palette) for frame in frames]


class Brush:
    """Draws in one ramp on its own picture; `tone` counts from the dark end."""

    def __init__(self, width, height, ramp, seed=1):
        self.image = blank(width, height)
        self.pen = ImageDraw.Draw(self.image)
        self.ramp = RAMPS[ramp]
        self.dice = random.Random(seed)

    def colour(self, tone):
        return (*self.ramp[max(0, min(5, tone))], 255)

    def rect(self, x0, y0, x1, y1, tone):
        if x1 >= x0 and y1 >= y0:
            self.pen.rectangle([x0, y0, x1, y1], fill=self.colour(tone))

    def dot(self, x, y, tone):
        self.rect(x, y, x, y, tone)

    def line(self, points, tone, width=1):
        self.pen.line(points, fill=self.colour(tone), width=width)

    def poly(self, points, tone):
        self.pen.polygon(points, fill=self.colour(tone))

    def oval(self, box, tone):
        self.pen.ellipse(box, fill=self.colour(tone))

    def stone(self, x0, y0, x1, y1, base=3, wear=True):
        """A dressed block: outline, lit top and left edge, shaded foot and right side."""
        self.rect(x0, y0, x1, y1, 0)
        self.rect(x0 + 1, y0 + 1, x1 - 1, y1 - 1, base)
        self.rect(x0 + 1, y0 + 1, x1 - 2, y0 + 1, base + 2)
        self.rect(x0 + 1, y0 + 2, x0 + 1, y1 - 2, base + 1)
        self.rect(x1 - 1, y0 + 2, x1 - 1, y1 - 1, base - 2)
        self.rect(x0 + 2, y1 - 1, x1 - 1, y1 - 1, base - 1)
        if wear:
            self.worn(x0 + 2, y0 + 2, x1 - 3, y1 - 2, base)

    def worn(self, x0, y0, x1, y1, base):
        if x1 < x0 or y1 < y0:
            return

        for _ in range((x1 - x0 + 1) * (y1 - y0 + 1) // 14):
            x, y = self.dice.randint(x0, x1), self.dice.randint(y0, y1)
            tone = self.dice.choice((base - 1, base - 1, base + 1))
            self.rect(x, y, min(x1, x + self.dice.randint(0, 2)), y, tone)

    def timber(self, x0, y0, x1, y1, upright=True, base=3):
        """A squared post or beam, its grain along it."""
        self.rect(x0, y0, x1, y1, 0)
        self.rect(x0 + 1, y0 + 1, x1 - 1, y1 - 1, base)
        if upright:
            self.rect(x0 + 1, y0 + 1, x0 + 1, y1 - 1, base + 2)
            self.rect(x1 - 1, y0 + 1, x1 - 1, y1 - 1, base - 1)
        else:
            self.rect(x0 + 1, y0 + 1, x1 - 1, y0 + 1, base + 2)
            self.rect(x0 + 1, y1 - 1, x1 - 1, y1 - 1, base - 1)

        self.grain(x0 + 2, y0 + 2, x1 - 2, y1 - 2, upright, base)

    def grain(self, x0, y0, x1, y1, upright, base):
        if x1 < x0 or y1 < y0:
            return

        for _ in range((x1 - x0 + 1) * (y1 - y0 + 1) // 9):
            x, y = self.dice.randint(x0, x1), self.dice.randint(y0, y1)
            run = self.dice.randint(1, 4)
            tone = self.dice.choice((base - 1, base - 1, base + 1))
            self.rect(x, y, x if upright else min(x1, x + run), min(y1, y + run) if upright else y, tone)

    def rope(self, points, width=2):
        """A twisted rope along straight stretches."""
        for (ax, ay), (bx, by) in zip(points, points[1:]):
            steps = max(abs(bx - ax), abs(by - ay), 1)
            for i in range(steps + 1):
                x, y = round(ax + (bx - ax) * i / steps), round(ay + (by - ay) * i / steps)
                tone = 4 if i % 3 == 0 else 3 if i % 3 == 1 else 2
                self.rect(x, y, x + width - 1, y, tone)

    def lashing(self, x0, y0, x1, turns=4):
        for i in range(turns):
            y = y0 + i * 2
            self.rect(x0, y, x1, y, 4 if i % 2 == 0 else 3)
            self.rect(x0, y + 1, x1, y + 1, 1)


FLAMES = (
    ('..#..', '..#..', '.#o#.', '.oyo.', '#oyo#', '.#o#.'),
    ('.....', '.#...', '.o#..', '.oyo.', '#oyy#', '.#o#.'),
    ('...#.', '..#o.', '..yo.', '.oyo.', '#yyo#', '.#o#.'),
    ('.....', '..#..', '.#o..', '#oyo.', '#oyo#', '.#o#.'),
)
FLAME_TONES = {'#': 1, 'o': 3, 'y': 5}


def flame(frame, big=False):
    """A small flame, 5 x 6 (10 x 12 doubled is never used: a big one is drawn 7 wide)."""
    shape = FLAMES[frame % 4]
    brush = Brush(5, 6, 'flame')
    for y, line in enumerate(shape):
        for x, mark in enumerate(line):
            if mark in FLAME_TONES:
                brush.dot(x, y, FLAME_TONES[mark])

    if not big:
        return brush.image

    wide = blank(9, 11)
    lean = (0, -1, 1, 0)[frame % 4]
    tongue = Brush(9, 11, 'flame')
    tongue.poly([(4 + lean, 0), (7, 5), (8, 8), (6, 10), (2, 10), (0, 8), (1, 5)], 1)
    tongue.poly([(4 + lean, 2), (6, 6), (6, 9), (2, 9), (2, 6)], 3)
    tongue.poly([(4, 5), (5, 8), (4, 9), (3, 8)], 5)
    put(wide, tongue.image, 0, 0)

    return wide
