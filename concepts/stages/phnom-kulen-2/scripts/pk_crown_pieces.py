"""The pieces of the Open Crown. `PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python pk_crown_pieces.py`"""
from pk_pieces import make

METAL = {'multiply': (1.08, 1.1, 1.18), 'saturation': 0.68}
LAMP = {'multiply': (1.04, 1.02, 1.04), 'saturation': 0.95}
# the wreck lies a stone's throw behind the fight: darker than the walked stones, and with the dusk's air on it
WRECK = {'multiply': (0.6, 0.62, 0.72), 'saturation': 0.8, 'lift': (34, 36, 52)}
DUSK = {'multiply': (0.28, 0.28, 0.34), 'saturation': 0.4, 'lift': (88, 84, 112)}

NEAR = {
    'beam-long': ('things', (40, 28, 876, 204), 5.6, METAL),
    'beam-short': ('things', (944, 72, 1504, 200), 5.6, METAL),
    'rib': ('things', (264, 240, 636, 648), 4.6, METAL),
    'rib-bent': ('things', (796, 300, 1204, 648), 4.6, METAL),
    'hatch': ('things', (1072, 676, 1512, 968), 5, METAL),
    'cable-stones': ('things', (28, 764, 524, 968), 5.8, METAL),
}
# the alien light stays pale yellow: on the metal's sheet it would turn grey
LAMPS = {
    'lamp': ('things', (600, 712, 748, 968), 6.4, LAMP),
    'lamp-dark': ('things', (844, 712, 988, 968), 6.4, LAMP),
}
SHIP = {'ship': ('ship', (0, 152, 1532, 832), 4.6, WRECK)}
HALF_WAY = {
    'dusk-rib': ('things', (264, 240, 636, 648), 3.8, DUSK),
    'dusk-rib-bent': ('things', (796, 300, 1204, 648), 3.8, DUSK),
    'dusk-stones': ('things', (28, 764, 524, 968), 4, DUSK),
}

if __name__ == '__main__':
    make('crown', {'near': (NEAR, 32), 'lamps': (LAMPS, 16), 'ship': (SHIP, 24), 'half-way': (HALF_WAY, 8)}, (), {'saturation': 0.8})
