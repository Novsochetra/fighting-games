"""The hill's wooded side below and behind the stair, from the ordered picture of a forest in three
depths: its sugar palms taken out where they would show twice, its yellow and red brought to this
road's straw and brown, and its line raised and lowered so that it climbs the hill and lets the
valley in."""
from pb_layers_day_kit import LIGHT, Image, art, cut, mirrored, mix, np, rgb
from pb_layers_day_shore import filled

WIDE = 480
# each palm on the picture's columns: its crown's box, then its trunk's
PALMS = [((20, 40, 84, 102), (46, 58, 170)), ((70, 74, 122, 124), (90, 100, 172)), ((298, 68, 350, 120), (322, 334, 168)),
         ((332, 50, 398, 112), (354, 366, 162)), ((380, 90, 428, 134), (398, 409, 158))]


def straw_and_brown(picture):
    values = np.asarray(picture).astype(float).copy()
    light = values[..., :3] @ LIGHT
    red, green, blue = (values[..., i] for i in range(3))
    grades = [
        ((red > 190) & (green > 140) & (blue < 140), '#d8c88a', 0.5),
        ((red > green * 1.35) & (light < 150), '#7d5f45', 0.7),
        ((blue > red * 1.4) & (light > 70), '#7ba3a2', 0.62),
        ((green > blue * 1.6) & (red < 190), '#7c8646', 0.4),
    ]
    for where, colour, share in grades:
        same_light = rgb(colour) * (light / (rgb(colour) @ LIGHT))[..., None]
        values[where, :3] = mix(values[..., :3], same_light, share)[where]

    return np.clip(values, 0, 255).astype(np.uint8)


def boxes_of(palm, wide):
    """The palm's crown and its trunk down to the leaves, as slices of the picture taken `wide`."""
    (left, top, right, bottom), (near, far, foot) = palm
    edges = [round(edge * wide / WIDE) for edge in (top, bottom, left, right, bottom, foot, near, far)]

    return [(slice(*edges[i:i + 2]), slice(*edges[i + 2:i + 4])) for i in (0, 4)]


def forest(palms=(), wide=WIDE):
    """The picture with only the palms whose numbers are given."""
    values = straw_and_brown(art('valley-woods', wide))
    good = np.ones(values.shape[:2], bool)
    for palm in PALMS:
        for box in boxes_of(palm, wide):
            good[box] = False

    shifts = [round(shift * wide / WIDE) for shift in (14, -14, 24, -24, 36, -36, 52, -52)]
    without = filled(values, good, shifts)
    without[~good & (np.arange(values.shape[0])[:, None] < 104 * wide / WIDE)] = 0
    for i in palms:
        for box in boxes_of(PALMS[i], wide):
            without[box] = values[box]

    return without


def hillside(width, line, seams, wide=WIDE):
    """`line` is how far the forest stands up or down by column; `seams` the pictures one after
    another: (palms kept, mirrored)."""
    strips = [forest(palms, wide)[:, ::-1] if turned else forest(palms, wide) for palms, turned in seams]
    whole = np.concatenate(strips, axis=1)[:, :width]
    down = np.interp(np.arange(width), *zip(*line)).round().astype(int)
    out = np.zeros((216, width, 4), np.uint8)
    for x in range(width):
        rows = np.arange(216) - down[x]
        inside = (rows >= 0) & (rows < whole.shape[0])
        out[inside, x] = whole[rows[inside], x]

    return Image.fromarray(out, 'RGBA')


# about where the lit leaves of the picture's nearest trees run: column, row
NEAREST = [(0, 208), (30, 200), (50, 182), (80, 184), (110, 178), (140, 186), (160, 200), (172, 196), (200, 176), (235, 180),
           (250, 196), (262, 216), (285, 200), (300, 206), (318, 204), (345, 200), (362, 206), (380, 200), (400, 190),
           (420, 184), (440, 196), (470, 188), (479, 186)]


def lit_line(values, guide):
    """The upper edge of the trees along `guide`: of all lines that move at most five rows a column,
    the one that keeps to the topmost lit leaves."""
    rows, width = values.shape[:2]
    lit = (values[..., 0] > 150) & (values[..., 1] > 120) & (values[..., 2] < 150)
    away = np.abs(np.arange(rows)[:, None] - np.interp(np.arange(width), *zip(*guide))[None])
    cost = np.where(away < 16, away * 0.12 + np.where(lit & ~np.roll(lit, 1, 0), -3, 1), 1e6)
    came = np.zeros((rows, width), int)

    for x in range(1, width):
        steps = np.stack([np.roll(cost[:, x - 1], step) + abs(step) * 0.35 for step in range(-5, 6)])
        came[:, x] = np.arange(rows) - (steps.argmin(axis=0) - 5)
        cost[:, x] += steps.min(axis=0)

    line = [int(cost[:, -1].argmin())]
    for x in range(width - 1, 0, -1):
        line.append(int(came[line[-1], x]))

    return np.array(line[::-1])


def nearest_trees():
    """The nearest trees of the ordered forest alone, 480 columns, their crowns against nothing."""
    picture = np.asarray(art('valley-woods', WIDE))
    values = straw_and_brown(art('valley-woods', WIDE))
    line = lit_line(picture.astype(int), NEAREST)
    values[np.arange(values.shape[0])[:, None] < line[None]] = 0

    return Image.fromarray(values[170:], 'RGBA')


# where the trunk of each palm goes into the leaves
ROOTS = (152, 165, 161, 155, 150)


def sugar_palm(number, wide=WIDE):
    """One palm of the picture with its trunk down to the leaves it stands in."""
    values = straw_and_brown(art('valley-woods', wide))
    out = np.zeros_like(values)
    crown, trunk = boxes_of(PALMS[number], wide)
    out[crown], out[trunk] = values[crown], values[trunk]
    red, green, blue = (out[trunk][..., i].astype(int) for i in range(3))
    out[trunk][(green >= red - 4) | (blue > red)] = 0
    out[round(ROOTS[number] * wide / WIDE):] = 0

    return cut(Image.fromarray(out, 'RGBA'), (0, 0, wide, out.shape[0]), gap=1)
