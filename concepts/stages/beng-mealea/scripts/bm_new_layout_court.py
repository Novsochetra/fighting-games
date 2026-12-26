"""The map of the Fallen Sanctuary's one screen for ChatGPT, off the floors and ledges of 24-beng-mealea-sanctuary.js:
in the colours of bm_new_layout.py, nearly black the open shaft the hoist comes up, dark blue the last gate's doorway."""
import sys

from bm_new_layout import STONE, WOOD, drawn

SHADE, DEEP, WALL, FOOT = '#2b221d', '#26364a', '#4a3a2e', 216
COURT = {
    'lake': False,
    'floors': [
        (104, 120, 168, STONE, FOOT - 168), (120, 264, 184, STONE, FOOT - 184), (264, 280, 168, STONE, FOOT - 168),
        (280, 384, 152, STONE, FOOT - 152), (296, 384, 138, STONE, 14), (107, 163, 128, STONE, 12), (216, 264, 144, STONE, 12),
        (245, 265, 120, STONE, 64),
    ],
    'blocks': [
        (0, 152, 104, FOOT, SHADE), (0, 24, 122, 38, WOOD), (0, 38, 26, 152, WOOD), (118, 78, 138, 184, STONE),
        (185, 156, 217, 184, STONE), (300, 58, 384, 138, WALL), (341, 98, 357, 138, DEEP),
    ],
    'things': [(300, 26, 384, 152), (150, 30, 236, 150), (46, 38, 66, 66)],
}

if __name__ == '__main__':
    drawn(COURT).save(f'{sys.argv[1]}/layout-court.png')
