"""Her on her way home, at each of her sizes: her hair is that of her last full picture made smaller, with its line and
the light along it drawn again, as nothing made smaller keeps its lines, and her face is drawn by hand on it: the fringe
from the same parting, one strand on her brow, the far cheek in the shade, her lashes down. The gold comes into her hair
from the ends of it up, lock by lock."""
import numpy as np

from bm_ap_edges import outlined
from bm_ap_home import mapped
from bm_ap_inks import CLEAR, FACE_INKS, GOLD_INKS, HAIR_INKS, LINE, SOFT_INKS, WARM_INKS
from bm_ap_light import WARMED
from bm_ap_rim import rimmed

HALF = [
    '..........aa.....', '.........aeca....', '........aaeeca...', '.......acaefdca..', '......acdaeffdca.', '.....acecaeffeca.',
    '....acdcaeefffdca', '...acddcaeefffdca', '..acdddaeeefffdca', '..aadddaeeeeeedca', '.aaaaaaadeeeebaaa', 'acddddddceeedbccb',
    'acbbbbbcdeeedcbcb', 'adeeeeeddeeedceda', 'a0eeeeee0eeedeeea', 'ac0eeee0ceeec0ee0', 'acc0000cdeeedc00b', 'aeddccddeeeecdccb',
    'aeeeeeeeeeeebdccb', 'aeffffeeeeefaccb.', 'aeffffeeeeefbccb.', 'aeffffeeeedcaccb.', 'aeeffeeeeeabcccb.', 'aeeeeeeeeeeccccb.',
    'adeeeeaeeeeeaccb.', '.adeeeeaaaaaccb..', '.acdeeeebbbcccb..', '..acdeeeeedccb...', '...acdddddccb....', '....abcccccb.....',
    '......aaaaa......',
]
THIRD = [
    '........a....', '.......aca...', '......aaeca..', '.....acaefca.', '....acaeffca.', '...acdaeffdca', '..acddaeeedca', '.aaaaadeedaaa',
    'acdddddeedccb', 'aceeeedeedceb', 'a0eeee0eec0e0', 'ac0000ceedc0b', 'aeddddeeedccb', 'aeffeeeefdcb.', 'aeffeeeebacb.', 'aeeeeeeeeccb.',
    'adeeeaeeeacb.', '.adeeeaaaccb.', '.acdeeeedcb..', '..acdddccb...', '....aaaa.....',
]
QUARTER = [
    '......a...', '.....aca..', '....aaeca.', '...acaefca', '..acdaefcb', '.acddeeecb', 'acdeeeeecb', 'aemmmeemmb', 'aeeeeeeecb', 'aefeeeeccb',
    'aeeeeebccb', 'aeemeemccb', '.ademmecb.', '.acdeedcb.', '..aabcba..',
]
FLOWER = ['.fff.', 'ffdff', 'fdbdf', 'ffdff', '.f.f.']
BUD = ['.f.', 'fbf', '.f.']
# hardly more than her light: her face has gone into it, and what is left of her hair is a rim that still has its parting
# and the point it ends in
ASLEEP = [
    '......aabaa......', '....aabbcabaa....', '...abbbcccabba...', '..abbccccccabba..', '..abbcddddcabba..', '.abbcdeeeedcabba.',
    '.abbdeeeeeedcbba.', 'abbcdeeeeeeedbbba', 'abbdeeefffeeedbba', 'abbdeefffffeedbba', 'abbdeefffffeedbba', 'abbdeefffffeedbba',
    'abbdeeefffeeecbba', 'abbcdeeeeeeedcbba', '.abbdeeeeeeedbba.', '.abbcdeeeeedcbba.', '.aabbcdeeedcbbaa.', '..abbbcdddcbbba..',
    '..aabbbcccbbbaa..', '...abbbbabbbba...', '...aabbbabbbaa...', '....aabbabbaa....', '.....aababaa.....', '......aabaa......',
    '.......aaa.......', '........a........',
]
# her hair as gold: its line, its shade, the body of it and a lighter strand; and what one strand is while the gold is
# just coming into it
GILT = np.arange(max(SOFT_INKS) + 1)
GILT[list(WARM_INKS)] = GOLD_INKS[0], SOFT_INKS[0], GOLD_INKS[1], GOLD_INKS[2]
COMING = np.arange(max(SOFT_INKS) + 1)
COMING[list(WARM_INKS)] = GOLD_INKS[0], SOFT_INKS[1], SOFT_INKS[1], GOLD_INKS[1]
RUNS = 3
# in the middle of a lock it is so many pixels further up than at the edges of it
POINTED = 9
# under her chin, from its point down: half the gap on every row, then the parting her hair falls to both sides of, which
# opens wider again so many rows above its ends
HOLLOW, OPENS = (3.5, 3.5, 2.5, 2.5, 1.5, 1.5), 5


