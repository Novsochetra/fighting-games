"""The roof camp's water jars: thrown, so rings run round them, and dipped in glaze, so it ends in drips over
the bare clay."""
import numpy as np

from bm_kit_matter import noise
from bm_props_matter import blank, drawn, lay, put
from bm_props_parts import shaded
from bm_props_shapes import ringed

FRONT = (8.5, 9.5, 9, 7.5, 7, 7.5, 9, 10.5, 11.7, 12.6, 13.2, 13.6, 13.9, 14, 14, 13.9, 13.7, 13.4, 13, 12.6, 12.1, 11.6, 11,
         10.4, 9.8, 9.2, 8.7, 8.2, 7.8, 7.6, 7.6)
# broad in the shoulder, so it stands out behind both of the necks before it
REAR = (8, 9, 8.6, 7, 6.6, 7.2, 10, 13, 15.2, 16.8, 17.8, 18.4, 18.8, 19, *[19] * 10, *np.linspace(18.6, 10, 16))
# a wooden cover with its knob, its straw sticking out under it
COVER = ('........kkk........', '.......khhok.......', '...kkkkkoookkkkk...', '.kkhhhhhhoooooookk.', 'khhhooooooooooommdk', '.ksrsrrsrsrrsrsrsk.',
         '..s.r..s..s.r..s...')
# half a coconut on a stick, hooked over the rim
LADLE = ('......kk', '.....koo', '.....kok', '....kok.', '....kok.', '...kok..', '...kok..', '..kok...', 'kkkok...', 'khhhk...',
         'khook...', '.kkk....')
WOOD_INKS = dict(k=('new_timber', 0.0), h=('new_timber', 0.9), o=('new_timber', 0.68), m=('new_timber', 0.46), d=('new_timber', 0.3),
                 s=('straw', 0.9), r=('straw', 0.55))


def round_of(halves):
    """Each pixel's row, its place across the jar (-1 to 1), and its row on a ring that goes round it: the
    front of a ring hangs lower than its ends."""
    widest = int(np.ceil(max(halves)))
    y, x = np.mgrid[0:len(halves), 0:widest * 2]
    across = (x + 0.5 - widest) / np.asarray(halves, float)[:, None]

    return y, across, y - 2.4 * np.sqrt(np.clip(1 - across ** 2, 0, 1))


def belly_light(halves, base, seed):
    """Light on a round belly: its brightest place up on the left, the shade bending round under it, a
    little light come back along its right side."""
    y, across, _ = round_of(halves)
    down = y / len(halves)
    turned_away = np.hypot((across + 0.42) * 0.86, (down - 0.34) * 1.15)
    light = base + 0.3 - turned_away * 0.52
    light = np.where(across > 0.86, light + 0.1, light)
    rough = noise((max(across.shape[1], 16), max(len(halves), 16)), (6, 3), seed)[:len(halves), :across.shape[1]]

    return light + rough * 0.06


def thrown(light, ring, rows):
    """The potter's fingers: a shallow groove round it, the lip under it lit."""
    for row in rows:
        light = np.where(np.abs(ring - row) < 0.5, light - 0.13, np.where(np.abs(ring - row - 1) < 0.5, light + 0.08, light))

    return light


def dipped(ring, across, line, drips):
    """What is under the glaze: down to a ring, and in a few places a drip further, round at its end."""
    foot = np.full(across.shape, float(line))
    for middle, long in drips:
        near = np.abs(across - middle) * 7
        foot = np.maximum(foot, line + long * np.sqrt(np.clip(1 - near ** 2, 0, 1)))

    return ring < foot


def glazed_jar(halves, seed, glaze, line, drips, base=0.54, gloss=0.3, rings=(8, 11)):
    _, across, ring = round_of(halves)
    light = thrown(belly_light(halves, base, seed), ring, (*rings, line + 7, line + 10))
    under = dipped(ring, across, line, drips)
    edge = ~under & dipped(ring - 1, across, line, drips)
    light = np.where(edge, light - 0.2, light)
    window = under & (np.abs(across + 0.46) < 0.13) & (ring > 5) & (ring < 11.5)
    light = np.where(window, light + gloss, light)
    light[:2] += 0.12
    light[3] -= 0.16

    out = blank(across.shape[1], len(halves))
    face = ringed(np.where(np.abs(across) <= 1, np.clip(light, 0.16, 1), np.nan))
    put(out, face, 'clay')
    out.ink[under & ~np.isnan(face)] = glaze

    return out


def water_jars():
    """Three that catch the roof's rain: a cover on one, a ladle hung in another, the tall one behind."""
    out = blank(52, 41)
    lay(out, glazed_jar(REAR, 5, 'bronze', 20, ((0.1, 3), (-0.5, 2)), base=0.37, gloss=0.14, rings=(9, 12)), 7, 1)
    shaded(out, (7, 13, 46, 41), 0.14)
    jars = (
        (0, 'iron', 15, ((-0.62, 3), (-0.2, 5.4), (0.24, 2.4), (0.66, 4.4)), 0.56),
        (24, 'bronze', 17, ((-0.5, 4.6), (0.02, 2.4), (0.4, 5), (0.78, 2)), 0.53),
    )
    for x, glaze, line, drips, base in jars:
        lay(out, glazed_jar(FRONT, 7 + x, glaze, line, drips, base), x, 41 - len(FRONT))

    lay(out, drawn(COVER, WOOD_INKS), 4, 5)

    return lay(out, drawn(LADLE, WOOD_INKS), 41, 2)
