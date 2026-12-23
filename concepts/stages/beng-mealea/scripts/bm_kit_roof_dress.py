"""What stands, grows and lies on the ridge, so that no stretch of it looks like the last: lotus-bud
finials whole and broken, a ribbed stone that slid from higher up, a corbel block,
dry grass. For the zone's builder to set by hand, at uneven distances.

    ~/flux3-env/bin/python bm_kit_roof_dress.py    # into the game, dress/roof-kit-<name>.png
"""
import numpy as np
from PIL import Image

from bm_art import save
from bm_inks import LEAF
from bm_kit_grass import tuft
from bm_kit_matter import noise, paint
from bm_kit_pass_dress import block
from bm_kit_roof_light import BROWN, GOLD, SUNNY, WARM, painted
from bm_kit_roof_stones import roof_stone

# tones of the sunny stone, 0 its darkest: the sun on every left edge, the shade on every right one
DRAWN = dict(
    finial=(
        '.....7.....', '.....62....', '....741....', '....6521...', '...76431...', '...75532...', '..765431...', '..7635431..', '.76354321..',
        '.76354321..', '.65354321..', '.65434321..', '..654321...', '...5321....', '..7665421..', '...43211...', '..6654321..', '.766554321.',
        '.544333211.',
    ),
    stump=(
        '...77......', '..7666.77..', '..7553762..', '..64354321.', '.65344321..', '..654321...', '...5321....', '..7665421..', '...43211...',
        '..6654321..', '.766554321.', '.544333211.',
    ),
    bud=(
        '.......7766.......', '.77..76655543.....', '.655.655433332....', '77543766644443321.', '65432655533332221.', '54321.5544443321..',
        '.321...3322211....',
    ),
)
# as (how wide, how many blades, how tall, how far they spread)
TUFTS = {'grass-0': (13, (5, 8), (3, 6), 2.6), 'grass-1': (15, (7, 10), (6, 10), 2.2), 'grass-2': (21, (10, 14), (3, 8), 4.2)}


def carved(rows):
    return np.array([[np.nan if mark == '.' else float(mark) for mark in row] for row in rows])


def dry_tuft(name):
    wide, blades, tall, spread = TUFTS[name]
    tones = np.full((tall[1] + 2, wide), np.nan)
    spec = dict(blades=blades, tall=tall, spread=spread, tip=4.8)
    tuft(tones, (wide // 2, len(tones) - 1), spec, np.random.default_rng(len(name) + wide), False)

    return tones


def slid(wide=29, tall=15):
    """A ribbed stone of the slope come to rest on the ridge: its roll at its foot, its upper end broken
    off aslant, deepest on the left."""
    art = roof_stone(wide, np.random.default_rng(4))[-tall:]
    along = np.arange(wide)
    away = np.maximum(0, 6.5 - along * 0.62) + noise((32, 32), (4, 4), 5)[0, :wide] * 1.3 + 0.8
    rows = np.arange(tall)[:, None]
    art[rows < away[None]] = np.nan
    fresh = ~np.isnan(art) & np.isnan(np.vstack([np.full((1, wide), np.nan), art[:-1]]))
    art = np.where(fresh, 6.2, art)
    art[-1], art[:, -1] = 0.6, np.where(np.isnan(art[:, -1]), np.nan, 0.8)

    return painted(art, np.where(rows > tall - 5, WARM, SUNNY))


def pictures():
    made = {name: paint(carved(rows), GOLD) for name, rows in DRAWN.items()}
    made |= {name: paint(dry_tuft(name), LEAF['roof']) for name in TUFTS}
    made |= dict(ribs=slid(), block=paint(block(19, 12, 7) + 0.4, BROWN))

    return {name: Image.fromarray(picture) for name, picture in made.items()}


if __name__ == '__main__':
    for piece, picture in pictures().items():
        print(save(picture, f'backdrops/beng-mealea/dress/roof-kit-{piece}.png', 24))
