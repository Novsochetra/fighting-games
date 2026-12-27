"""The light of the Fallen Galleries that lives: the breath of the beam in the split (`fx/split-ray`), which lies as added light
over the painted one, the gold strokes on the water before the split and under the lamp (`gleam-split`, `gleam-oil`), and the
pillars of the two halls in it (`gleam-west`, `gleam-east`).

    ~/flux3-env/bin/python pk_hall_painted_light.py
"""
import numpy as np

from pk_sheet import onto, palette_of
from pk_wall_painted_cut import LUMA, lay_on, painting
from pk_wall_painted_save import save
from pk_wall_painted_stones import parts
from pk_wall_painted_tones import calmed

SCENE = 'gal-scene'
# the painting lies so many rows lower on the screen; its first column is this offset of the zone
LOWER, FIRST = 6, 283

# the beam in the painting, from its head to the pedestal's top. Left of the first line and right of the second is none of it:
# (column at the first row, at the last)
BEAM, LEFT_OF, RIGHT_OF = (228, 102, 258, 168), (254, 228), (256, 250)
# beside it only the dark wall of the split; higher up its edge is there
DARK, DARK_FROM = slice(257, 261), 112
# the light falls on the pedestal's top as well: so many rows more
ON_THE_TOP = 4
# how much of the beam's own light breathes, in how many flat tones, and what is too faint to be one
BREATH, TONES, FAINTEST = 0.24, 4, 24

# where the strokes stand in the painting, how much lighter than the dark water between them they are, and how many columns to
# the right they stand here, under the lamp of the game
GLEAMS = {'gleam-split': ((222, 191, 268, 209), 52, 0), 'gleam-oil': ((324, 193, 346, 211), 34, 5)}
# what stands over the water as it shows it, the heap, the pillars, the window and the tower's feet: from which column of the
# painting to which, and the column of the screen each begins at. Their first and last row, and how much lighter than the water
# they are
HALLS = {
    'gleam-west': ((20, 95, 32), (96, 120, 100), (124, 162, 127), (168, 190, 167), (196, 214, 196)),
    'gleam-east': ((270, 292, 272), (293, 314, 303), (353, 373, 351)),
}
SHOWN, FAINT = (191, 211), 11
# a stroke is at least so many pixels
STROKE = 3
COLOURS = 20
# the gold strokes rock to and fro, those of the next rows a little later: by how many columns, so many rows at once, how much
# later, frame after frame
GOLD_ROCKS, FRAMES = ((0, 1, 2, 1, 0, -1, -2, -1), 2, 3), 4
# a pillar and the bars of the window stay upright in the water: many rows go together, and one column at the most
HALL_ROCKS = ((0, 1, 0, -1), 5, 1)


def in_flat_tones(adds, on):
    """Light to be added, in a few tones without a pixel alone in its own."""
    piece = np.dstack([adds, on * 255.0]) * on[..., None]
    ramp = palette_of([piece], TONES)
    flat = onto(piece, ramp)
    numbers = (flat[..., None, :3] == ramp).all(-1).argmax(-1)
    flat[on, :3] = ramp[calmed(numbers, on, 2)][on]

    return flat


def split_ray():
    """What the beam adds to the dark beside it, a little of it."""
    x0, y0, x1, y1 = BEAM
    art, rows, columns = painting(SCENE), np.arange(y0, y1), np.arange(x0, x1)
    dark = np.median(art[np.maximum(rows, DARK_FROM), DARK], 1, keepdims=True)
    adds = np.maximum(art[y0:y1, x0:x1] - dark, 0)
    left, right = (np.linspace(*line, y1 - y0)[:, None] for line in (LEFT_OF, RIGHT_OF))
    on = (columns >= left) & (columns <= right) & (adds @ LUMA > FAINTEST)

    flat = in_flat_tones(adds * BREATH, on)

    return np.concatenate([flat, np.repeat(flat[-1:], ON_THE_TOP, 0)])


def strokes(box, lighter, scene=SCENE):
    """The gold strokes alone, without the water between them."""
    x0, y0, x1, y1 = box
    art = painting(scene)[y0:y1, x0:x1]
    light = art @ LUMA
    lit = parts(light - np.percentile(light, 15) > lighter)
    on = (lit > 0) & (np.bincount(lit.ravel())[lit] >= STROKE)

    piece = np.dstack([art, on * 255.0]) * on[..., None]

    return onto(piece, palette_of([piece], COLOURS))


def in_the_water(places):
    """Each as far from the others as it stands here."""
    first, past = places[0][2], max(at + end - start for start, end, at in places)
    on = np.zeros((SHOWN[1] - SHOWN[0], past - first, 4))
    for start, end, at in places:
        lay_on(on, strokes((start, SHOWN[0], end, SHOWN[1]), FAINT), at - first, 0)

    return on


def rocked(piece, frame, rocks):
    """A few rows at once a little to the side, whole columns only."""
    aside, rows, later = rocks
    out = np.pad(piece, ((0, 0), (max(aside), max(aside)), (0, 0)))
    for row in range(len(out)):
        out[row] = np.roll(out[row], aside[(row // rows * later + frame * len(aside) // FRAMES) % len(aside)], 0)

    return out


def line_of(name, piece, column, row):
    """Where its middle stands, as the lists of the game name a glow."""
    height, width = piece.shape[:2]
    middle = row + height / 2

    return f'{name}: {width} x {height}, offset {FIRST + column + width / 2:g}, top row {row}, rise {184 - middle:g}'


if __name__ == '__main__':
    ray = split_ray()
    save('split-ray', ray, TONES, 'fx')
    print(line_of('split-ray', ray, BEAM[0], BEAM[1] + LOWER))
    lying = {name: (strokes(box, lighter), box[0] + aside, box[1], GOLD_ROCKS) for name, (box, lighter, aside) in GLEAMS.items()}
    lying |= {name: (in_the_water(places), places[0][2], SHOWN[0], HALL_ROCKS) for name, places in HALLS.items()}
    for name, (whole, column, row, rocks) in lying.items():
        for frame in range(FRAMES):
            save(f'{name}-{frame}', rocked(whole, frame, rocks), COLOURS, 'gallery')
        print(line_of(name, rocked(whole, 0, rocks), column - max(rocks[0]), row + LOWER))
