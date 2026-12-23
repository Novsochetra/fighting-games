"""The court's two thickets, each whole, torn where she was caught in it, and flattened: long canes that arch over one
another and root again where they come down. They are the very vine that is wound round her once she has flown into it
(bm_ap_thorns.py), brown with hooked thorns of old gold, so what holds her is seen to have grown here."""
from pathlib import Path

import numpy as np
from PIL import Image

from bm_inks import OUTLINE
from bm_kit_heap_light import patchy
from bm_kit_matter import ramp
from bm_light import shifted
from bm_scene_field_roots import curve
from bm_scene_sanctuary_canes import LOW, LOW_FLAT, LOW_TORN, LOW_WHOLE, TALL, TALL_FLAT, TALL_TORN, TALL_WHOLE

LAKE = Path(__file__).resolve().parents[4] / 'apps/web/games/steel-and-dust-2/assets/sprites/lake'
CANE = ramp('#2a2620', '#3b2f21', '#594729', '#836a3c', '#c09c4a', '#e2c97e')
# the hindmost are in the shade of the rest, and the night's own colour is on them
FAR = ramp('#122c33', '#1b3837', '#2c4a43', '#42604f', '#66794f', '#8c9560')
LINE = np.array(OUTLINE['heap'])
# what lies between the canes: no dark there, or a fighter in black who stands before it is lost. The lines in it are hardly darker, and
# a cane goes back into the same air the lower it is
BETWEEN, LEAFY, WITHIN = ramp('#2a666c', '#347876', '#17414c')
AIRED = ramp('#1f525c', '#27575c', '#3b6560', '#5a7560', '#7e8a62', '#a09c6c')
# rows under the top of an arch that are still in the light, and rows of a picture that are not, from its foot
IN_LIGHT, UNLIT_FROM = 5, 17
# how far from a cane a gap may still be between two
NEAR = 8


class Thicket:
    def __init__(self, size):
        self.wide, self.tall = size
        self.pixels = np.zeros((self.tall, self.wide, 4), np.uint8)
        self.thorns = []

    def dot(self, x, y, colour):
        if 0 <= x < self.wide and 0 <= y < self.tall:
            self.pixels[y, x] = (*np.asarray(colour).astype(int), 255)

    def lined(self, spots, over=True):
        """`over`: whether the line goes over what is there already; a thorn's never does, or it would cut the canes."""
        for x, y in spots:
            for across, down in ((0, 1), (1, 0), (-1, 0), (0, -1)):
                if over or self.is_clear(x + across, y + down):
                    self.dot(x + across, y + down, LINE)

    def is_clear(self, x, y):
        return 0 <= x < self.wide and 0 <= y < self.tall and self.pixels[y, x, 3] == 0

    def cane(self, points, wide=2, colours=CANE, thorns=9, first=1):
        """Along its points, a line round it, lit where its back is turned to the upper left; a place for a thorn every
        `thorns` steps, on one side and then on the other."""
        line = curve(points)
        steps = np.round(line).astype(int)
        spots = {}
        for (x, y), (ahead, down) in zip(steps, np.gradient(line, axis=0)):
            level = abs(ahead) >= abs(down)
            for i in range(wide):
                spot = (x, y + i) if level else (x + i, y)
                spots.setdefault(spot, 3 if i == 0 else 2 if wide < 3 or i == 1 else 1)

        if thorns:
            self.thorns += [self.thorn(line, at, 1 if i % 2 else -1, wide) for i, at in enumerate(range(first * 3 + 4, len(line) - 6, thorns * 2))]

        self.lined(spots)
        # a knot of paler bark here and there
        for i, ((x, y), tone) in enumerate(spots.items()):
            self.dot(x, y, colours[tone + (tone > 1 and (x * 7 + y * 3) % 11 == 0)])

    def bristle(self, held):
        """Its thorns, but only those that stand out against the air: one among the canes is lost in them."""
        outer = [thorn for thorn in self.thorns if all(self.is_clear(x, y) and not held[y, x] for x, y in thorn[-2:])]
        self.lined([spot for thorn in outer for spot in thorn], over=False)
        for thorn in outer:
            for i, (x, y) in enumerate(thorn):
                self.dot(x, y, CANE[4 if i < len(thorn) - 1 else 5])

    @staticmethod
    def thorn(line, at, side, wide):
        """Four pixels, broad at its foot and hooked back the way the cane came."""
        ahead = line[min(at + 2, len(line) - 1)] - line[max(at - 2, 0)]
        ahead = ahead / max(np.hypot(*ahead), 1e-6)
        out = np.array([ahead[1], -ahead[0]]) * side
        foot = line[at] + out * (1.2 if side > 0 else wide * 0.5 + 0.9)

        return [tuple(np.round(foot + out * far - ahead * back).astype(int)) for far, back in ((0, -0.7), (0, 0.4), (1, 1), (1.9, 2.1))]

    def spike(self, x, y, way, up=1):
        """A long thorn against the air, on the back of an arch: broad at its foot, its point hooked over."""
        spots = [(x, y), (x + way, y), (x, y - up), (x + way, y - 2 * up), (x + way, y - 3 * up), (x + 2 * way, y - 4 * up)]
        self.lined(spots[2:], over=False)
        for i, spot in enumerate(spots):
            self.dot(*spot, CANE[5 if i > 3 else 4])

    def shown(self, dense):
        """`dense`: it stands, and is no heap of canes on the floor."""
        held = self.held()
        if dense:
            self.pixels[held] = (*BETWEEN.astype(int), 255)
            calmed(self.pixels)

        self.bristle(held)

        return Image.fromarray(self.pixels)

    def held(self):
        """What is clear and has a cane near by on every side of it, or the floor under it."""
        solid = np.pad(self.pixels[..., 3] > 0, NEAR)
        solid[NEAR + self.tall:] = True
        near = lambda axis, way: np.any([np.roll(solid, way * by, axis) for by in range(1, NEAR + 1)], 0)
        closed = ~solid & near(0, 1) & near(0, -1) & near(1, 1) & near(1, -1)
        # a gap with no cane before the open air is a bay of that, and not between two
        for _ in range(4):
            air = ~solid & ~closed
            closed &= ~(shifted(air, 1, 0) | shifted(air, -1, 0) | shifted(air, 0, 1) | shifted(air, 0, -1))

        return closed[NEAR:-NEAR, NEAR:-NEAR]


