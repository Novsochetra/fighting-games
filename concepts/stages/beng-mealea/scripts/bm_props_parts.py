"""Parts many props share: rope drawn tight, a shadow cast on what is behind, moss, a roped crate, a
glazed jar, a sack, a band of lotus petals."""
import numpy as np

from bm_kit_matter import noise
from bm_props_matter import blank, drawn, lay, put
from bm_props_shapes import lined, stone, turned
from bm_props_wood import board, cloth, twist, upright


def shaded(drawing, box, amount=0.22):
    left, top, right, foot = box
    part = drawing.light[max(0, top):max(0, foot), max(0, left):max(0, right)]
    part[:] = np.where(part > 0.13, np.maximum(part - amount, 0.13), part)

    return drawing


def roped(drawing, x, top, foot, ink='rope', thick=2):
    """A rope drawn tight down the face of a thing, and the thin shadow it throws to its right."""
    shaded(drawing, (x + thick, top + 1, x + thick + 1, foot), 0.3)
    shaded(drawing, (x - 1, top + 1, x, foot), 0.14)

    return put(drawing, twist(foot - top, thick).T, ink, x, top)


def girt(drawing, y, left, right, ink='rope', thick=2):
    """A rope or a band round it, level."""
    shaded(drawing, (left, y + thick, right, y + thick + 1))

    return put(drawing, twist(right - left, thick), ink, left, y)


def knot(drawing, x, y, ink='rope'):
    legend = {'o': (ink, 0.9), 'm': (ink, 0.62), 'd': (ink, 0.3), 'k': (ink, 0.0)}

    return lay(drawing, drawn(('.kk.k', 'kokmo', 'kmmdk', '.kmk.', '.d.m.', '.m.d.'), legend), x, y)


def mossed(drawing, seed, share=0.55, deep=3, ink='moss', only=('stone', 'odd_stone')):
    """Moss lying along every top it finds, thick in places, hanging a pixel or two over the edge."""
    height, width = drawing.light.shape
    run = noise((max(width, 16), 16), (5, 16), seed)[0][:width] * 0.5 + 0.5
    for x in range(width):
        solid = np.flatnonzero(~np.isnan(drawing.light[:, x]))
        if not len(solid) or drawing.ink[solid[0], x] not in only or run[x] < 1 - share:
            continue

        thick = 1 + round((run[x] - 1 + share) / share * deep)
        for i, y in enumerate(range(solid[0], min(height, solid[0] + thick + 1))):
            if drawing.ink[y, x] in only:
                drawing.ink[y, x] = ink
                drawing.light[y, x] = (0.72, 0.86, 0.6, 0.42, 0.25)[min(i, 4)] - 0.12 * ((x + seed) % 3 == 0)

    return drawing


def patched(drawing, seed, count, ink='moss', only=('stone', 'odd_stone'), size=3.2):
    """Lichen and moss in small cushions on the face of a stone."""
    random = np.random.default_rng(seed)
    y, x = np.mgrid[0:drawing.height, 0:drawing.width]
    for _ in range(count):
        middle, row = random.uniform(2, drawing.width - 2), random.uniform(2, drawing.height - 2)
        far = np.hypot((x - middle) / size, (y - row) / (size * 0.62)) + random.uniform(-0.25, 0.25, x.shape)
        on = (far < 1) & np.isin(drawing.ink, only) & (drawing.light > 0.13)
        drawing.ink[on] = ink
        drawing.light[on] = np.clip(0.66 - (y[on] - row) * 0.11 - (x[on] - middle) * 0.05, 0.25, 0.86)

    return drawing


