"""What grows over the village's roofs."""
from pd_zone_village_matter import box, lay, letters

LEAF = [(30, 50, 40), (50, 82, 48), (84, 118, 58), (128, 154, 78)]


def stem(canvas, path):
    """The vine's own stalk from leaf to leaf, thin and dark, with a little sag between them."""
    for (x0, y0), (x1, y1) in zip(path, path[1:]):
        steps = max(abs(x1 - x0), abs(y1 - y0), 1)
        for i in range(steps):
            x, y = round(x0 + (x1 - x0) * i / steps), round(y0 + (y1 - y0) * i / steps)
            canvas[y + (steps // 3 < i < 2 * steps // 3), x + 1] = (*LEAF[1], 255)


def vine(canvas, path, rng, fruit=()):
    """A gourd vine over a roof: leaves in twos and threes along its way, light on their upper left,
    and the gourds it carries."""
    for x, y in path:
        for _ in range(int(rng.integers(1, 4))):
            left, top = x + int(rng.integers(-4, 5)), y + int(rng.integers(-2, 3))
            for row, (start, end) in enumerate(((1, 3), (0, 4), (0, 4), (1, 3))):
                level = max(0, 3 - row - int(rng.integers(0, 2)))
                box(canvas, left + start, top + row, left + end, top + row + 1, LEAF[level])
            box(canvas, left + 1, top + 4, left + 4, top + 5, LEAF[0])
    for x, y in fruit:
        lay(canvas, letters(PUMPKIN, PUMPKIN_INKS), x, y)

    return canvas


PUMPKIN = ['...g....', '..kgkk..', '.klmmmk.', 'klmmdmdk', 'kmmdmddk', 'kmddmdsk', '.kddsdk.', '..kkkk..']
PUMPKIN_INKS = {'k': (52, 34, 26), 'g': (84, 118, 58), 'l': (238, 196, 104), 'm': (214, 152, 66), 'd': (178, 112, 50), 's': (124, 74, 42)}


GOURD = ['...g...', '..kgk..', '..klk..', '..kmk..', '.klmdk.', 'klmmmdk', 'klmmmdk', 'kmmmddk', '.kdddk.', '..kkk..']
GOURD_INKS = {'k': (38, 44, 30), 'g': (84, 118, 58), 'l': (206, 212, 150), 'm': (158, 172, 100), 'd': (104, 124, 70)}


def moss(canvas, rng, spots):
    """Cushions of moss on wet straw, each lit along its top."""
    for x, y, wide in spots:
        for i in range(wide):
            tall = 1 + round(2.2 * (1 - abs(2 * i / max(1, wide - 1) - 1)) + rng.uniform(-0.6, 0.6))
            for row in range(max(1, tall)):
                if 0 <= x + i < canvas.shape[1] and canvas[min(y + row, canvas.shape[0] - 1), x + i, 3]:
                    canvas[y + row, x + i] = (*LEAF[3 if row == 0 and i % 3 else 2 if row == 0 else 1], 255)
