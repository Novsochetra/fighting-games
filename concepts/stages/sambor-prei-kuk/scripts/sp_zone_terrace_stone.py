"""The Lion Terrace's stone, drawn by hand pixel by pixel for its own pieces (sp_zone_terrace_*.py): a
paint box in world pixels, and the dressed blocks, chips, cracks, moss, roots and ferns of a temple
platform that stands in its own shade under the noon sun, lit from the upper left.
"""
import numpy as np

# pale stone in the sun down to the blue-teal of its shade, never black
STONE = [(250, 238, 204), (232, 214, 176), (210, 192, 158), (184, 170, 144), (156, 150, 134),
         (114, 132, 132), (82, 108, 118), (58, 84, 98), (40, 62, 76), (28, 44, 56)]
# a block here and there of the warmer laterite the terrace was patched with
WARM = [(222, 188, 146), (198, 160, 122), (170, 136, 110), (138, 110, 96)]
MOSS = [(164, 162, 100), (128, 132, 76), (94, 106, 62), (66, 80, 54)]
LICHEN = [(206, 154, 84), (174, 116, 64)]
ROOT = [(186, 164, 130), (146, 124, 100), (108, 90, 78), (72, 62, 60)]
FROND = [(176, 176, 108), (138, 146, 82), (100, 114, 66)]
DRY = [(214, 184, 112), (184, 150, 84), (150, 116, 70)]


class Paint:
    """RGBA in world pixels: `x0`, `y0` is the world spot of its top left pixel"""

    def __init__(self, width, height, x0=0, y0=0):
        self.values = np.zeros((height, width, 4), np.uint8)
        self.x0, self.y0 = x0, y0

    def inside(self, x, y):
        return 0 <= x - self.x0 < self.values.shape[1] and 0 <= y - self.y0 < self.values.shape[0]

    def put(self, x, y, colour, alpha=255):
        if self.inside(x, y):
            self.values[y - self.y0, x - self.x0] = (*colour, alpha)

    def solid(self, x, y):
        return self.inside(x, y) and self.values[y - self.y0, x - self.x0, 3] > 0

    def tone(self, x, y):
        return tuple(int(v) for v in self.values[y - self.y0, x - self.x0, :3])

    def rect(self, x, y, width, height, colour):
        for row in range(y, y + height):
            for column in range(x, x + width):
                self.put(column, row, colour)

    def over(self, x, y, colour, alpha):
        """a shade or a glow laid over what is there"""
        if not self.solid(x, y):
            return

        mixed = [round(a + (b - a) * alpha) for a, b in zip(self.tone(x, y), colour)]
        self.put(x, y, mixed)


def block(paint, x, y, width, height, ramp, rng, base=4):
    """one dressed stone: lit along its top and left, blue-teal along its foot and right, its worn
    corners and its joint (the last row and column) dark; `base` the ramp step of its face"""
    ramp = list(ramp) + [ramp[-1]] * 4
    for row in range(height - 1):
        for column in range(width - 1):
            step = base + (row > (height - 1) * 0.6)
            if row == 0 or column == 0:
                step = base - 2 if row == 0 else base - 1
            elif row == height - 2 or column == width - 2:
                step = base + 2

            paint.put(x + column, y + row, ramp[step])

    for row in range(height):
        paint.put(x + width - 1, y + row, ramp[base + 4])

    for column in range(width):
        paint.put(x + column, y + height - 1, ramp[base + 4])

    for column, row in ((0, 0), (width - 2, 0), (0, height - 2), (width - 2, height - 2)):
        if rng.random() < 0.6:
            paint.put(x + column, y + row, ramp[base + 3])

    pitted(paint, x, y, width, height, ramp, rng, base)


def pitted(paint, x, y, width, height, ramp, rng, base):
    """weather in the face of a stone: short pits with a lit lip over each"""
    for _ in range(max(1, width * height // 40)):
        column, row = int(rng.integers(2, max(3, width - 3))), int(rng.integers(2, max(3, height - 2)))
        if row >= height - 2:
            continue

        run = int(rng.integers(1, 4))
        for i in range(run):
            paint.put(x + column + i, y + row, ramp[base + 2])
            paint.put(x + column + i, y + row - 1, ramp[base - 1])


def crack(paint, x, y, length, rng, ramp=STONE, lean=1):
    """a crack wandering down a face, its upper left edge catching the light"""
    for _ in range(length):
        if paint.solid(x, y):
            paint.put(x, y, ramp[8])
            if paint.solid(x - 1, y) and paint.tone(x - 1, y) != ramp[8]:
                paint.put(x - 1, y, ramp[2])

        y += 1
        x += int(rng.choice([0, 0, lean]))


def moss(paint, x, y, width, rng, hang=3):
    """a cushion of moss on a ledge, a few strands of it over the lip"""
    for column in range(width):
        if not paint.solid(x + column, y):
            continue

        edge = column in (0, width - 1)
        paint.put(x + column, y - (0 if edge else int(rng.random() < 0.5)), MOSS[1 if edge else 0])
        paint.put(x + column, y + 1, MOSS[2])
        for row in range(int(rng.integers(0, hang + 1)) if not edge else 0):
            paint.put(x + column, y + 2 + row, MOSS[3 if row else 2])


def lichen(paint, x, y, rng, spots=3):
    for _ in range(spots):
        column, row = x + int(rng.integers(-3, 4)), y + int(rng.integers(-1, 2))
        if paint.solid(column, row):
            paint.put(column, row, LICHEN[int(rng.random() < 0.4)])