def calmed(pixels):
    """All that lies inside the thicket goes a plane back: its lines first, and its canes row by row under the tops of the arches."""
    solid = pixels[..., 3] > 0
    air = ~np.pad(solid, 1, constant_values=False)
    air[-1] = False
    outer = air[:-2, 1:-1] | air[2:, 1:-1] | air[1:-1, :-2] | air[1:-1, 2:]
    line = solid & (pixels[..., :3] == LINE).all(-1)
    pixels[line & ~outer, :3] = WITHIN
    tall, wide = solid.shape

    # a leaf or two of the vine in the gaps
    leaf = (pixels[..., :3] == BETWEEN).all(-1) & (patchy((wide, tall), (3, 2), 7) > 0.42)
    pixels[leaf, :3] = LEAFY

    top = np.argmax(solid, 0)
    rows = np.arange(tall)[:, None]
    for tone, (was, aired) in enumerate(zip(CANE, AIRED)):
        mine = solid & (pixels[..., :3] == was.astype(int)).all(-1)
        for least, share in ((top + IN_LIGHT, 0.4), (np.maximum(top + IN_LIGHT + 4, tall - UNLIT_FROM), 0.72)):
            pixels[mine & (rows > least), :3] = (was + (aired - was) * share).round()


def grown(size, far=(), near=(), spikes=(), dense=True):
    out = Thicket(size)
    for i, (points, *look) in enumerate(far):
        out.cane(points, *(look or [2]), colours=FAR, thorns=0)

    for i, (points, *look) in enumerate(near):
        out.cane(points, *(look or [2]), first=i % 5)

    for spike in spikes:
        out.spike(*spike)

    return out.shown(dense)


def sheet(size, *frames):
    out = Image.new('RGBA', (size[0] * len(frames), size[1]))
    for i, frame in enumerate(frames):
        out.alpha_composite(grown(size, **frame), (i * size[0], 0))

    return out


# both keep off the middle of the court, where they fight, and the left one off the step
SHEETS = {'bm-thicket': (LOW, LOW_WHOLE, LOW_TORN, LOW_FLAT), 'bm-thicket-parted': (TALL, TALL_WHOLE, TALL_TORN, TALL_FLAT)}

if __name__ == '__main__':
    for name, (size, *frames) in SHEETS.items():
        drawn = sheet(size, *frames)
        drawn.save(LAKE / f'{name}.png', optimize=True)
        print(name, drawn.size)
