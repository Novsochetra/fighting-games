"""Water thrown up in a pool of this road (assets/sprites/fx, a pixel to a world pixel, its surface on row `SURFACE`):
`pkSplash`, where a crane's load falls in: jets of unlike height to both sides of it (`pk_fx_spray.py`), drops, and rings running
out; `pkPlop`, where a raider's stone breaks in it, whose crown is out of the first row of the painting `pk-fx-water`.

    ~/flux3-env/bin/python concepts/stages/preah-khan-kampong-svay/scripts/pk_fx_splash.py
"""
import numpy as np

from pk_fx_lib import light_of, painted
from pk_fx_spray import BODY, FALLS, FOAM, PALE, Jet, Water
from pk_strip import strip

# a crown in the painting, down to the row its water stands in, and the column its two sheets part at
CROWNS = {'small': ((74, 9, 98, 22), 12), 'middle': ((108, 7, 149, 24), 20)}


def crown(name):
    box, _ = CROWNS[name]
    light = light_of(painted('pk-fx-water', box))

    return np.where(light > 0.17, np.digitize(light, [0.33, 0.62, 0.76]), -1)


class Pool(Water):
    """Water that what falls in it `stands` in the middle of, so many px to each side."""

    def __init__(self, size, surface, stands):
        super().__init__(size, surface)
        self.stands, self.middle = stands, size[0] // 2

    def ring(self, half, worn):
        """Its near side bright and its far side dull, broken up as it wears."""
        high = max(1.2, half * 0.12)
        steps = int(half * 7)
        for i in range(steps):
            angle = 2 * np.pi * i / steps
            wave = np.sin(angle * 5 + half) * 0.5 + np.sin(angle * 11 + half * 2) * 0.5
            if wave > 1 - 1.9 * worn:
                continue

            near = np.sin(angle) > 0
            # what fell in stands before the far side of its rings
            if not near and abs(half * np.cos(angle)) < self.stands:
                continue

            x, y = self.middle + half * np.cos(angle), self.surface + 1 + high * np.sin(angle)
            self.dot(x, y, FOAM if near and wave < 0.1 else PALE if near else BODY)

    def sheets(self, name, apart, sunk):
        """The crown's two halves drawn apart, `sunk` rows of each already back in the water."""
        whole = crown(name)
        part = CROWNS[name][1]
        rows, columns = np.indices(whole.shape)
        if apart:
            # each half leans out from what fell between them, its torn inner edge in foam
            from_middle = np.abs(columns - part + 0.5) - 0.5 - (len(whole) - rows) * 0.45 - (rows * 7 % 3)
            whole = np.where(from_middle < 0, -1, np.where((from_middle < 1) & (whole >= 0), FOAM, whole))

        kept = whole[:max(0, len(whole) - sunk)]
        for half, left in ((kept[:, :part], self.middle - part - apart), (kept[:, part:], self.middle + apart)):
            top = self.surface - len(kept) + 1
            for (y, x), tone in np.ndenumerate(half):
                if tone >= 0:
                    self.dot(left + x, top + y, tone)

    def drops(self, thrown, time):
        for i, (across, up) in enumerate(thrown):
            y = up * time - FALLS * time * time / 2
            x = self.middle + across * time
            if y <= 0:
                continue

            self.dot(x, self.surface - y, FOAM)
            if i % 3 == 0:
                self.dot(x, self.surface - y + 1, PALE)
                self.dot(x + (1 if across > 0 else -1), self.surface - y + 1, BODY)


def told(size, surface, steps, thrown, stands=0, jets=()):
    """`steps`: for each frame, the crown (its name, how far apart, how sunk) or None, and the rings (half width, worn). `jets`
    are thrown up beside what stands in it."""
    frames = []
    for i, (sheets, rings) in enumerate(steps):
        pool = Pool(size, surface, stands)
        for half, worn in rings:
            pool.ring(half, worn)

        if sheets:
            pool.sheets(*sheets)

        for jet in jets:
            pool.jet(jet, i * 1.5 + 1)

        pool.drops(thrown, i * 1.6 + 1)
        frames.append(pool.picture())

    return frames


LOAD = [
    (None, [(24, 0.35)]),
    (None, [(32, 0.25)]),
    (None, [(38, 0.3), (24, 0.35)]),
    (None, [(43, 0.35), (30, 0.3)]),
    (None, [(46, 0.45), (35, 0.35), (22, 0.3)]),
    (None, [(48, 0.6), (39, 0.45), (27, 0.35)]),
    (None, [(50, 0.75), (42, 0.6), (31, 0.5)]),
    (None, [(45, 0.85), (35, 0.7)]),
]
# no two alike, the greatest to the side it came down on
LOAD_JETS = [Jet(34, -2.0, 4.6, 0, 4.8, 6), Jet(38, -0.8, 5.6, 0.3, 4.4, 4.6), Jet(28, -3.0, 3.0, 0.2, 3.6, 4),
             Jet(71, 1.7, 6.2, 0, 5.2, 7), Jet(76, 3.0, 4.2, 0.4, 4.4, 5), Jet(80, 3.4, 2.4, 0.2, 3.2, 3.4)]
STONE = [
    (('small', 0, 0), [(11, 0)]),
    (('middle', 0, 0), [(19, 0)]),
    (('middle', 3, 3), [(24, 0.15), (13, 0)]),
    (('middle', 5, 9), [(27, 0.35), (17, 0.15)]),
    (None, [(29, 0.6), (20, 0.4)]),
    (None, [(24, 0.75)]),
]
LOAD_DROPS = [(-3.4, 5.2), (-2.6, 6.0), (-1.9, 4.6), (-4.4, 3.4), (3.2, 5.6), (2.4, 6.3), (4.3, 3.8), (1.8, 4.2), (-3.0, 3.0), (3.7, 2.8)]
STONE_DROPS = [(-1.8, 4.6), (-0.9, 5.4), (1.1, 5.2), (2.1, 4.0), (0.3, 6.2), (-2.6, 3.0), (2.7, 2.8)]

if __name__ == '__main__':
    strip('pkSplash', told((104, 42), 34, LOAD, LOAD_DROPS, 14, LOAD_JETS))
    strip('pkPlop', told((62, 36), 30, STONE, STONE_DROPS))
