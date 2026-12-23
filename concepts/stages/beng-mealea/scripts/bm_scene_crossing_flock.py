"""A far flock over the moat, on the clouds' own strip so that every tree and tower stands before it: a
handful of pale birds in a loose line, each on its own beat of the wing, in frames."""
import numpy as np

from bm_scene_crossing_life import grid
from bm_scene_crossing_parts import clear, picture

SIZE = (74, 30)
FRAMES = 4
# the sky's blues, a shade under what they fly on
WING, BODY = (98, 168, 180), (75, 151, 173)
# (across, down, beat, whether it is one of the larger ones)
BIRDS = ((4, 20, 0, False), (15, 15, 2, True), (27, 9, 1, True), (34, 18, 3, False), (45, 5, 0, True), (57, 11, 2, False), (67, 2, 1, False))
# how far each pixel of a wing is over the bird's back, from the back out, on every beat
UP = ((1, 1, 2), (1, 1, 1), (0, 1, 1), (0, 0, -1))


def bird(rgb, solid, spot, beat):
    x, y, own, large = spot
    row = y + 3
    rgb[row, x], solid[row, x] = BODY, True
    for out, up in enumerate(UP[(beat + own) % FRAMES][:3 if large else 2], 1):
        for side in (-1, 1):
            rgb[row - up, x + side * out], solid[row - up, x + side * out] = WING if out > 1 else BODY, True


def flock():
    frames = []
    for beat in range(FRAMES):
        rgb, solid = np.zeros((SIZE[1], SIZE[0], 3)), np.zeros((SIZE[1], SIZE[0]), bool)
        for spot in BIRDS:
            bird(rgb, solid, spot, beat)

        frames.append(picture(rgb, solid))

    return frames


# three egrets on their way up the moat, low over the water and well this side of the far bank: where each
# flies in the picture, and the beat it is on
LOW_SIZE, LOW = (56, 26), ((40, 13, 0), (23, 4, 2), (4, 11, 3))
LOW_INKS = dict(D=(252, 251, 236), C=(236, 236, 212), B=(176, 200, 192), a=(120, 156, 156), e=(52, 78, 84), y=(214, 164, 84), l=(92, 124, 126))
LOW_BEATS = (
    ('..DC............', '..CDD.BB........', '...CDDBBB.......', '....CDDBBB.DD...', 'll.CCDDDDDDDDeyy', '..l.aBBDDBBa....', '......aaaa......'),
    ('................', '................', '.CDDDC.BBB......', '..aBCDDDBBBDD...', 'll.CCDDDDDDDDeyy', '..l.aBBDDBBa....', '......aaaa......'),
    ('................', '................', '................', '...........DD...', 'll.CCDDDDDDDDeyy', '..l.CDDDDBBa....', '....BCDDaBB.....', '.....aCBa.......'),
    ('................', '...CDDDCBB......', '..CDCBBCDDB.....', '..BaaaaaCDDDD...', 'll.CCDDDDDDDDeyy', '..l.aBBDDBBa....', '......aaaa......'),
)


def low_bird(beat):
    return grid(LOW_BEATS[beat % len(LOW_BEATS)], LOW_INKS)


def low_flock():
    """They look to the right here: the game turns whatever goes to the left round."""
    frames = []
    for beat in range(len(LOW_BEATS)):
        out = clear(*LOW_SIZE)
        for x, y, own in LOW:
            out.alpha_composite(low_bird(beat + own), (LOW_SIZE[0] - 16 - x, y))

        frames.append(out)

    return frames
