"""Leaves the Dry Forest has let fall, blown together in a low heap: broad dipterocarp leaves a few pixels long that
lie over one another, each with its pale half, its shaded half and its stalk, gold and tan where the sun reaches
the heap and going olive and teal to its lower right.

    dress/fo-leaves-low.png

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_zone_forest_litter.py
"""
from sp_zone_forest_ink import canvas, put, saved, shadow_under

# a leaf as it lies: 1 the half in the sun, 2 the other, 3 its shaded edge, 4 its rib or its stalk
LEAVES = {
    'broad': ['..111..', '.114411', '4422222', '..2233.'],
    'tipped': ['....11', '..1142', '.11422', '14422.', '4.33..'],
    'fallen': ['11....', '1411..', '224411', '.22243', '...33.'],
    'curled': ['..111.', '.13331', '.11224', '..222.'],
    'short': ['.111.', '14422', '.2233'],
    'edge': ['.1111.', '444422', '..233.'],
}
TONES = {
    'gold': ['dcb964', 'b08c42', '80662f', '5f4c2a'],
    'tan': ['c89c60', '996f42', '6b4e32', '54402e'],
    'straw': ['e6cd8c', 'c4a255', '8f743a', '6c5830'],
    'olive': ['a89c54', '7c7a44', '56593a', '484a33'],
    'brown': ['a87c4c', '7a5836', '56402e', '483629'],
    'cool': ['7c8a62', '586a54', '3c5650', '37484a'],
}
# the heap under them, a column at a time from x 2, by rows: leaves already gone to mould
HEAP = [1, 2, 3, 5, 6, 7, 8, 8, 7, 6, 6, 5, 5, 5, 5, 6, 6, 7, 7, 7, 6, 6, 5, 5, 4, 4, 3, 3, 2, 1]
MOULD = ['64543a', '564a38', '4a4639', '3d4841']
# from the back of the heap to its front: (x, row, how it lies, its colour)
LAID = [
    (7, 0, 'short', 'gold'), (20, 1, 'fallen', 'olive'), (10, 2, 'fallen', 'brown'), (3, 2, 'tipped', 'tan'),
    (16, 2, 'broad', 'brown'), (25, 4, 'broad', 'cool'), (7, 4, 'broad', 'straw'), (20, 5, 'tipped', 'gold'),
    (13, 6, 'broad', 'olive'), (0, 7, 'broad', 'brown'), (25, 7, 'short', 'olive'), (30, 8, 'short', 'cool'),
    (8, 8, 'short', 'gold'), (18, 8, 'broad', 'tan'),
]
# and one that lies by itself
LOOSE = [(37, 8, 'broad', 'gold')]
FLOOR = 11


def leaf(array, x, y, shape, tones):
    """over the shade it throws on the leaves to its lower right"""
    spots = [(x + dx, y + dy, int(ink) - 1) for dy, row in enumerate(LEAVES[shape]) for dx, ink in enumerate(row) if ink != '.']
    for px, py, _ in spots:
        if py + 1 < FLOOR and px + 1 < array.shape[1] and array[py + 1, px + 1, 3]:
            put(array, px + 1, py + 1, MOULD[2])

    for px, py, ink in spots:
        if py < FLOOR:
            put(array, px, py, TONES[tones][ink])


def heap():
    array = canvas(45, FLOOR + 2)
    for i, tall in enumerate(HEAP):
        for up in range(tall):
            put(array, 2 + i, FLOOR - 1 - up, MOULD[min(3, (i + (i * up) % 3) // 9)])

    for x, y, shape, tones in LAID + LOOSE:
        leaf(array, x, y, shape, tones)

    shadow_under(array, 2)

    return array


if __name__ == '__main__':
    saved(heap(), 'dress/fo-leaves-low.png')
