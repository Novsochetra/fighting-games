"""What is drawn by hand over her painted heads, whatever her face shows, read as the maps of bm_ap_faces:
a chin with a curve to it for her profiles, her eyes half shut, and the flower in her hair, the champei that Khmer women
wear and lay on the steps of a temple."""
import numpy as np

from bm_ap_inks import GOLD_INKS, HAIR_INKS

INK = {'1': HAIR_INKS[1], **dict(zip('uvwxyz', GOLD_INKS))}
SIDE_CHIN = [
    (75, 188, ['bccdddddeeedb0_', 'acccdddddeeedc0', '__00ccdddeeedc0', '____00ccddddc0_', '______00cccc0__',
               '________0000___', '_______________']),
]
SWEEP_CHIN = [
    (155, 188, ['bcddddddeeeedcb0_', '_ccddddddeeeedc0_', '_0ccddddeeeeedc0_', '__00ccddddeeedc0_', '____00ccddddc0___',
                '______00cccc0____', '________0000_____']),
]
# half shut, her eyes: a round iris as wide on one side of its pupil as on the other, the light standing low in it,
# and white two pixels wide on one side of it, as a single one flickers as she sways
CALM_EYES = [(64, 44, ['0cceee10001ecc', '.ccdee12421ecc', '.dccccbbbbcc..']), (79, 44, ['cce101a', 'eee131b', 'ecbbbb.'])]
DRIFTING_EYE = [(201, 51, ['ccc0ee10001ec', 'cedeee12421cc', '.ceecbbbbbce.'])]
# Every pixel of an even column or row of a frame is two on the screen and one of an odd column is one, so a small
# thing holds its shape only as a map that begins on an even one. Five petals: one on top, two at the sides and two
# below that meet, the creases between them a step darker, a gold heart and a hair's breadth of shade round them
CHAMPEI = [
    '...111...', '..1zyz1..', '.11yyy11.', '1zzxyxzz1', '1zyyvyyz1', '.1xyvyx1.', '.1zyxyz1.', '.1zzxzz1.', '..11.11..',
]


def flowered(grid, middle, place):
    """The flower laid on a head already as big as the others, whole on each of them: in the near side of her hair,
    over her ear, `place` from the middle of her face."""
    left, top = (int(side) for side in np.add(middle, place) - 3)
    out = grid.copy()
    for y, row in enumerate(CHAMPEI, start=top):
        for x, letter in enumerate(row, start=left):
            if letter != '.':
                out[y, x] = INK[letter]

    return out
