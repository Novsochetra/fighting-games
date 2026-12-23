"""The bats of the passages, hanging and flying at us, and the swifts far off over the trees. The flyers
are drawn as one half and mirrored. Their swarm is in bm_life_swarm.py, the sleeper's letters in
bm_life_bats_rows.py."""
import numpy as np
from PIL import Image

from bm_inks import CLAY, EARTH, IRON, STONE
from bm_life_bats_rows import HANGING
from bm_life_grid import banked, grid, key, placed, ringed, turned

# warm brown, or they would be one more stone of the slate they hang on
BAT = key(b=EARTH[2], B=EARTH[3], o=CLAY[1], e=EARTH[5], m=EARTH[1], w=EARTH[3], f=EARTH[3], s=EARTH[0])
# asleep in the dark of the vault: near as dark as it is, with a cool rim down the side the day comes from
SLEEPER = key(
    r=IRON[3], w=EARTH[1], d=EARTH[0], b=EARTH[2], F=EARTH[4], G=EARTH[3], H=EARTH[2], h=EARTH[1], k=EARTH[0], E=EARTH[2], o=EARTH[5],
)
# the right half of each beat, its first column the middle of the body
BEATS = (
    '........w.|.......wmw|.......wmm|.o....wmmw|Bb...wmmsw|Be..wmmms.|bbwwmmsw..|bbmmsw....|b.mw......|b.........|..........',
    '..........|..........|..........|.o....wwww|Bb..wwmmmw|Bewwmmmmsw|bbmmmmsmw.|bbmsmw.w..|b.w.......|b.........|..........',
    '..........|..........|..........|.o........|Bb........|Bewwwwwwww|bbmmmmmmmw|bbmsmmsmw.|b..w..w...|b.........|..........',
    '..........|..........|..........|.o........|Bbww......|Bemmww....|bbmmmmw...|bbsmmmmw..|b..wsmmw..|....wsmw..|......w...',
    '..........|..........|..........|.o........|Bbw.......|Bemw......|bbmmw.....|bbmmmw....|b.wmmw....|...smw....|....w.....',
    '..........|..........|....www...|.o.wmmmw..|Bbwmmmmmw.|Bemmmswmmw|bbmms..wmw|bbmw....w.|b.........|b.........|..........',
)
SWIFT = key(k=STONE['roof'][1], K=STONE['roof'][2])
SWIFTS = (
    'k.......k|.kk.k.kk.|..KkkkK..|....k....',
    '.k.....k.|..k.k.k..|..KkkkK..|....k....',
    '.........|kkK.k.Kkk|..kkkkk..|....k....',
    '....k....|..KkkkK..|.kk.k.kk.|k.......k',
)


def rows(drawing):
    return drawing.replace('|', '\n')


def whole(half):
    """Both wings, the body's middle column once."""
    right = grid(rows(half), BAT)
    out = Image.new('RGBA', (right.width * 2 - 1, right.height))
    out.paste(turned(right), (0, 0))
    out.paste(right, (right.width - 1, 0))

    return out


def sleeper(letters):
    """She hangs by two thin hooks from the edge of a stone: without that line her feet would be ears."""
    beast = placed(BAT_FRAME, [(ringed(grid(letters, SLEEPER), IRON[0]), 1, 2)])
    edge = grid('.kkkkkkk.|...F.F...|...F.F...'.replace('|', '\n'), {'k': SLEEPER['d'], 'F': SLEEPER['G']})

    return placed(BAT_FRAME, [(beast, 0, 0), (edge, 2, 0)])


def flock(size, small, members, frames, colours):
    """Many small ones in one picture, each on its own beat and its own small round in the air, leaning
    into its turn."""
    out = []
    for i in range(frames):
        parts = []
        for member, (x, y) in enumerate(members):
            turn = 2 * np.pi * i / frames + member * 1.7
            picture = grid(banked(small[(i + member) % len(small)], 1.2 * np.sin(turn)), colours)
            parts.append((picture, round(x + 2.4 * np.cos(turn)), round(y - 1 + 1.6 * np.sin(turn))))

        out.append(placed(size, parts))

    return out


# one frame for the sleeper and the flyer, or a bat would drop as it lets go of the roof
BAT_FRAME = (24, 20)
# loose, the three on the right close to one another and one that lags
FLOCK = ((3, 12), (20, 9), (29, 4), (35, 11))


def pictures():
    return {
        'bat-hang': [sleeper(letters) for letters in HANGING],
        'bat-fly': [placed(BAT_FRAME, [(ringed(whole(half), IRON[0]), 1, y)]) for half, y in zip(BEATS, (4, 3, 2, 1, 0, 2))],
        'swift': [grid(rows(each), SWIFT) for each in SWIFTS],
        'swifts': flock((48, 20), SWIFTS, FLOCK, 8, SWIFT),
    }
