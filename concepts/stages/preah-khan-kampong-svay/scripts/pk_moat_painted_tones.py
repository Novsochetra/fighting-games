"""The colours of the Lily Moat's evening, one ramp for each stuff, and how a painted pixel finds its own in it: by its light. The
stones are those of the Fallen Galleries, an hour later; the water is cool and dark, with the last copper on it."""
import numpy as np

from pk_wall_painted_cut import LUMA, painting, solid
from pk_wall_painted_tones import calmed

# honey sandstone, for the serpent: how light the painting is, and the tone it takes here
HONEY = ((24, (38, 27, 23)), (36, (54, 36, 28)), (50, (77, 50, 36)), (66, (101, 64, 43)), (84, (127, 81, 51)), (104, (153, 99, 59)),
         (124, (180, 121, 70)), (146, (206, 145, 83)), (170, (234, 168, 95)), (206, (250, 202, 122)))
# the far wall and what stands on it, in the haze
FAR = ((38, (88, 61, 45)), (70, (112, 76, 52)), (86, (130, 88, 58)), (100, (147, 100, 64)), (120, (168, 116, 74)),
       (150, (194, 138, 87)), (185, (226, 166, 103)))
# the raiders' logs and their bell, the same wood and bronze as in the galleries; the rope is what is lightest
WOOD = ((18, (36, 26, 22)), (40, (54, 36, 28)), (62, (84, 56, 39)), (84, (112, 74, 50)), (108, (142, 96, 62)), (134, (170, 118, 75)),
        (165, (200, 144, 89)), (200, (226, 176, 112)), (232, (238, 202, 140)))
# leaves of the lotus with the evening on them, and its cups, cream and never pink
LEAF = ((24, (38, 41, 34)), (46, (54, 54, 40)), (70, (78, 72, 47)), (95, (104, 92, 55)), (120, (134, 114, 64)), (150, (168, 138, 76)))
CUP = ((96, (128, 86, 60)), (130, (158, 112, 78)), (165, (184, 142, 100)), (200, (206, 170, 126)), (232, (222, 194, 150)))
# the still water row by row of the screen
WATER = ((135, (122, 84, 57)), (139, (108, 80, 58)), (144, (95, 78, 60)), (152, (82, 76, 61)), (160, (73, 74, 63)), (168, (67, 72, 62)),
         (178, (61, 67, 59)), (186, (56, 63, 56)), (196, (49, 56, 51)), (206, (45, 51, 47)), (215, (42, 48, 45)))
# and the light that lies on it
STROKES = ((135, (206, 132, 74)), (150, (186, 118, 68)), (170, (172, 106, 60)), (190, (160, 98, 57)), (215, (146, 90, 54)))

# so much magenta in a pixel is the ground of the sheet
KEYED = 100


def ramp(steps, at):
    """The colour between two steps of a ramp, for every value of an array."""
    ends, colours = zip(*steps)

    return np.stack([np.interp(at, ends, channel) for channel in zip(*colours)], -1)


def in_steps(steps, count, light):
    """The same in so many flat tones, no two of them nearer than the others: every pixel's, and the tones."""
    first, last = steps[0][0], steps[-1][0]
    index = np.clip(((light - first) / (last - first) * count).astype(int), 0, count - 1)

    return index, ramp(steps, first + (np.arange(count) + 0.5) / count * (last - first))


def off_the_key(name, box):
    """A thing of a sheet as it is painted, without the magenta. Its rim is still tinted: only its light is good there, and a ramp
    asks for no more."""
    left, top, past, below = box
    art = painting(name)[top:below, left:past]
    key = np.minimum(art[..., 0], art[..., 2]) - art[..., 1]

    return np.dstack([art, (key < KEYED) * 255.0]) * (key < KEYED)[..., None]


def graded(piece, steps, count, rounds=1, least=1, lift=1.0):
    """A cut piece in the tones of a ramp. A pixel with fewer neighbours than `least` of its own tone is speckle."""
    on = solid(piece)
    index, tones = in_steps(steps, count, piece[..., :3] @ LUMA * lift)
    out = piece.copy()
    out[on, :3] = tones[calmed(index, on.astype(int), rounds=rounds, least=least)][on] if rounds else tones[index][on]

    return out


def water_at(rows):
    """The tones of the still water on these rows of the screen."""
    return ramp(WATER, np.asarray(rows))


def strokes_at(rows):
    return ramp(STROKES, np.asarray(rows))