def crate(width, height, seed, ink='new_timber', slats=None):
    """Upright boards inside a frame of battens, a nail in each corner."""
    out = blank(width, height)
    count = slats or max(3, (width - 8) // 6)
    edges = np.linspace(3, width - 4, count + 1).round().astype(int)
    for i, (left, right) in enumerate(zip(edges, edges[1:])):
        put(out, upright(board, right - left + 1, height - 6, seed + i, base=0.42 + 0.05 * (i % 2)), ink, left, 3)

    shaded(out, (4, 5, width - 4, 7), 0.16)
    for x, tone in ((0, 0.62), (width - 5, 0.5)):
        put(out, upright(board, 5, height, seed + 21 + x, base=tone), ink, x, 0)

    for y, tone in ((0, 0.66), (height - 6, 0.54)):
        put(out, board(width, 6, seed + 31 + y, base=tone), ink, 0, y)
        for x in (2, width - 3):
            out.light[y + 3, x], out.ink[y + 3, x] = 0.15, 'iron'

    return out


def jar(halves, seed, ink='clay', base=0.5, gloss=0.26, lid=None, bands=()):
    """A thrown jar. `bands` are rows with a pressed line round them; `lid` is a wooden cover's width."""
    face = turned(halves, seed, base, gloss)
    for row in bands:
        inside = face[row] > 0.12
        face[row, inside] -= 0.16
        face[row + 1, inside] = np.minimum(1, face[row + 1, inside] + 0.1)

    out = blank(face.shape[1], face.shape[0] + (3 if lid else 0))
    put(out, face, ink, 0, 3 if lid else 0)
    if lid:
        put(out, lined(np.full((5, lid), 0.62), 1), 'new_timber', (out.width - lid) // 2, 0)
        out.light[1, (out.width - lid) // 2 + 1:(out.width + lid) // 2 - 1] = 0.85

    return out


PETAL = ('dkhhkd', 'khoomk', 'hoommk', 'hoommk', 'hoommk', 'hommdk', 'kmmdkk')
PETAL_LIGHT = dict(k=0.14, h=0.95, o=0.78, m=0.6, d=0.42)


def glazed(drawing, seed, foot, ink):
    """The glaze a jar was dipped in, run down over the bare clay to about the row `foot`."""
    runs = noise((max(drawing.width, 16), 16), (4, 16), seed)[0]
    for x in range(drawing.width):
        reach = foot + round(runs[x] * 5)
        mine = (drawing.ink[:reach, x] == 'clay') & (drawing.light[:reach, x] > 0.1)
        drawing.ink[:reach, x][mine] = ink
        if reach < drawing.height and drawing.light[reach, x] > 0.1:
            drawing.light[reach, x] -= 0.16

    return drawing


def petals(width, seed, ink='stone'):
    """A band of lotus petals between two fillets, the carving that asks for no face."""
    each, tall = len(PETAL[0]), len(PETAL)
    out = blank(width, tall + 4)
    put(out, stone(width, tall + 4, seed, base=0.5, wear=0), ink)
    count = (width - 2) // each
    start = (width - count * each) // 2
    out.light[2:-2, 1:-1] = PETAL_LIGHT['k']
    for left in range(start, start + count * each, each):
        out.light[2:2 + tall, left:left + each] = [[PETAL_LIGHT[letter] for letter in row] for row in PETAL]

    out.light[1, 1:-1], out.light[-2, 1:-1] = 0.88, 0.5

    return out


def draped(drawing, tops, foots, seed, ink='tarp', x=0, y=0, base=0.6, fold=0.16):
    """Cloth laid over what is there: a dark line under its hem, and its shadow under that."""
    face = cloth(tops, foots, seed, base, fold)
    for column, foot in enumerate(foots):
        for under, amount in ((2, 0.3), (3, 0.16)):
            shaded(drawing, (x + column, y + int(foot) + under, x + column + 1, y + int(foot) + under + 1), amount)

    under = blank(face.shape[1], face.shape[0] + 1)
    put(under, face, ink)
    for column, foot in enumerate(foots):
        under.light[int(foot) + 1, column], under.ink[int(foot) + 1, column] = 0.0, ink

    return lay(drawing, under, x, y)
