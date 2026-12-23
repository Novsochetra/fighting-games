"""What grows and gathers on a floor: moss lying over a kerb, and leaves the wind left in a drift."""
import numpy as np

from bm_props_hides import rubble
from bm_props_matter import blank, drawn, lay
from bm_props_worn import sunlit

# the rows of a moss cushion that hang under the line it grows on: its `sink` in beng-mealea-props.js
HANGS = 5


def cushion(out, left, wide, line, seed, deep=6, hang=4, ink='moss'):
    """Moss over the edge at the row `line`: strand by strand, each its own length and light, in two or
    three humps, so its top steps and its foot is torn."""
    random = np.random.default_rng(seed)
    share = (np.arange(wide) + 0.5) / wide
    humps = 0.62 + 0.38 * np.sin(share * np.pi * 2.6 + seed) * np.sin(share * np.pi * 5.3 + seed * 2)
    high = np.sin(share * np.pi) ** 0.45 * humps * deep
    for i in range(wide):
        tuft = 1 if random.random() < 0.3 else 0
        top = line - max(1, round(high[i])) - tuft
        foot = line + (int(random.integers(1, hang + 1)) if i % 3 != 1 and 0.06 < share[i] < 0.94 else 0)
        own = random.choice((-0.1, 0, 0, 0.1))
        for y in range(max(0, top), min(out.height, foot + 1)):
            down = (y - top) / max(3, foot - top)
            light = np.interp(down, (0, 0.18, 0.4, 0.7, 1), (0.98, 0.84, 0.62, 0.4, 0.2)) + own
            out.light[y, left + i], out.ink[y, left + i] = np.clip(light + 0.08 * (y == top + tuft), 0.06, 1), ink

    return out


def moss(kind=0):
    """A low cushion run over the kerb of the mossy ground."""
    wide = (30, 24)[kind]

    return cushion(blank(wide, 13), 0, wide, 8, 3 + kind * 5, deep=(6, 5)[kind])


def moss_in_joint():
    """Dry moss filling the joint of two capping stones, a little of it out over their backs."""
    out = blank(34, 14)
    rubble(out, [(1, 3, 16, 11), (16, 4, 17, 10)], 77, odd=(1,))
    sunlit(out, 3, 0.7)
    cushion(out, 8, 17, 5, 6, deep=3, hang=6)

    return out


# curled dry leaves, big enough to be told one from another
LEAVES = (
    ('..hhh...', 'hhhoomm.', '.koommdk', '..kkkk..'), ('...hhk', '.hhomk', 'hhomdk', 'homdk.', 'kkk...'),
    ('hh......', 'khhoo...', '.khoomm.', '..kommdk', '...kkkk.'), ('.hhhoo..', 'hoooommd', 'kkddddkk'),
    ('..hh.', '.hhok', 'hhomk', 'homdk', '.kdk.'), ('.....hh', '..hhoom', 'hhoommk', '.kddkk.'),
)
TONES = dict(h=0.84, o=0.62, m=0.44, d=0.28, k=0.06)


# by the moat some come down green
WET = ('rust_cloth', 'straw', 'leaf', 'rust_cloth', 'earth')


def leaf(kind, ink):
    return drawn(LEAVES[kind], {letter: (ink, light) for letter, light in TONES.items()})


def drift(width, height, seed, inks=('rust_cloth', 'straw', 'laterite', 'earth')):
    """A low drift of fallen leaves, higher at one end, each lying its own way, a few blown clear of it."""
    random = np.random.default_rng(seed)
    out = blank(width, height)
    peak = width * (0.38, 0.6)[seed % 2]
    crest = lambda x: (height - 4) * np.exp(-(((x - peak) / (width * 0.3)) ** 2))
    for x in range(4, width - 4):
        shade = slice(height - max(1, round(crest(x) * 0.8)), height)
        out.light[shade, x], out.ink[shade, x] = 0.12, 'earth'

    order = random.permutation(np.linspace(0, width - 8, round(width / 2.2)))
    for i, left in enumerate(order):
        rise = crest(left + 4) * (1 - i / len(order)) * random.uniform(0.8, 1.1)
        piece = leaf(int(random.integers(len(LEAVES))), inks[int(random.integers(len(inks)))])
        lay(out, piece, left, height - piece.height - rise)

    return out
