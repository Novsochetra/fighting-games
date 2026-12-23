"""What is thrown up on the moat and lives on it, in the moat's own gold and jade in place of the Tonle
Sap's night blue: the leaping fish, the egrets that cross the sky, a balk's bow wave, the raft's wake and
the splash of whoever falls in (src/data/lake-washes.js, `moat`).

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 bm_scene_crossing_wash.py
"""
import numpy as np
from PIL import Image

from bm_art import GAME, doubled, home_of, save, shrunk
from bm_props_bits import beam
from bm_props_matter import blank, outlined, painted, put
from bm_props_parts import mossed, patched
from bm_props_wood import board
from bm_scene_crossing_parts import WATERS, clear, lay, recast

FX = GAME / 'backdrops/beng-mealea/fx'
LIFE = GAME / 'backdrops/beng-mealea/dress'
LAKE = GAME / 'sprites/lake'
# wings up, half way, down, half way
BEATS = (0, 1, 3, 4)


def fish():
    """The old leap, its silver turned to the moat's."""
    return recast(Image.open(LAKE / 'fish.png'), 24, 205, (0, 7))


def egrets():
    """The mission's own egret, far off, heading left as a flock does."""
    out = clear(23 * len(BEATS), 22)
    for i, frame in enumerate(BEATS):
        bird = Image.open(home_of(LIFE / f'egret-fly-{frame}.png')).convert('RGBA').transpose(Image.Transpose.FLIP_LEFT_RIGHT)
        small = shrunk(bird, width=22)
        out.paste(small, (i * 23, 0))

    return out


def bow_wave():
    out = clear(58, 22)
    lay(out, Image.open(home_of(FX / 'bow-0.png')).convert('RGBA'), 3, 19)
    lay(out, Image.open(home_of(FX / 'wake-1.png')).convert('RGBA').crop((40, 0, 78, 11)), 20, 20)

    return out


def wake():
    return lay(clear(121, 17), Image.open(home_of(FX / 'wake-0.png')).convert('RGBA'), 8, 13)


def splash(count=8):
    """Drawn at the heroes' density, two of its pixels to one of the world's."""
    out = clear(98 * count, 72)
    for i in range(count):
        out.paste(doubled(Image.open(home_of(FX / f'splash-large-{i}.png')).convert('RGBA')), (i * 98, 0))

    return out


def balk(line=21):
    """An old squared beam adrift and nearly under: its mossy back, the stubs of the trees that have taken
    root on it, and the water closing over the rest of it on the row `line`."""
    out = blank(72, 24)
    put(out, board(66, 13, 6, base=0.46, streak=0.3), 'old_timber', 3, 10)
    # what was let into it once: two mortices, one still with its peg
    for x in (34, 58):
        put(out, np.full((4, 5), 0.12), 'old_timber', x, 15)

    put(out, np.full((2, 3), 0.8), 'old_timber', 59, 16)
    for x, top, lean in ((15, 3, -2), (24, 7, 1), (51, 5, 2)):
        beam(out, (x + lean, top), (x, 12), 3, 'old_timber', x, base=0.52)

    torn = np.random.default_rng(4).integers(0, 6, 7)
    for i, long in enumerate(torn):
        for end in (slice(0, 3 + long), slice(69 - torn[-1 - i], 72)):
            out.light[10 + i * 2:12 + i * 2, end], out.ink[10 + i * 2:12 + i * 2, end] = np.nan, ''

    drawn = painted(outlined(patched(mossed(out, 8, 0.85, deep=4, only=('old_timber',)), 9, 3, only=('old_timber',))), 'moat')
    pixels = np.asarray(drawn).copy()
    rows, column = np.arange(24)[:, None], np.arange(72)[None]
    lap = line + np.round(np.sin(column * 0.37) * 0.8 + np.sin(column * 0.13 + 1) * 0.7)
    under = rows >= lap
    pixels[under] = 0

    # its dark goes on a little way down through the water
    seen = (np.asarray(drawn)[..., 3] > 0).any(0)
    for x in np.flatnonzero(seen):
        foot = int(lap[0, x])
        for y in range(foot, min(24, foot + 2)):
            if (x // 3 + y) % 3:
                pixels[y, x] = (*WATERS[1], 255)

        if (x * 7 % 23) > 6:
            pixels[min(23, foot), x] = (*WATERS[7 if x % 11 > 3 else 6], 255)

    return Image.fromarray(pixels)


if __name__ == '__main__':
    SHEETS = {'lake/bm-fish': fish, 'lake/bm-egret': egrets, 'lake/bm-spray': bow_wave, 'lake/bm-wake': wake, 'fx/bmSplash': splash,
              'lake/bm-drift': balk}
    for name, make in SHEETS.items():
        print(save(make(), f'sprites/{name}.png', 24))
