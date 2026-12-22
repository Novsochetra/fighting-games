"""What the hermit keeps in his cell: the mat, the bowl and the dish of fruit at his door, in the room's own
colours."""
import numpy as np

from pd_kit_matter import ramp

AMBER = ramp('#2c1f1a', '#432f22', '#61452b', '#836036', '#a77f45', '#c9a05a', '#e6c57c')
STEP = ramp('#362b25', '#544335', '#745e47', '#957b5a', '#bb9f74')

# what he sleeps on and eats from, on the inner step: a mat rolled up and tied, the turns of its end on the left, and a bowl
MAT = ['.3332334433343321', '31113344243444232', '31313333233333121', '31132222122222121', '.3310111101111010']
BOWL = ['.......', 'WWWWCCc', 'CCCcccd', '.CCccd.', '..ccd..']
THINGS = (93, 117)
# in the room's own colours: more of them, and the fruit beside it would lose its dish
STRAW = np.vstack([AMBER[1:3], STEP[2:]])


def belongings(pixels):
    left, top = THINGS
    for row in range(len(MAT)):
        for column, mark in enumerate(MAT[row]):
            if mark != '.':
                pixels[top + row, left + column, :3] = STRAW[int(mark)]
        for column, mark in enumerate(BOWL[row]):
            if mark != '.':
                pixels[top + row, left + 19 + column, :3] = FRUIT[mark]

    return pixels


# three oranges in a clay dish with a sprig over them, where the painting's fruit looked back like a face
DISH = ['...gg.......', '..gGGg.g....', '...gGGGg....', '....gGg.....', '..oo.g.oo...', '.oOOooOOo...', '.oOOdoOOd...', 'oOOooOOood..', 'cCCCCCCCCc..',
        '.cCCCCCCc...', '..dddddd....']
FRUIT = {'g': (52, 78, 34), 'G': (98, 132, 48), 'o': (190, 92, 30), 'O': (226, 134, 50), 'd': (92, 50, 30), 'c': (124, 72, 44), 'C': (164, 100, 60), 'W': STEP[4]}


def offering(pixels):
    """At the door's right side, on the threshold: the steps run on under it."""
    pixels[118:128, 119:131] = pixels[118:128, 106:118]
    for row, line in enumerate(DISH):
        for column, mark in enumerate(line):
            if mark in FRUIT:
                pixels[117 + row, 119 + column, :3] = FRUIT[mark]

    return pixels
