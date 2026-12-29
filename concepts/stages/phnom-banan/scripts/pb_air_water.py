"""Phnom Banan's waters: the sheets the engine lays (src/render/scene/flood/flood-art.js and
clear-water/clear-art.js), taken over from Neak Pean's np_water.py into our own colours.

    the plain sheets  the Sangker: olive-jade with straw glints, deep teal under the decks
    river-*           the same, for a zone that asks for it by name
    shrine-*          the rimstone basins and springs: clear teal and mint, little depth
    deep-*            the river under the hill: dark teal with torch streaks and a cold light

    flood-0..3 (512 x 104)  behind the road, row 8 its far edge     flood-back-0..3 (512 x 26)
    clear-line-0..3, clear-meets-0..3 (512 x 16)   clear-depth-0, clear-shore-0 (512 x 104)
"""
import numpy as np

from pb_air_tools import FRAMES, blended, dithered, long_runs, looped, picture, wavy

WIDTH = 512
HEIGHT = 104
LINE = 8
STRAW = (255, 240, 178)

RIVER = {
    'face': [(226, 222, 160), (166, 174, 110), (130, 148, 96)],
    'body': [(116, 138, 88), (98, 124, 84), (78, 108, 78), (60, 92, 72), (44, 76, 66)],
    'tint': [(180, 184, 112), (124, 142, 82), (60, 100, 76), (26, 64, 60)],
    'share': (0.22, 0.74),
    'rays': 0.09,
    'ray': (236, 226, 150),
    'white': STRAW,
    'far': (0.42, (176, 190, 146)),
}
SHRINE = {
    'face': [(226, 248, 230), (150, 216, 192), (108, 190, 172)],
    'body': [(88, 172, 160), (70, 150, 144), (54, 126, 126), (42, 104, 110), (32, 84, 94)],
    'tint': [(164, 238, 208), (96, 198, 178), (38, 134, 132), (20, 96, 106)],
    'share': (0.12, 0.62),
    'rays': 0.15,
    'ray': (206, 248, 222),
    'white': (248, 255, 244),
    'far': (0.24, (188, 224, 204)),
}
DEEP = {
    'face': [(150, 192, 188), (60, 110, 112), (40, 86, 92)],
    'body': [(32, 74, 82), (26, 62, 72), (20, 50, 62), (16, 40, 54), (13, 33, 46)],
    'tint': [(66, 136, 134), (32, 90, 98), (17, 56, 70), (11, 38, 54)],
    'share': (0.40, 0.84),
    'rays': 0.08,
    'ray': (132, 196, 210),
    'white': (214, 242, 238),
    'far': (0.16, (62, 96, 104)),
}
LOOKS = {'': RIVER, 'river-': RIVER, 'shrine-': SHRINE, 'deep-': DEEP}
# the fires lie broken on the dark water: (column, how far down it runs, how wide) each
TORCHES = [(34, 30, 5), (150, 22, 3), (236, 34, 6), (330, 18, 3), (421, 28, 4)]
AMBER = [(236, 168, 82), (196, 118, 58), (140, 84, 52)]


def lay_dashes(colours, spots, frame, tones):
    """Level strokes of light that swell and shrink where they lie: (x, row, half, when) each."""
    for x, row, half, when in spots:
        swing = np.sin(2 * np.pi * frame / FRAMES + when)
        reach = half * (1 + 0.3 * swing)
        across = np.arange(round(x - reach), round(x + reach) + 1) % colours.shape[1]
        if reach >= 1:
            colours[row, across] = tones[row]


def strewn(count, rows, seed, longest):
    """Where strokes lie: in patches, with calm water between them."""
    rng = np.random.default_rng(seed)
    patch = wavy((1, WIDTH), 60, 1, seed + 9)[0]
    found = []
    while len(found) < count:
        x, row = int(rng.integers(WIDTH)), int(rng.choice(rows))
        if rng.random() < 0.5 + 0.55 * patch[x]:
            found.append((x, row, rng.uniform(1.5, longest), rng.uniform(0, 2 * np.pi)))

    return found


def torch_streaks(colours, frame):
    """A fire's long reflection: short amber bars one under another, each sliding on its own."""
    rng = np.random.default_rng(77)
    for x, reach, wide in TORCHES:
        row = LINE + 2
        while row < LINE + reach:
            down = (row - LINE) / reach
            half = max(1, round(wide * (1 - down * 0.5) * rng.uniform(0.4, 1.1)))
            slide = round(2 * np.sin(2 * np.pi * (frame / FRAMES + rng.random())))
            tone = AMBER[0 if down < 0.3 else 1 if down < 0.65 else 2]
            across = np.arange(x - half + slide, x + half + slide + 1) % WIDTH
            colours[row, across] = tone
            row += 2 + int(down * 3)


