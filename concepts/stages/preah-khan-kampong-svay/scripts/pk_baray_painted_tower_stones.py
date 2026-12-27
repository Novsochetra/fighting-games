"""Three stones that fell off the face tower's ruined wall and lie on the plain before its foot (`baray/tower-stones`), which ended
in one line: small stones of the road's sheets, whole as painted, in the tower's own colours.

    ~/flux3-env/bin/python pk_baray_painted_tower_stones.py
"""
import numpy as np

from pk_baray_painted_tones import ink, kept
from pk_road_painted_masonry import picked
from pk_road_painted_stones import toned
from pk_wall_painted_cut import LUMA, lay_on, solid

# the tower's own tones from dark to light, and how much of a stone is darker than each of them
TOWER = ('#63594a', '#7a6950', '#957d5b', '#b19366', '#c9a974', '#dfc088')
SHARES = (3, 14, 38, 74, 94, 99)
# each: its name, its column, and the row under its foot
STONES = (('-l6', 0, 140), ('p28', 17, 142), ('l34', 50, 141))
WIDE, HIGH = 70, 216


def stones():
    on = np.zeros((HIGH, WIDE, 4))
    for name, column, foot in STONES:
        piece = picked(name, 'rust')
        lights = np.percentile(piece[solid(piece)][:, :3] @ LUMA, SHARES)
        lay_on(on, toned(piece, [ink(tone) for tone in TOWER], lights), column, foot - len(piece))

    return on


if __name__ == '__main__':
    kept('tower-stones', stones(), len(TOWER))
