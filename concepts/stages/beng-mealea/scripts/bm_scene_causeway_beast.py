"""The buffalo that cools herself by the terrace's pier (`fx/moat-buffalo-0..6`): the mission's own beast
(bm_life_buffalo.py) as she lies in this water. Her rump goes round into it, small waves lap up her flank, her dark
hangs under her in torn strokes, and slow rings go out from her shoulders."""
import numpy as np
from PIL import Image

from bm_inks import OUTLINE
from bm_life_buffalo import risen

FRAMES = 7
# (breath, ear, head down, how many rows she has sunk) of each picture, as the shared beast has them
MOODS = ((0, 0, 0, 0), (1, 0, 0, 0), (0, 1, 0, 0), (0, 2, 0, 0), (0, 0, 0, 3), (0, 0, 0, 6), (0, 2, -1, 9))
# the picture's size, her left edge on it, the row of the water on it and on her
WIDE, TALL, LEFT, LINE, DRY = 80, 36, 12, 22, 21
# how far in her rump has gone at each row over the water, the lowest first
RUMP = (5, 3, 2, 1, 1)
FOAM, RING, FAINT = (214, 230, 196), (160, 205, 194), (120, 178, 176)
DARK, DEEP = np.array((44, 78, 88)), np.array((50, 98, 108))


def hide(mood):
    """She herself down to the water, her edge there never one line."""
    breath, ear, head, sunk = MOODS[mood]
    own = np.asarray(risen(breath, ear, head)).copy()
    dry = DRY - sunk
    columns = np.arange(own.shape[1])
    lap = np.sin(columns * 0.5 + mood * 1.1) + np.sin(columns * 0.21 + 2)
    own[np.arange(own.shape[0])[:, None] >= (dry + np.round(lap * 0.8))[None]] = 0
    round_off(own, dry)

    return own, dry


def round_off(own, dry):
    for up, inward in enumerate(RUMP):
        for row in (dry + 1 - up,):
            solid = np.flatnonzero(own[row, :30, 3])
            if solid.size:
                first = solid[0]
                own[row, first:first + inward] = 0
                own[row, first + inward, :3] = OUTLINE['moat']


def mirrored(pixels, whole, mood):
    """What the water keeps of her: dark close under her, torn and thin further down."""
    for down in range(1, 10):
        slip = round(1.3 * np.sin(down * 1.2 + mood * 0.9))
        source = LINE - round(down * 1.5)
        for x in np.flatnonzero(whole[source, :, 3]):
            if (x * 3 + down * down * 5) % 19 > down * 1.7 and 0 <= x + slip < WIDE:
                pixels[LINE + down, x + slip] = (*(DARK if down < 5 else DEEP), 255)


def rings(pixels, foot, mood):
    """A torn bright line where the moat meets her, and two rings that widen from beat to beat."""
    random = np.random.default_rng(mood + 9)
    x = 0
    while x < len(foot):
        long = int(random.integers(3, 8))
        for at in range(x, min(len(foot), x + long)):
            if foot[at] >= 0:
                pixels[foot[at], at] = (*FOAM, 255)

        x += long + int(random.integers(1, 4))

    middle = LEFT + 31
    for wide, tall, tone, share in ((31, 3.6, RING, 0.6), (35, 7, FAINT, 0.4)):
        for turned in np.arange(-0.1, np.pi + 0.1, 0.6 / wide):
            if np.sin(turned * 8 + mood * 0.9 + wide) > 1 - share * 2:
                column = round(middle + (wide + mood % 3) * np.cos(turned))
                row = round(LINE + 1 + tall * np.sin(turned))
                if 0 <= column < WIDE and row < TALL:
                    pixels[row, column] = (*tone, 255)


def buffalo(mood):
    own, dry = hide(mood)
    whole = np.zeros((TALL, WIDE, 4), np.uint8)
    top = LINE - dry
    part = own[:TALL - top]
    whole[top:top + part.shape[0], LEFT:LEFT + own.shape[1]] = part
    seen = whole[..., 3] > 0
    foot = np.where(seen.any(0), TALL - seen[::-1].argmax(0), -1)
    pixels = np.zeros_like(whole)
    mirrored(pixels, whole, mood)
    pixels[seen] = whole[seen]
    rings(pixels, foot, mood)

    return Image.fromarray(pixels)
