"""The upper edges of the stones one walks on, laid over the kit's own line. Each is one unbroken silver line with a
dark one right under it, brighter than anything beside it: whoever fights here must never look for the floor. What
tells one stone from the next lies under that line."""
import numpy as np
from PIL import Image

from bm_inks import MOSS, OUTLINE, STONE
from bm_kit_heap_light import patchy
from bm_scene_sanctuary_inks import BLUES

# rows of a picture: one over the walk line, two of light, one of dark, and moss that hangs lower
OVER, TALL = 1, 9
LINE = np.array(OUTLINE['heap'], float)
LONG = (9, 12, 15, 19, 24, 28)


def lengths(width, seed):
    """(first column, past its last) of one stone after another, no two next to each other of a length."""
    random = np.random.default_rng(seed)
    out, at, last = [], -int(random.integers(0, 6)), 0
    while at < width:
        long = int(random.choice([wide for wide in LONG if abs(wide - last) > 3]))
        out.append((at, at + long))
        at, last = at + long, long

    return out


def edge(width, seed, moonlit=()):
    """`moonlit`: columns the moon falls on; the stone there is paler than the rest."""
    random = np.random.default_rng(seed)
    out = np.zeros((TALL, width, 4), np.uint8)
    put = lambda row, columns, ink: out.__setitem__((OVER + row, columns), (*ink.astype(int), 255))
    for first, last in lengths(width, seed):
        mine = np.arange(max(0, first), min(width, last))
        pale = any(first <= at < last for at in moonlit)
        ramp = STONE['heap'] if pale or random.random() > 0.25 else BLUES[1:]
        put(0, mine, ramp[6])
        put(1, mine, ramp[5 if pale or random.random() < 0.5 else 4])

        # its far end has the joint's shade
        put(0, mine[-2:], ramp[5])
        put(1, mine[-2:], ramp[3])
        put(2, mine, LINE)

        # and is worn down where the next begins, but where the picture ends
        if last < width:
            put(0, mine[-1:], ramp[3])
            put(1, mine[-1:], LINE)

    return Image.fromarray(moss_under(out, seed))


def moss_under(out, seed):
    """Tongues of it that hang from the edge; the line itself stays bare."""
    size = out.shape[1::-1]
    grown = patchy(size, (13, 90), seed + 1)[0] > 0.6
    hangs = 1 + np.clip(np.round(patchy(size, (3, 90), seed + 2)[0] * 2.6 + 1), 0, 4)
    for x in np.flatnonzero(grown):
        for down in range(int(hangs[x])):
            out[OVER + 1 + down, x] = (*MOSS['heap'][max(1, 4 - down)].astype(int), 255)

    return out


# width and where the moon finds a stone, over each level of the court
LEVELS = {
    'court': dict(width=144, seed=8, moonlit=(66, 97)),
    'gate': dict(width=104, seed=12, moonlit=(4, 50)),
    'step-left': dict(width=16, seed=5, moonlit=(1, 8, 14)),
    'step-right': dict(width=16, seed=9, moonlit=(6,)),
    'rim': dict(width=10, seed=3),
}
WALKS = {f'dress/heap-walk-{name}': (lambda level=level: edge(**level)) for name, level in LEVELS.items()}
