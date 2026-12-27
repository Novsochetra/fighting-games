"""The small beasts of the Laterite Road, halved like all a hand can hold: doves, and a squirrel in the white tree. Each has its
still picture and one or two that stir. The sparrows are PixelLab's (`pk_pixellab_birds.py`).

    ~/flux3-env/bin/python pk_road_life.py
"""
import numpy as np

from pk_shared_flames import drawn_with
from pk_shared_signs import FLIGHT, MYNA_SIZE, standing_on
from pk_shared_lib import alone, inked, painting, set_on
from pk_shared_save import save
from pk_sheet import clear, halved

DOVE, SQUIRREL = (73, 62, 109, 91), (154, 86, 188, 118)
DOVE_PLUMAGE = {'k': '4a3e38', 'd': 'b4947a', 's': '96765e', 'b': 'c4a488', 'l': 'e0c6a4', 'w': 'f4e8d0', 'y': '6a5a50'}
# in its frame: left, top, right, bottom
DOVE_HEAD = (15, 9, 21, 13)
BOWED_AT = 12
BOWED = (
    '.............kkkkkk.......', '............kllllldddk....', '...........kllllllkkddk...', '..........klllllld..kdgk..',
    '.........klllllldd...kgg..', '........kglllllldd....g...',
)
# as the painted dove standing has them
DOVE_INKS = {'k': '161820', 'g': '5f6e69', 'l': 'cfa783', 'd': 'deb88f'}
# the colours of the doves and the squirrel. They were chosen with other birds among them: chosen anew, the squirrel gets a yellow spot
COLOURS = '''
181c23 46282b 4c3428 423d3a 41514d 62564f 785639 8e5b38 7e604c 636f6c a0713a 8a7260 b37e50
a98e72 c49a5c b69d86 bfa085 bdb28b bbae9a cfb391 ded7b2
'''


def beast(name, box):
    return inked(halved(alone(painting(name, box))), under=40)


def framed(art, width, height, x=0):
    """On the last row of a frame with room round it."""
    return set_on(clear(height, width), art, x, height - len(art))


def lowered(art, columns, rows=1):
    """A part, by its columns, that far lower: a head goes down, a tail comes up (negative)."""
    out = art.copy()
    low, high = columns
    out[:, low:high] = np.roll(art[:, low:high], rows, axis=0)
    if rows > 0:
        out[:rows, low:high] = 0

    return out


def looks_back(dove):
    """Its head turned round on its neck, over its own back."""
    left, top, right, bottom = DOVE_HEAD
    out = dove.copy()
    out[top:bottom, left:right] = dove[top:bottom, left:right][:, ::-1]

    return out


def picks(dove):
    """Bowed, its bill down at the wood: the feet and the tail stay as they stand."""
    out = dove.copy()
    out[: BOWED_AT + len(BOWED)] = 0

    return set_on(out, drawn_with(BOWED, DOVE_INKS), 0, BOWED_AT)


def doves():
    """The halved dove standing, then the myna's own three beats of the wing in a dove's colours."""
    stands = standing_on(MYNA_SIZE, beast('pk-life-birds', DOVE))
    out = {'road/dove-0': stands, 'road/dove-looks': looks_back(stands), 'road/dove-picks': picks(stands)}
    # one of the two on the raiders' gate looks the other way
    out |= {'road/dove-left': stands[:, ::-1], 'road/dove-left-picks': picks(stands)[:, ::-1]}

    return out | {f'road/dove-{pose + 1}': standing_on(MYNA_SIZE, drawn_with(FLIGHT[pose], DOVE_PLUMAGE)) for pose in range(3)}


def stirring(name, art, moves):
    """The picture, then the same with one part of it moved."""
    room = framed(art, art.shape[1], len(art) + 2)

    return {f'road/{name}-0': room, **{f'road/{name}-{i + 1}': lowered(room, *move) for i, move in enumerate(moves)}}


def main():
    pictures = doves()
    squirrel = beast('pk-life-small', SQUIRREL)
    pictures |= stirring('squirrel', squirrel, [((0, 6), -1), ((0, 6), 1)])
    palette = np.array([list(bytes.fromhex(colour)) for colour in COLOURS.split()], float)
    save(pictures, palette, {'saturation': 0.8, 'brightness': 0.95, 'dusk': 0.3}, hanging=tuple(pictures))


if __name__ == '__main__':
    main()
