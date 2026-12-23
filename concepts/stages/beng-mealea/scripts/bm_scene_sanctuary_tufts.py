"""What has taken root in the edge of the court's floor at its two ends, before the thorns: straw that stands up out of a cushion
of moss, and the moss let down over the edge. The middle of the floor has none, so its line is bare where they fight."""
from PIL import ImageOps

from bm_inks import MOSS, STRAW, in_light
from bm_scene_sanctuary_life import from_rows

BLADES = in_light(STRAW, 'heap')
# s d straw from light to shade, 1 to 4 moss from shade to light
INKS = dict(s=BLADES[5], d=BLADES[3], **{str(step): MOSS['heap'][step + 1] for step in range(1, 5)})
# the last row of each is so many under the walk line
SINK = 5
TALLEST = (
    '.....s........',
    '..s..d..s.....',
    '..d.sd.sd..s..',
    '.sdd.dd.d.sd..',
    '..dd3dddd3d.s.',
    '.34433443334d.',
    '..323323323...',
    '..2.23.22.2...',
    '....1..2..1...',
    '.......1......',
    '..............',
)
LOW = (
    '...s......',
    '.s.d..s...',
    '.dsd.sd...',
    '..dd3dd.s.',
    '.3443443d.',
    '..323323..',
    '..2.32.2..',
    '....2..1..',
    '....1.....',
    '..........',
)
HANGING = (
    '......s.....',
    '..s.s.d.s...',
    '..ddd3dd....',
    '344334433443',
    '.3233232332.',
    '.2.22.32.22.',
    '.1..2.2..2..',
    '....1.2..1..',
    '......1.....',
)
TUFTS = {
    'dress/heap-tuft-0': lambda: from_rows(TALLEST, INKS),
    'dress/heap-tuft-1': lambda: from_rows(LOW, INKS),
    'dress/heap-tuft-2': lambda: from_rows(HANGING, INKS),
    'dress/heap-tuft-3': lambda: ImageOps.mirror(from_rows(TALLEST, INKS)),
}