def behind(name, look, frame, seed=310):
    """The face from its far edge to where the line crosses it, melting into the body under it."""
    tones = np.array([*look['face'][1:], *look['body']], float)
    down = (np.arange(HEIGHT) - LINE)[:, None]
    tone = np.interp(down, [0, 4, 9, 13, 22, 38, 58, 82], [0, 0.7, 1.3, 2, 3, 4, 5, 6])
    lie = 0.34 * wavy((HEIGHT, WIDTH), 46, 2.4, seed) + 0.1 * np.sin(
        2 * np.pi * frame / FRAMES + wavy((HEIGHT, WIDTH), 60, 6, seed + 2) * 4)
    colours = tones[dithered(np.clip(tone + np.broadcast_to(lie, (HEIGHT, WIDTH)), 0, 6), 5)]

    pale = {row: blended(look['face'][1], look['white'], share)
            for row, share in zip(range(LINE + 1, LINE + 11), [0.5, 0.42, 0.4, 0.3, 0.3, 0.2, 0.2, 0.1, 0.1, 0])}
    lay_dashes(colours, strewn(70, list(pale), seed + 30, 9), frame, pale)
    deep = {row: blended(look['face'][2], look['body'][0], (row - LINE) / 14) for row in range(LINE + 3, LINE + 13)}
    lay_dashes(colours, strewn(46, list(deep), seed + 40, 12), frame, deep)

    froth = looped((1, WIDTH), 26, 1, seed + 60, frame / FRAMES)[0]
    lit = long_runs(froth > 0.1, 5)[0]
    colours[LINE] = np.where(lit[:, None], look['face'][0], blended(look['face'][0], look['face'][1], 0.6))
    if name == 'deep-':
        torch_streaks(colours, frame)

    alpha = np.where(np.arange(HEIGHT) >= LINE, 255, 0)[:, None]

    return picture(np.dstack([colours, np.broadcast_to(alpha, (HEIGHT, WIDTH))]))


def far(name, look, frame):
    """The far water has no edge: it comes up out of the painted river behind it in level strokes, few
    and thin at first, closing after ten rows."""
    share, haze = look['far']
    rows = np.asarray(behind(name, look, frame, seed=520)).astype(float)[LINE - 4 : LINE + 22]
    rows[:5] = rows[5]
    rows[..., :3] = blended(rows[..., :3], haze, share)

    height = len(rows)
    lie = wavy((height, WIDTH), 34, 0.9, 530) + 0.35 * looped((height, WIDTH), 26, 1, 531, frame / FRAMES)
    bar = np.interp(np.arange(height)[:, None], [0, 3, 8, 11], [1.3, 0.75, -0.3, -9])
    rows[..., 3] = np.where(long_runs(lie > bar, 5), 255, 0)

    return picture(rows)


def rays(seed, rows=HEIGHT):
    """Sunlight slanting down and to the right through the water, 0..1 on three steps."""
    rng = np.random.default_rng(seed)
    out = np.zeros((rows, WIDTH))
    spots = (np.arange(13) + rng.uniform(0.1, 0.75, 13)) * WIDTH / 13
    for spot in spots:
        wide, reach, strong = rng.uniform(4, 17), rng.uniform(28, 74), rng.uniform(0.45, 1)
        for row in range(2, min(rows, round(reach))):
            left = spot + 0.42 * row
            half = wide * (1 + 0.006 * row)
            across = np.arange(round(left), round(left + half)) % WIDTH
            out[row, across] = np.maximum(out[row, across], strong * (1 - row / reach) ** 0.8)

    return np.ceil(out * 3 - 0.25).clip(0, 3) / 3


# where the water's three clear steps of value end, in rows under the line
STEPS = {'clear-depth': [9, 24, 56], 'clear-shore': [6, 14, 40]}


def ragged(end, seed):
    """Where a step of the depth ends, column by column: level runs of 12 to 40 px that step one to three
    rows up or down of one another, so no change of tone is ruled across the screen."""
    rng = np.random.default_rng(seed)
    out, level, x = np.zeros(WIDTH), 0, 0
    while x < WIDTH:
        run = int(rng.integers(12, 41))
        level = int(rng.choice([to for to in range(-2, 3) if 1 <= abs(to - level) <= 3]))
        out[x : x + run] = end + level
        x += run

    return out


def loose(seed, away, rows):
    """A few short dashes on the rows `rows` of `away` from a step's end."""
    dashes = long_runs(wavy((HEIGHT, WIDTH), 11, 0.6, seed) > 0.95, 3)

    return dashes & (away >= rows[0]) & (away < rows[1])


