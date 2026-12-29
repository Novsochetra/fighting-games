"""Bamboo: poles that stand, lie and lean, each lit along its left or its upper side, ringed at its nodes,
lashed with dark cord; the cut ends of poles; weed where they stand in water. A sheet is a pair of arrays,
tones (NaN clear) and `kind`, which ramp a pixel's tone is of. Columns go round."""
import numpy as np

# how the light falls across a pole, from its lit side to its dark one, by how thick it is
ROUND = {1: (4.6,), 2: (5.6, 3.0), 3: (5.8, 4.7, 2.4), 4: (5.3, 6.1, 4.3, 2.2), 5: (4.9, 6.4, 5.3, 3.8, 2.0), 6: (4.6, 6.2, 6.0, 4.8, 3.4, 1.8)}


def blank(size):
    return dict(tones=np.full((size[1], size[0]), np.nan), kind=np.zeros((size[1], size[0]), int))


def put(sheet, spot, tone, kind):
    x, y = spot
    height, width = sheet['tones'].shape
    if 0 <= y < height:
        place = int(y), int(x) % width
        sheet['tones'][place], sheet['kind'][place] = max(0, tone), kind


def nodes(long, random, apart=(11, 23)):
    """How far each ring of a pole lies from its end."""
    out, step = [], int(random.integers(2, apart[1]))
    while step < long - 2:
        out.append(step)
        step += int(random.integers(*apart))

    return out


def ring(step, rings):
    """Darker in the ring itself, lighter just after it."""
    return -1.9 if step in rings else 1.1 if step - 1 in rings else 0


def pole(sheet, ends, spec, random):
    """A pole from one end to the other, as (x, y) pairs: `spec` is its thickness, its tone, its ramp. A
    steep one is lit on its left, one that lies on its upper side."""
    (x0, y0), (x1, y1) = ends
    thick, tone, kind = spec
    steep = abs(y1 - y0) >= abs(x1 - x0)
    long = int(max(abs(y1 - y0), abs(x1 - x0)))
    rings, slow = nodes(long, random), random.uniform(0, 6)
    for step in range(long + 1):
        share = step / max(1, long)
        x, y = round(x0 + (x1 - x0) * share), round(y0 + (y1 - y0) * share)
        along = tone + ring(step, rings) + 0.45 * np.sin(step * 0.21 + slow)
        for i, light in enumerate(ROUND[thick]):
            put(sheet, (x + i, y) if steep else (x, y + i), light + along, kind)


# where a cut end is hollow, by how wide it is: low on its right, so its rim is thick where the light is
HOLLOW = {4: ((1, 1), (2, 1), (1, 2), (2, 2)), 5: ((2, 2), (3, 2), (2, 3), (3, 3), (1, 2), (2, 1))}


def cut_end(sheet, spot, wide, tone, kind=0):
    """The end of a pole that points at us: its rim, the dark in the middle of it."""
    x, y = spot
    middle = (wide - 1) / 2
    for down in range(wide):
        for across in range(wide):
            if np.hypot(across - middle, down - middle) > wide / 2 + 0.05:
                continue

            lit = 1.3 if across + down < middle * 1.6 else -1.2 if across + down > middle * 2.6 else 0
            put(sheet, (x + across, y + down), 0.8 if (across, down) in HOLLOW[wide] else tone + lit, kind)


def lashing(sheet, box, random, cord=2, tail=0):
    """Cord wound round whatever lies in `box` (left, top, wide, tall), its turns told apart by the light
    on each, one end of it left loose."""
    left, top, wide, tall = box
    lean = int(random.integers(0, 2))
    for y in range(tall):
        for x in range(wide):
            turn = (x + (y * lean) // 2) % 2 if tall > wide else (y + (x * lean) // 2) % 2
            edge = 1 if x == 0 or y == 0 else -0.8 if x == wide - 1 or y == tall - 1 else 0
            put(sheet, (left + x, top + y), (3.8 if turn == 0 else 1.6) + edge, cord)
    for step in range(tail):
        put(sheet, (left + wide // 2 + (step > tail // 2), top + tall + step), 3.6 - step * 0.35, cord)


def cross(sheet, spot, random, cord=2):
    """Where two poles cross: the cord goes over them both ways."""
    x, y = spot
    for step in range(-2, 4):
        for slip in (0, 1):
            put(sheet, (x + step + slip, y + step), 4.4 - slip * 1.6, cord)
            put(sheet, (x + 1 - step + slip, y + step), 3.9 - slip * 1.6, cord)
    for step in range(int(random.integers(0, 4))):
        put(sheet, (x + 3, y + 4 + step), 3.2 - step * 0.4, cord)


def sag(sheet, ends, deep, tone, kind=2):
    """A rope that hangs between two points."""
    (x0, y0), (x1, y1) = ends
    count = int(abs(x1 - x0))
    before = None
    for step in range(count + 1):
        share = step / count
        y = round(y0 + (y1 - y0) * share + deep * 4 * share * (1 - share))
        for row in range(min(before if before is not None else y, y), max(before if before is not None else y, y) + 1):
            put(sheet, (x0 + step, row), tone - 1.2 * share, kind)
        before = y


def weeds(sheet, spot, long, random, kind=4):
    """Weed round a pole's foot: wisps that hang from the line the water keeps."""
    x, y = spot
    for i in range(int(random.integers(3, 6))):
        column, far = x + int(random.integers(-1, 6)), int(long * random.uniform(0.4, 1))
        for step in range(far):
            put(sheet, (column + round(np.sin(step * 0.7 + i) * 0.7), y + step), 5.4 - 4.2 * step / far - (i % 2), kind)
