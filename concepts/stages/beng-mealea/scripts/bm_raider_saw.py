"""The Sawyer's long saw, drawn a frame at a time: a stick to hold, a steel blade with its teeth on the
underside, a wooden bar at its end."""
import numpy as np

from bm_raider_inks import CLEAR

BLADE = 30
TOOTH = 3
# steel and its shine from hilt to end, a length of blade and the ink of it
SHINE = ((5, 'steel_shade'), (4, 'steel'), (3, 'white'), (5, 'steel'), (8, 'steel_shade'), (5, 'steel'))


def along_the_blade(spots, hold, degrees):
    """Every pixel told as so far along the saw from his hold and so far off its middle."""
    x, y = spots
    turn = np.radians(degrees)
    along = (x - hold[0]) * np.cos(turn) + (y - hold[1]) * np.sin(turn)
    off = (y - hold[1]) * np.cos(turn) - (x - hold[0]) * np.sin(turn)

    return along, off


def steel(inks, along, off):
    """Bands of light that lean across the blade, and its lit back."""
    place = np.clip(along - off * 0.7, 0, BLADE - 1)
    out = np.full(along.shape, inks.at['steel'])
    start = 0
    for length, name in SHINE:
        out[(place >= start) & (place < start + length)] = inks.at[name]
        start += length

    return np.where(off >= 1.5, inks.at['steel'], out)


def saw(stage, hold, degrees, reach=8, tail=5, flat=1, end=True, over=False):
    """The saw through `hold`, pointing `degrees` up from ahead: the blade begins `reach` before his hold,
    the stick ends `tail` behind it. `flat` narrows it, as it looks lying on the floor; without its `end` it is the
    blade alone, that end being down in the cut; turned `over`, its teeth are on top."""
    inks = stage.inks
    along, off = along_the_blade(stage.spots(), hold, degrees)
    off = -off * flat if over else off * flat
    blade = along - reach

    stick = (along >= -tail) & (blade < 2) & (off >= -1) & (off < 1)
    plate = (blade >= 0) & (blade < BLADE) & (off >= -2) & (off < 2.5)
    teeth = (blade >= 1) & (blade < BLADE) & (off >= -3) & (off < -2) & (np.floor(blade) % TOOTH < 2)
    bar = (blade >= BLADE) & (blade < BLADE + 3) & (off >= -4) & (off < 4)

    out = np.full(along.shape, CLEAR)
    out[plate] = steel(inks, blade, off)[plate]
    out[teeth] = inks.at['white']
    out[stick] = np.where(off >= 0, inks.at['hide'], inks.at['hide_shade'])[stick]
    if end:
        out[bar] = np.where((blade < BLADE + 1.5) | (off >= 3), inks.at['hide'], inks.at['hide_shade'])[bar]

    return out


def spun(stage, middle, degrees, flat=1, tail=5):
    """The saw out of his hands, told by its middle."""
    turn = np.radians(degrees)

    return saw(stage, (middle[0] - 18 * np.cos(turn), middle[1] - 18 * np.sin(turn)), degrees, tail=tail, flat=flat)
