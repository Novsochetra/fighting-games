"""What a pass and a drop of Krut's tear loose, and his shadow (`assets/sprites/fx`, a pixel to a world pixel), out of ChatGPT's paintings
(`pk_dust_own.py`). `krutPassStreak`: strokes of the painted wisps of sand, which slip past each other from frame to frame; `krutFallStreak`:
the same on end as he drops, one along the outer edge of each wing, bent in over its tip, none over his crown. `krutShadowSmall` to `krutShadowLarge`: the painted flat shadow, its bow taken out, as the floor is seen
from the side.

    ~/flux3-env/bin/python pk_krut_painted_wind.py
"""
import numpy as np

from pk_dust_own import things
from pk_dust_painted_parts import SHADE, SPRITES, part, saved, toned
from pk_moat_painted_keep import kept
from pk_own_grid import trimmed
from pk_wall_painted_cut import lay_on, solid

# the storm's own light sand, and its shade
STREAK = ((168, 118, 76), (214, 160, 102), (244, 205, 148))
# strokes of the wisps: which wisp, and the rows and the first column of it
STROKES = {'arm': (3, slice(4, 9), 43), 'sliver': (2, slice(0, 2), 0), 'curl': (1, slice(0, 2), 17), 'tail': (1, slice(1, 3), 40),
           'long': (0, slice(0, 3), 0)}
PASS_SIZE, FALL_SIZE = (150, 20), (104, 92)
# frame by frame: a stroke, its first column and row; `~` before it: turned upside down, `.` before it: a tone darker
PASS = (
    ('.sliver 36 1', 'long 80 8', 'arm 52 3', 'tail 58 14', '.curl 20 11'),
    ('.tail 40 4', 'arm 86 6', '~long 50 11', 'sliver 64 2', '.sliver 30 15'),
    ('.sliver 58 1', 'curl 72 5', '~arm 34 8', 'long 84 13', '.tail 24 4'),
)
# how far from his middle a stroke begins, how many rows over his shoulders, and how many columns its upper end leans in to him
FALL = (
    ('arm -40 22 13', 'arm 40 42 -12', '.tail 43 20 -6'),
    ('long -40 26 15', 'arm 41 24 -11'),
    ('arm -39 44 13', '.tail -42 22 5', 'long 41 24 -16'),
)
# each shadow's size as the game has it; how many columns of a torn end it keeps whole, from where to where; where the columns begin that are
# left out toward the middle; how many rows it has under its middle; how much narrower its upper side is, and how far that begins inside
SHADOW = (51, 36, 31)
SHADOWS = {
    'Small': ((18, 5), (3, 8), 34, 3, 4, 1), 'Close': ((37, 7), (4, 10), 40, 4, 3, 1), 'Middle': ((59, 8), (3, 18), 40, 4, 10, 4),
    'Large': ((89, 9), (0, 26), 50, 5, 14, 8),
}


def stroke(name):
    turned, darker, bare = '~' in name, '.' in name, name.strip('~.')
    if bare in STROKES:
        number, rows, first = STROKES[bare]
        piece = trimmed(toned('wisp', number)[rows, first:])
    else:
        piece = part(bare)
    piece = piece[::-1].copy() if turned else piece.copy()
    piece[..., :3] = np.maximum(piece[..., :3] - darker, SHADE)

    return piece


def torn(size, strokes):
    on = np.zeros((size[1], size[0], 4))
    for text in strokes:
        name, left, row = text.split()
        lay_on(on, stroke(name), int(left), int(row))

    return on


def bent(piece, lean):
    """A stroke on end, its thin end up; each row of it stands farther over than the one below, the more the higher it is."""
    upright = np.rot90(piece[::-1] if lean > 0 else piece)
    high, wide = upright.shape[:2]
    over = np.round(lean * np.linspace(1, 0, high) ** 2).astype(int)
    over -= over.min()
    out = np.zeros((high, wide + abs(lean), 4))
    for row, columns in enumerate(over):
        out[row, columns:columns + wide] = upright[row]

    return out


def falling(strokes):
    on = np.zeros((FALL_SIZE[1], FALL_SIZE[0], 4))
    for text in strokes:
        name, out, up, lean = text.split()
        piece = bent(stroke(name), int(lean))
        foot = np.argmax(piece[-1, :, 3] > 0)
        lay_on(on, piece, FALL_SIZE[0] // 2 + int(out) - foot, FALL_SIZE[1] - int(up) - len(piece))

    return on


def straight():
    """The painted shadow with every column hung from its first row."""
    bowed = solid(things('shadow')[0])
    out = np.zeros_like(bowed)
    for column in range(bowed.shape[1]):
        first = np.argmax(bowed[:, column])
        out[:len(out) - first, column] = bowed[first:, column]

    return out


def shorter(wide, end, inner, rows):
    """Both torn ends whole, and evenly fewer columns of the plain dark between them."""
    whole, half = straight()[:rows], wide - wide // 2
    left = np.concatenate([np.arange(*end), np.round(np.linspace(end[1], inner, half - end[1] + end[0])).astype(int)])
    band = np.concatenate([whole[:, left], whole[:, ::-1][:, left][:, ::-1][:, wide % 2:]], 1)
    beside = np.pad(band, ((0, 0), (1, 1)))
    lone, hole = ~beside[:, :-2] & ~beside[:, 2:], beside[:, :-2] & beside[:, 2:]

    return band & ~lone | hole


def shadow(size, end, inner, rows, narrower, inside):
    """It lies in the floor with its longest row in the middle; the far side of it is the near one turned over, and less wide."""
    near, far = shorter(size[0], end, inner, rows), shorter(size[0] - narrower, end, inner, rows - 1)[::-1]
    first = size[1] // 2 - (rows - 1)
    there = np.zeros((size[1], size[0]), bool)
    there[first + rows - 2:][:rows] |= near
    there[first:][:rows - 1, inside:inside + far.shape[1]] |= far

    return np.where(there[..., None], (*SHADOW, 255.0), 0)


if __name__ == '__main__':
    saved('krutPassStreak', [torn(PASS_SIZE, strokes) for strokes in PASS], STREAK)
    saved('krutFallStreak', [falling(strokes) for strokes in FALL], STREAK)
    for name, how in SHADOWS.items():
        kept(f'krutShadow{name}', shadow(*how), folder=SPRITES)