def depth(look, seed=640, ends=STEPS['clear-depth']):
    """The sheet before the road in three clear steps of value: hardly there on what lies just under the
    line, then the water's own colour, then its deep teal, each step with one broken edge."""
    index = np.zeros((HEIGHT, WIDTH), int)
    for i, end in enumerate(ends):
        away = np.arange(HEIGHT)[:, None] - ragged(end, seed + 13 * i)
        below = (away >= 0) & ~loose(seed + 70 + i, away, (1, 3))
        index[below | loose(seed + 80 + i, away, (-4, -1))] = i + 1

    tints = np.array(look['tint'], float)
    ramp = np.array([tints[0], tints[1], blended(tints[2], tints[3], 0.65), tints[3]])
    least, most = look['share']
    shares = np.array([least * 0.45, *(least + (most - least) * np.array([0.1, 0.6, 1]))])
    colour, share = ramp[index], shares[index]

    light = rays(seed + 5) * look['rays']
    whole = 1 - (1 - share) * (1 - light)
    colour = (colour * (share * (1 - light))[..., None] + np.array(look['ray']) * light[..., None]) / whole[..., None]

    return picture(np.dstack([colour, whole * 255]))


def lay_run(out, tones, rows):
    """A row of the line where its strokes lie: `tones` picks (colour, alpha) by the mask they are in."""
    columns = np.arange(WIDTH)
    for mask, (tone, alpha) in tones:
        out[rows[mask], columns[mask]] = (*tone, alpha)


def line(look, frame, seed=700, height=16):
    """The line in the open: thin broken strokes, long and short, a pixel up or down of one another,
    with calm water between them."""
    out = np.zeros((height, WIDTH, 4))
    turn = frame / FRAMES
    lift = np.round(looped((1, WIDTH), 40, 1, seed, turn)[0] * 0.8).clip(-1, 1).astype(int)
    froth = looped((1, WIDTH), 22, 1, seed + 3, turn)[0] * 0.55 + wavy((1, WIDTH), 36, 1, seed + 5)[0] * 0.75
    white, bright = long_runs(froth > 0.3, 6)[0], long_runs(froth > -0.18, 5)[0]
    calm = ~bright

    top = LINE - lift
    pale, mid = look['face'][0], look['face'][1]
    lay_run(out, [(calm, (mid, 84)), (bright, (pale, 214)), (white, (look['white'], 255))], top)
    lay_run(out, [(bright, (mid, 90)), (white, (mid, 176))], top + 1)

    for row, where, cut, share, part in ((2, calm, 0.2, 150, 11), (3, ~white, 0.62, 104, 13), (5, calm, 0.8, 76, 15)):
        lit = long_runs((looped((1, WIDTH), 20, 1, seed + part, turn)[0] > cut) & where, 4)[0]
        lay_run(out, [(lit, (pale if row == 2 else mid, share))], np.full(WIDTH, LINE + row))

    return picture(out)


def line_at_things(look, frame, seed=740, height=16):
    """The line where stone, wood or a hull stands in it: darker than the open, stepped and broken, with
    a short glint here and there, and the wet shade it leaves on the thing just over it."""
    out = np.zeros((height, WIDTH, 4))
    turn = frame / FRAMES
    lift = np.round(looped((1, WIDTH), 13, 1, seed, turn)[0] * 0.9).clip(-1, 1).astype(int)
    lie = looped((1, WIDTH), 15, 1, seed + 3, turn)[0] * 0.5 + wavy((1, WIDTH), 19, 1, seed + 5)[0] * 0.8
    dark, mid = look['body'][2], look['face'][2]
    pale = blended(look['face'][1], look['face'][0], 0.45)

    top = LINE - lift
    there, light = long_runs(lie > 0.12, 4)[0], long_runs(lie > 0.78, 3)[0]
    everywhere = np.ones(WIDTH, bool)
    lay_run(out, [(everywhere, (look['body'][4], 92))], top - 1)
    lay_run(out, [(everywhere, (dark, 176)), (there, (mid, 176)), (light, (pale, 236))], top)
    lay_run(out, [(everywhere, (dark, 72)), (there, (dark, 120))], top + 1)

    return picture(out)


def build():
    out = {}
    for start, look in LOOKS.items():
        out[f'{start}clear-depth-0'] = depth(look)
        out[f'{start}clear-shore-0'] = depth(look, 660, STEPS['clear-shore'])
        for frame in range(FRAMES):
            out[f'{start}flood-{frame}'] = behind(start, look, frame)
            out[f'{start}flood-back-{frame}'] = far(start, look, frame)
            out[f'{start}clear-line-{frame}'] = line(look, frame)
            out[f'{start}clear-meets-{frame}'] = line_at_things(look, frame)

    return out
