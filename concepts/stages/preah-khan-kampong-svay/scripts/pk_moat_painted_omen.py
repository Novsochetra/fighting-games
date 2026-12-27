"""What passes over the Lily Moat once: Krut's shadow (`fx/krut-overhead`), his own frame with the wings spread, whole and as large as he is
in the game, every pixel of it in one tone; and the herons that are up before it (`fx/heron-dusk-*`), those of the last water of the lake
(`pk_baray_painted_egrets.py`, out of `baray-things`) in this evening's light, and in the same size and light two more (`pk_dust_own.py`),
one at rest and one that cleans its feathers.

    ~/flux3-env/bin/python pk_moat_painted_omen.py
"""
import numpy as np
from PIL import Image

from pk_baray_painted_egrets import HIGH, WIDE, birds
from pk_dust_own import things
from pk_fewer_lines import fewer
from pk_moat_painted_keep import ASSETS, BARE, kept
from pk_moat_painted_tones import graded
from pk_wall_painted_cut import LUMA, flip, lay_on, mended, solid

FX = BARE / 'fx'
# his sheet, the frame of it, how many of its pixels one of the game's is, and its tone: the darkest of the water. With the wings so high he
# is a bird at a glance; those of the frame that hangs level are two dark hills
SHEET, FRAME, DENSITY, SHADE = ASSETS / 'sprites' / 'enemies' / 'krut.png', (364, 6 * 296, 2 * 364, 7 * 296), 2, (28, 31, 30)
# those that look to the right, the one that feeds, whose legs the key had eaten through (they are mended by hand), and a heron's light in
# the dusk: its legs, its shade, its feathers
POSES, FEEDS = 5, 1
FEATHERS = ((40, (48, 38, 32)), (100, (112, 80, 54)), (165, (150, 116, 82)), (205, (182, 148, 106)), (245, (214, 184, 138)))

# the two that sit: how many columns and rows they have too many beside the others, the lines with an eye or a beak on them, which stay, and
# how many columns their foot is from the left of the picture, where the others have theirs
SITTING = (('egret-rests', (6, 8, (4, 5), (2,)), 12), ('egret-cleans', (7, 9, (9,), (2, 5, 6)), 12))
# where each of the tones begins that the others have in this light: its legs and its eye, its shade, its feathers
DUSK = ((0, (60, 46, 36)), (100, (137, 104, 72)), (170, (150, 116, 82)), (208, (168, 134, 96)), (221, (187, 153, 111)), (236, (205, 174, 129)))


def sits(kind, less, foot):
    """Turned over, as the others look to the right."""
    bird = flip(fewer(things(kind)[0], *less)).copy()
    starts, tones = zip(*DUSK)
    bird[..., :3] = np.array(tones, float)[np.searchsorted(starts, bird[..., :3] @ LUMA, side='right') - 1]
    left = foot - np.flatnonzero(solid(bird)[-1])[0]

    return lay_on(np.zeros((HIGH, WIDE, 4)), bird * solid(bird)[..., None], left, HIGH - len(bird))


def shade():
    own = np.array(Image.open(SHEET).convert('RGBA').crop(FRAME))[::DENSITY, ::DENSITY, 3] > 0
    rows, columns = np.flatnonzero(own.any(1)), np.flatnonzero(own.any(0))
    own = own[rows[0]:rows[-1] + 1, columns[0]:columns[-1] + 1]

    return np.where(own[..., None], (*SHADE, 255.0), 0)


if __name__ == '__main__':
    kept('krut-overhead', shade(), folder=FX)
    herons = graded(np.concatenate(birds()[:POSES], 1), FEATHERS, 9, rounds=0)
    for number in range(POSES):
        own = mended('heron-feeds') if number == FEEDS else herons[:, number * WIDE:(number + 1) * WIDE]
        kept(f'heron-dusk-{number}', own, folder=FX)
    for number, who in enumerate(SITTING, POSES):
        kept(f'heron-dusk-{number}', sits(*who), folder=FX)