def reduced(grid, middle, share, shade):
    """The most of what lies under each pixel of her made smaller about the middle of her face: her line counts for less,
    as it is drawn again, and her `shade` as much as there is room for it."""
    out = np.full(grid.shape, CLEAR)
    weight = np.ones(max(HAIR_INKS) + 1)
    weight[[LINE, HAIR_INKS[1]]] = 0.5, shade
    weight[list(HAIR_INKS[5:])] = 1.2
    for y in range(int(middle[1] * (1 - share)), int(middle[1] + (len(grid) - middle[1]) * share)):
        for x in range(int(middle[0] * (1 - share)), int(middle[0] + (len(grid[0]) - middle[0]) * share)):
            left, top = ((np.array((x, y)) - middle) / share + middle).round().astype(int)
            block = grid[max(top - 1, 0) : top + 1, max(left - 1, 0) : left + 1].ravel()
            if len(block):
                out[y, x] = np.argmax(np.bincount(block, minlength=len(weight)) * weight)

    return out


def gilded(grid, tip, thresholds):
    """The gold has come so far up each lock from the point her hair ends in, by its share of her height."""
    solid = grid != CLEAR
    rows = np.nonzero(solid.any(1))[0]
    high = rows[-1] - rows[0]
    out = grid.copy()
    for y in rows:
        along = np.nonzero(solid[y])[0]
        wide = max(along[-1] - along[0], 1)
        place = (along - along[0]) / (wide + 1) * len(thresholds)
        lock = place.astype(int)
        above = (rows[-1] - y) - np.array(thresholds)[lock] * high - POINTED * (0.5 - np.abs(place - lock - 0.5))
        inks = grid[y, along]
        out[y, along] = np.select([above < -RUNS, above < 0], [GILT[inks], COMING[inks]], inks)

    return out


def parted(gold, dark, chin, reach):
    """Under her chin her hair opens and the gold comes last, or it would be a beard: `reach` pixels to both sides of the
    parting it is still the `dark` it was."""
    out = gold.copy()
    solid = gold != CLEAR
    last = np.nonzero(solid.any(1))[0][-1]
    ends = np.nonzero(solid[last])[0].mean()
    for y in range(chin[1] + 1, last + 1):
        down = (y - chin[1]) / (last - chin[1])
        aside = np.abs(np.arange(solid.shape[1]) - round(chin[0] + (ends - chin[0]) * down))
        inner = solid[y] & (aside <= reach * (1 - 0.5 * down))
        out[y, inner] = dark[y, inner]
        step = y - chin[1] - 1
        gap = max(HOLLOW[step] if step < len(HOLLOW) else 0.5, (y - last + OPENS) / 2.4)
        out[y, solid[y] & (aside < gap + 1)] = WARM_INKS[0] if reach else GOLD_INKS[0]
        out[y, aside < gap] = CLEAR

    return out


def combed(grid, bottom, parting):
    """Her crown at this size: gold, the light on it one band along its round, the parting, and nothing else."""
    solid = grid != CLEAR
    first = np.nonzero(solid.any(1))[0][0]
    top = np.nonzero(solid[first])[0]
    grid[first - 1, top[2:-2]] = GOLD_INKS[1]
    middle = top.mean()
    for y in range(first - 1, bottom):
        along = np.nonzero(grid[y] != CLEAR)[0]
        part = parting + (bottom - y) * 0.3
        round_it = y - first + 0.1 * (along - middle) ** 2 * (along < part)
        grid[y, along] = np.where((round_it > 2) & (round_it < 5) & (along < part - 1), GOLD_INKS[2], GOLD_INKS[1])
        grid[y, along[np.abs(along - part) < 0.6]] = GOLD_INKS[0]
        grid[y, along[[0, -1]]] = GOLD_INKS[0]

    grid[first - 1, top[2:-2]] = grid[first, top[[0, 1, -2, -1]]] = GOLD_INKS[0]

    return grid


def smaller(big, share, face, flower, thresholds, shade=0.8, throat=None, crown=None):
    """`big` draws her last full picture; `face` and `flower` are a map and where its corner lies from the middle of her
    face. `throat`: the point of her chin from there, and how far her hair stays dark beside it; `crown`: the row it is
    combed down to and where its parting is there."""

    def drawn(size, middle):
        whole = big()
        hair = np.where(np.isin(whole, (*FACE_INKS, *GOLD_INKS)), HAIR_INKS[2], whole)
        dark = WARMED[rimmed(outlined(reduced(hair, np.array(middle), share, shade)))]
        grid = gilded(dark, middle, thresholds)
        if throat:
            across, down, reach = throat
            grid = parted(grid, dark, (middle[0] + across, middle[1] + down), reach)

        if crown:
            grid = combed(grid, middle[1] + crown[0], middle[0] + crown[1])

        for rows, (left, top) in filter(None, (face, flower)):
            mapped(grid, rows, middle[0] + left, middle[1] + top)

        return grid

    return drawn
