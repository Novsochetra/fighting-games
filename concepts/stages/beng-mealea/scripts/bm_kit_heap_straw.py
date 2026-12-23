"""Dry grass that stands on the heap, clump by clump, every blade one joined stroke that bends its own way: the
pieces the zone sets by hand (bm_kit_heap_dress.py)."""
import numpy as np

# a tone a pixel, the last row on the walk line's own; dark at the root, pale where a blade bends over
CLUMPS = {
    'fan': (
        '.5.....5......',
        '..4....4...55.',
        '..3...3...4...',
        '5..3..3..33.45',
        '.4.33.3.33.4..',
        '..3223323233..',
        '....22222.....',
        '.....010......',
    ),
    'tuft': (
        '......5..',
        '.5...4...',
        '..4..4..5',
        '..3.33.4.',
        '4..333.3.',
        '.3323233.',
        '...2122..',
        '....10...',
    ),
    'bent': (
        '.......555..',
        '..5...4...5.',
        '..4..3......',
        '5.3.33..44..',
        '.4.333.3..4.',
        '.33.3323....',
        '..2322322...',
        '....2112....',
    ),
    'mound': (
        '......5.........5.....',
        '..5..4....5....4...5..',
        '...4.4.4.4..4.4...4...',
        '4...333.33.433.4.34..4',
        '.3432333233233233233.3',
        '..23222322332223232232',
        '...112211122.1121121..',
    ),
    'swept': (
        '..........5555....',
        '.......444....5...',
        '.....44...4445....',
        '...443..44....55..',
        '..333.33..3344....',
        '.3323233233.......',
        '..212122..........',
        '...101............',
    ),
}


def clump(kind, flipped=False):
    rows = np.array([list(row) for row in CLUMPS[kind]])
    art = np.full(rows.shape, np.nan)
    art[rows != '.'] = rows[rows != '.'].astype(float)

    return art[:, ::-1] if flipped else art
