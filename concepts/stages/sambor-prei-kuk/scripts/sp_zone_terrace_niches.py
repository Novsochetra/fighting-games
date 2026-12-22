"""What lies in the sanctuary's three upper niches and in the breach of its crown, on the Lion Terrace's own strip
(`sanctuary.png`): bricks come loose from the vault over them, no two niches alike and none of them heaped in the
middle, where a small stepped shape looks like someone sitting there; and the breach's back in slate and umber with the
sun on its far side, not a flat black hole.

sp_layers_east_terrace.py lays them once the niches have their depth.
"""
import numpy as np
from PIL import Image

# the strip's own tones: the hole's back, the reveal in shade, the brick from lit to its joints, the reveal in the sun
TONES = {
    '4': (34, 44, 56), '7': (44, 60, 71), 'D': (78, 70, 64), '5': (59, 42, 43), '8': (74, 54, 55), 'M': (145, 81, 61),
    'Q': (164, 93, 66), 'T': (185, 104, 69), 'V': (199, 118, 77), 'Y': (214, 139, 92), 'a': (219, 172, 125), 'b': (216, 192, 157),
}
# each by its upper left pixel; a dot leaves what is there
LAID = {
    # low in the tower: a brick flat on the sill and the corner of one more beyond it
    (189, 74): [
        '4444447',
        '4444477',
        'VYVQ47D',
        'QQMM8aT',
    ],
    # over it: one long brick fallen aslant against the reveal
    (190, 45): [
        '4444a',
        '444VQ',
        '44VQM',
        '4VQM8',
        'YQM88',
    ],
    # the least of them: half walled up, the last brick of it pushed out
    (190, 31): [
        '444YV',
        'VT8TQ',
        'M8QQM',
    ],
    # the breach
    (190, 20): [
        '5444.',
        '7447M',
        '747Da',
        '77DDa',
        'abaYT',
    ],
}


def fallen(strip):
    values = np.asarray(strip.convert('RGBA')).copy()
    for (left, top), rows in LAID.items():
        for y, row in enumerate(rows, top):
            for x, tone in enumerate(row, left):
                if tone != '.':
                    values[y, x, :3] = TONES[tone]

    return Image.fromarray(values, 'RGBA')
