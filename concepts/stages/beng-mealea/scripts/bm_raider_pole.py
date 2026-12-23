"""The Pole Vaulter's bamboo, drawn a frame at a time: his pictures cut it to half its length, and a pole of one
length is what sells the vault.

It is two pixels thick. Where its line passes from one row to the next it is three for a while, the outer two
dimmer, so its outline steps half a run before its light does and the eye sees a slope, not a broken stick.
"""
from dataclasses import dataclass

import numpy as np

from bm_raider_inks import CLEAR

NODE = 14
# the light a thrust leaves: a streak over the pole and one under it, that run together in a glint before its end
THRUST = '''
sssssssssssssss..............
......wwwwwwwwwwwwwsssss.....
.............wwwwwwwwwwwww...
........................wwww.
........................wwwww
........................wwwww
........................wwww.
..............wwwwwwwwwwww...
........wwwwwwwwwwwsssss.....
...sssssssssssss.............
'''
# where in it the pole's end is
END = 23, 5


def bend(along, reach, sag):
    """How far off its straight line the pole is `along` it: nothing at his hands, `sag` at its end, each run
    of its line shorter than the one before."""
    return sag * np.clip(along / max(reach, 1), 0, 1) ** 2


def off_line(spots, hold, degrees, bent):
    """How far each pixel is from the pole's middle, told up its column or, for a steep pole, along its row: more
    than nothing on the side the light falls on, the upper or the left one."""
    x, y = spots
    turn = np.radians(degrees)
    if abs(np.cos(turn)) > 0.7:
        return (y - (hold[1] + (x - hold[0]) * np.tan(turn) + np.sign(np.cos(turn)) * bent)) * abs(np.cos(turn))

    return (hold[0] + 1 + (y - hold[1]) / np.tan(turn) - np.sign(np.sin(turn)) * bent - x) * abs(np.sin(turn))


def pole(stage, hold, degrees, back, ahead, sag=(0, 0)):
    """The pole through `hold`, pointing `degrees` up from ahead, so much of it behind his hold and so much before
    it; `sag` lifts its back and front ends out of line, in pixels."""
    along = along_it(stage.spots(), hold, degrees)

    return bamboo(stage, hold, degrees, (back, ahead), bend(-along, back, sag[0]) + bend(along, ahead, sag[1]))


def along_it(spots, hold, degrees):
    """How far each pixel is along the pole: both its ends are cut square to the rows or columns it is drawn by."""
    x, y = spots
    turn = np.radians(degrees)

    return (x - hold[0]) / np.cos(turn) if abs(np.cos(turn)) > 0.7 else (y - hold[1]) / np.sin(turn)


def bamboo(stage, hold, degrees, ends, bent):
    """A pole of which so much is behind his hold and so much before it, `bent` out of its line pixel by pixel."""
    back, ahead = ends
    along = along_it(stage.spots(), hold, degrees)
    off = off_line(stage.spots(), hold, degrees, bent)

    solid = (along >= -back) & (along <= ahead) & (np.abs(off) <= 1.25)
    ink = stage.inks.at
    out = np.select(
        [off > 0.75, off >= -0.25, off > -0.75], [ink['cloth'], ink['straw'], ink['cloth']], ink['cloth_shade']
    )
    step = np.floor(along + back).astype(int) % NODE
    out = np.where(step == NODE - 1, np.where(off >= -0.25, ink['cloth_shade'], ink['cloth_dark']), out)
    out = np.where((step == NODE - 2) & (off < -0.25), ink['cloth_shade'], out)

    return np.where(solid, out, CLEAR)


@dataclass(frozen=True)
class Bowed:
    """A pole on its foot at `spot`, bowed ahead of him by his weight: `degrees` is how its two ends lie, `bow` how far
    its middle is out of the line between them."""

    spot: tuple
    degrees: float
    long: float
    bow: float

    @classmethod
    def through(cls, spot, grip, long, bow):
        away = np.subtract(grip, spot)
        far = float(np.hypot(*away))
        out = 4 * bow * far / long * (1 - far / long)

        return cls(spot, float(np.degrees(np.arctan2(away[1], away[0]) + np.arcsin(out / far))), long, bow)

    def out_of_line(self, along):
        share = np.clip(np.asarray(along) / self.long, 0, 1)

        return 4 * self.bow * share * (1 - share)

    def at(self, along):
        """The place so far up it from its foot."""
        turn, out = np.radians(self.degrees), self.out_of_line(along)

        return (
            float(self.spot[0] + along * np.cos(turn) + out * np.sin(turn)),
            float(self.spot[1] + along * np.sin(turn) - out * np.cos(turn)),
        )

    def drawn(self, stage):
        along = along_it(stage.spots(), self.spot, self.degrees)

        return bamboo(stage, self.spot, self.degrees, (0, self.long), -self.out_of_line(along) / np.sin(np.radians(self.degrees)))


def thrust(stage, end):
    """What a level pole leaves in the air as it is thrust out as far as `end`, its lower row there."""
    return stage.painted(THRUST, end[0] - END[0], end[1] + END[1], dict(s='steel', w='white'))
