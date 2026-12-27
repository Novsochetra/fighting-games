"""The joints of the Fallen Galleries' masonry. Laid in one ink, a wall is a net of black lines and its stones are so many
pillows; so inside a wall a joint takes the tone of the stones on its two sides, a step darker, and only where three of
them meet is it deep. The ink is kept for the line round a whole piece and for true hollows.
"""
import numpy as np

from pk_sheet import light, solid
from pk_sheet_stones import SHADE

# how light a joint is beside its stones, and where it is deep; how far each goes toward dusk
JOINT, HOLLOW, DUSK = 0.56, 0.38, 0.3
# how dark a pixel of a joint may be, and how far round it its stones are looked for
LINE, REACH = 40, 3


def moved(mask, down, across, wraps):
    if wraps:
        return np.roll(mask, (down, across), (0, 1))
    out = np.zeros_like(mask)
    height, width = mask.shape[:2]
    out[max(0, down):height + min(0, down), max(0, across):width + min(0, across)] = \
        mask[max(0, -down):height + min(0, -down), max(0, -across):width + min(0, -across)]

    return out


def beside(mask, wraps=False):
    return [moved(mask, *step, wraps) for step in ((1, 0), (-1, 0), (0, 1), (0, -1))]


def stone_round(art, rock, wraps):
    """The mean tone of the stone a few pixels round each pixel, and how much of it there is."""
    total, count = np.zeros((*rock.shape, 3)), np.zeros(rock.shape)
    paint = art[..., :3] * rock[..., None]
    for down in range(-REACH, REACH + 1):
        for across in range(-REACH, REACH + 1):
            total += moved(paint, down, across, wraps)
            count += moved(rock.astype(float), down, across, wraps)

    return total / np.maximum(count, 1)[..., None], count


def outline(art, wraps=False):
    """The pixels that touch the air: the line round the piece."""
    return solid(art) & np.logical_or.reduce(beside(~solid(art), wraps))


def settled(art, wraps=False, kept=None):
    """The wall with quiet joints. `wraps`: a seamless one. `kept`: a mask of ink that stays ink, for a hollow."""
    ink = solid(art) & (light(art) < LINE)
    inside = ink & ~outline(art, wraps)
    if kept is not None:
        inside &= ~kept
    tone, count = stone_round(art, solid(art) & ~ink, wraps)
    deep = inside & np.logical_and.reduce(beside(ink, wraps))
    out = art.copy()
    for where, share in ((inside & ~deep, JOINT), (deep, HOLLOW)):
        where = where & (count > REACH)
        made = tone[where] * share
        out[where, :3] = made + (SHADE * share - made) * DUSK

    return out
