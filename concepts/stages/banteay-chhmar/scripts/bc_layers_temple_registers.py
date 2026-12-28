"""What is carved where on the gallery's wall: every length of relief once, no scene twice.

Columns are offsets from the zone's left wall, rows the screen's. The army marches to the right, toward
the many-armed panel, as the hero does.
"""
from bc_layers_temple_carving import carving

ROAD = 152
ARMY, CROWD, SMALL = 0.745, 0.745, 0.65
BAY = 32
# (left edge, floor row) of the plain panels a carved soldier can step out of
BAYS = [(128, 152), (272, 152), (592, 104), (672, 152), (880, 152), (1128, 152)]
BAY_ROWS = 44

# painting, rows, first column, scale, left edge, right edge, lowest row
REGISTERS = [
    # by the water gate: the moat's fish, crocodiles and herons, a market over them
    ('wall-boats', (76, 115), 0, 1, -186, -78, 146),
    ('wall-boats', (76, 115), 198, 1, -78, -24, 146),
    ('wall-boats', (1, 38), 0, 1, -186, -24, 106),
    # the army on the march, the market over it, the elephants over that
    ('wall-army-b', (134, 212), 0, ARMY, -14, 128, 146),
    ('wall-army-b', (134, 212), 191, ARMY, 160, 272, 146),
    ('wall-army-b', (134, 212), 341, ARMY, 304, 356, 146),
    ('wall-daily', (4, 74), 0, CROWD, -14, 356, 88),
    ('wall-army', (15, 81), 0, SMALL, 140, 356, 36),
    # the long bay behind the cutting stage: boats under it, the army's second line over it, music above
    ('wall-boats', (40, 76), 0, 1, 470, 610, 146),
    ('wall-boats', (76, 115), 54, 1, 610, 664, 146),
    ('wall-boats', (40, 76), 140, 1, 704, 748, 146),
    ('wall-army-b', (62, 135), 0, ARMY, 470, 592, 104),
    ('wall-army-b', (62, 135), 184, ARMY, 624, 748, 104),
    ('wall-daily', (75, 146), 88, CROWD, 470, 748, 50),
    # over the pool: a house, a dog, a buffalo under a tree
    ('wall-daily', (4, 74), 392, CROWD, 756, 852, 146),
    # beside the many-armed panel: elephants below, people in a calm row above
    ('wall-army', (81, 148), 88, ARMY, 912, 950, 146),
    ('wall-army', (81, 148), 168, ARMY, 1098, 1128, 146),
    ('wall-army', (149, 217), 88, ARMY, 1160, 1262, 146),
    ('wall-daily', (146, 220), 24, CROWD, 868, 950, 96),
    ('wall-daily', (146, 220), 262, CROWD, 1098, 1262, 96),
]


def register(entry):
    """(tones, left edge, top row) of one length of carving, cut to the wall it has."""
    name, rows, first, scale, left, right, foot = entry
    wide = right - left
    last = first + int(round(wide / scale)) + 2
    tones = carving(name, rows, scale, (first, last))[:, :wide]
    if tones.shape[1] < wide:
        raise ValueError(f'{name} ends {wide - tones.shape[1]} short of {right}')

    return tones, left, foot - tones.shape[0]
