"""The fishers' sampan from its side: a low old hull that turns up at both ends, a barrel of woven bamboo
over its middle, one of them sitting before it in a straw hat, a folded net behind."""
import numpy as np

from bm_inks import BAMBOO, CLAY, INDIGO, KRAMA, OLD_TIMBER, ROPE, STRAW, TARP, in_light
from bm_kit_matter import noise
from bm_scene_crossing_old_road import lined
from bm_scene_crossing_parts import picture

INKS = {name: in_light(ramp, 'moat') for name, ramp in dict(
    hull=OLD_TIMBER, weave=TARP, hoop=BAMBOO, skin=CLAY, rope=ROPE, hat=STRAW, shirt=INDIGO, cloth=KRAMA).items()}
WIDE, TALL = 74, 22
# the barrel: its first and last column, its first row, the row its foot stands on
ROOF = (24, 55, 1, 15)
HOOPS = (24, 34, 45, 54)


# who sits before it, looking out to the left, a red krama round the neck: each mark's ink and tone
SITTER_AT = (9, 2)
SITTER = (
    '.....h......',
    '....hhH.....',
    '...hhhHH....',
    '..hhhhhHHs..',
    '.hhhhhhHHHs.',
    '....ccd.....',
    '....crrd....',
    '...iirrI....',
    '..iiiiiII...',
    '.iiiiiiIII..',
    '.ciiiiIIIo..',
    '.ccoiIIIooo.',
    'oooooooooooo',
)
SITTER_INKS = dict(h=('hat', 5), H=('hat', 3.4), s=('hat', 3), c=('skin', 3.4), d=('skin', 2), r=('cloth', 3),
                   i=('shirt', 4), I=('shirt', 2.4), o=('rope', 2.6))


class Drawing:
    def __init__(self):
        self.rgb, self.solid = np.zeros((TALL, WIDE, 3)), np.zeros((TALL, WIDE), bool)

    def put(self, row, column, ink, tone):
        ramp = INKS[ink]
        self.rgb[row, column] = ramp[int(np.clip(round(tone), 0, len(ramp) - 1))]
        self.solid[row, column] = True


def hull(out):
    """Its gunwale is one lit line from end to end, two long seams under it follow that, the strakes between
    them each a shade darker, the last one wet."""
    for x in range(WIDE):
        across = abs(x - 35) / 38
        sheer = 15 - round(8 * max(0, across - 0.4) ** 2 / 0.36)
        keel = 21 - round(6 * max(0, across - 0.62) ** 1.5 / 0.24)
        for row in range(sheer, min(TALL, keel + 1)):
            down = row - sheer
            tone = (5.2, 3.6, 1.8, 3, 1.4, 2.2)[min(down, 5)] if down < keel - sheer + 1 else 1.4
            out.put(row, x, 'hull', 1.2 if row == keel else tone)


def barrel(out):
    """Split bamboo woven over hoops: light over its shoulder, dark where it goes in behind the gunwale."""
    first, last, top, foot = ROOF
    patches = noise((64, 24), (9, 5), 12)
    for x in range(first, last + 1):
        edge = min(x - first, last - x)
        for row in range(top + (4, 2, 1, 1)[min(edge, 3)] - (edge > 5), foot):
            up = (row - top) / (foot - top)
            tone = np.interp(up, (0, 0.14, 0.34, 0.7, 1), (4.4, 5, 4, 2.9, 1.8)) + patches[row, x - first] * 0.7 - (x - first) * 0.012
            # over two, under two
            out.put(row, x, 'weave', tone - ((x + row * 2) % 4 < 1) * 0.8)

        if x in HOOPS:
            for row in range(top, foot):
                out.put(row, x, 'hoop', np.interp((row - top) / (foot - top), (0, 0.3, 1), (4.6, 4, 1.8)))

    for x in range(first - 2, last + 3):
        out.put(5, x, 'hoop', 4.4 if x < 44 else 3.4)


def goods(out):
    """Who has it, and the net in a heap by the stern."""
    left, top = SITTER_AT
    for down, row in enumerate(SITTER):
        for across, mark in enumerate(row):
            if mark != '.':
                out.put(top + down, left + across, *SITTER_INKS[mark])

    for x in range(58, 66):
        for row in range(12 - (59 < x < 64), 15):
            out.put(row, x, 'rope', 3.8 - (row - 11) * 0.5 - (x * 3 + row * 2) % 5 * 0.25)


def craft():
    out = Drawing()
    goods(out)
    hull(out)
    barrel(out)

    return lined(picture(out.rgb, out.solid))
