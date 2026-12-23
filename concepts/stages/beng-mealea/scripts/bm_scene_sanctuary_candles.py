"""Three candles someone set at the foot of the last gate among a few marigolds: the one warm thing in the court that no
wind of hers puts out."""
from bm_inks import FLAME, MARIGOLD, OUTLINE, STONE, in_light
from bm_kit_matter import ramp
from bm_scene_sanctuary_life import from_rows

GOLD = in_light(MARIGOLD, 'heap')
# w wax with a flame over it, x in its own shade, m n a marigold and its shaded side, s t the flat stone they stand on
WAX = ramp('#8d7455', '#d9a860', '#f2dc9c')
INKS = dict(
    w=WAX[2], v=WAX[1], x=WAX[0], m=GOLD[4], n=GOLD[2], s=STONE['heap'][4], t=STONE['heap'][2], k=OUTLINE['heap'],
    r=FLAME[2], a=FLAME[4], b=FLAME[6],
)
STANDING = (
    '.....vww.......',
    '.....vwx.......',
    '.....vwx..vww..',
    '.vww.vwx..vwx..',
    '.vwx.vwxmmvwx..',
    'mmwxmvwnmmnwxmm',
    'mnnmmnnmnnmnmnn',
    'kttsssssssstttk',
)
# each flame in four beats, three rows by three
BEATS = (('.a.', '.b.', '.r.'), ('a..', 'ab.', '.r.'), ('.a.', 'ab.', '.r.'), ('..a', '.ba', '.r.'))
# (column, row over the picture's top, where in its beat it starts)
WICKS = ((5, 0, 0), (10, 2, 2), (1, 3, 1))
ROOM = 3


def candles(frame):
    rows = [list('.' * len(STANDING[0])) for _ in range(ROOM)] + [list(row) for row in STANDING]
    for left, top, start in WICKS:
        for down, row in enumerate(BEATS[(frame + start) % len(BEATS)]):
            for across, key in enumerate(row):
                if key != '.':
                    rows[top + down][left + across] = key

    return from_rows([''.join(row) for row in rows], INKS)


CANDLES = {f'fx/heap-candles-{i}': (lambda i=i: candles(i)) for i in range(len(BEATS))}
