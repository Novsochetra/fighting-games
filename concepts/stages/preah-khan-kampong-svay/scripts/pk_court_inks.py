"""The inks of the Garuda Court's stone, each ramp from the lit rim to the joint round a stone, and the grade of its ground."""
import numpy as np

from pk_sheet import colour

# the grade of the whole ground, `pk_court_kit.py`'s
GRADE = {'saturation': 0.88, 'brightness': 0.9, 'dusk': 0.68}
# from the stones the sun still reaches to those at the wall's foot; the last ink is the joint round them, a step darker
RAMPS = {
    'sun': ('dca676', 'c08a60', 'b17a53', 'a36c49', '945f42', '80503b', '633f33', '4b3330'),
    'day': ('c08c62', 'a5714e', '986444', '8b593e', '7d4f39', '6b4333', '53372f', '41302e'),
    'dusk': ('a97b55', '8f6148', '835640', '774c39', '6b4435', '5c3a31', '49312d', '3a2e2d'),
    'foot': ('8c654d', '765141', '6b483a', '614035', '573a32', '4c342f', '3e2d2c', '332b2b'),
    'red': ('dc8e5c', 'be6a46', 'b05c3e', 'a25037', '934632', '7d3b2e', '61302a', '472a2a'),
    # the sandstone of a footing and of a fallen coping
    'buff': ('dcb484', 'c09a6e', 'b08a60', 'a07c56', '90704e', '7a5d43', '5a4536', '40352f'),
    # and of the paving under every foot, with its older slabs
    'paving': ('ffe1a1', 'eec487', 'd1a673', 'bd9367', 'aa8056', '8b6849', '604d3e', '39322f'),
    'paving-old': ('f6cf8f', 'ddb27b', 'bb9263', 'aa8059', '966f4c', '7d5d43', '574639', '36302e'),
    # and the wall of the guardians, on their painter's own inks
    'wall-sun': ('e5cc8e', 'c7b27e', 'b9a475', 'a08e68', '8d7b5e', '776852', '555549', '363b3a'),
    'wall-day': ('b09c70', '94835f', '867558', '7a6b53', '6d614d', '5c5545', '494a42', '333837'),
    'wall-dusk': ('8d7d5f', '766b55', '6a604e', '5f5748', '545045', '494a42', '3c413c', '2e3536'),
    'wall-foot': ('756b55', '625b4b', '575246', '4d4b42', '45463f', '3e423d', '353b39', '2a3336'),
    # laterite that stands farther off, paler for the air before it, with the sun behind it
    'far': ('dcae7a', '94755a', '856650', '755844', '6a5140', '5c4a3d', '4d4238', '443c36'),
    'far-red': ('e09a6a', 'a06a50', '8f6049', '815541', '734c3c', '634437', '4f3f38', '443c36'),
}


def inks(ramp):
    return np.array([colour(code) for code in RAMPS[ramp]])
