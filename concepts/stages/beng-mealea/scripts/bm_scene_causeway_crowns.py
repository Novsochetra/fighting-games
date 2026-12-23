"""Trees for the Naga Causeway's far shore, leaf by leaf: a crown is a few flat clouds of leaves with sky between
them, each cloud built of round clumps that take the sun on their upper left and turn dark on their lower right,
its foot in uneven tufts; its limbs fork out of the trunk into every cloud and show in the gaps."""
import numpy as np

from bm_kit_matter import noise, ramp

LEAVES = ramp('#3f827b', '#4a8b7c', '#5d9b7a', '#78aa76', '#98ba70', '#bfcb78', '#e5de98')
BARK = ramp('#769c90', '#a4bda0', '#c4d0ac', '#e2dfb8', '#f8f0cc')


class Crown:
    """How much sun each pixel of the leaves has, 0 to 1, NaN where there are none."""

    def __init__(self, width, height, seed=1):
        self.lit = np.full((height, width), np.nan)
        self.random = np.random.default_rng(seed)
        self.ragged = noise((width, height), (3, 2), seed) * 0.5 + noise((width, height), (6, 4), seed + 1) * 0.5

    def clump(self, x, y, radius, base):
        rows, columns = np.mgrid[0:self.lit.shape[0], 0:self.lit.shape[1]]
        across, down = (columns - x) / radius, (rows - y) / (radius * 0.78)
        inside = np.hypot(across, down) + self.ragged * 0.34 < 1
        turned = base - across * 0.2 - down * 0.3 + self.ragged * 0.11
        self.lit = np.where(inside, turned, self.lit)

    def cloud(self, x, y, wide, tall, size=4.2, sun=0.52):
        """A flat cloud of clumps round (`x`, `y`), those lower and nearer over those behind."""
        random = self.random
        spots, count = [], max(7, round(wide * tall / size ** 2 * 1.9))
        for i in range(count):
            # a sunflower's own order: no two clumps on one spot and no gap by chance
            turn, far = i * 2.4 + random.uniform(-0.4, 0.4), ((i + 0.5) / count) ** 0.5
            across, down = np.cos(turn) * far, np.sin(turn) * far
            # its foot is flatter than its top, but never level
            spots.append((across, down * (0.62 if down > 0 else 1)))

        for across, down in sorted(spots, key=lambda spot: spot[1] + random.uniform(-0.18, 0.18)):
            radius = size * random.uniform(0.7, 1.15) * (1 - 0.3 * abs(across))
            light = sun - across * 0.2 - down * 0.26 + random.uniform(-0.05, 0.05)
            self.clump(x + across * wide, y + down * tall, radius, light)

    def tufts(self, share=0.5, long=(2, 5)):
        """Leaves that hang under every cloud, a few columns together, so no foot of one is ruled."""
        height, width = self.lit.shape
        solid = ~np.isnan(self.lit)
        random = self.random
        x = 0
        while x < width:
            wide = int(random.integers(2, 5))
            reach = int(random.integers(*long)) if random.random() < share else 0
            for i in range(wide):
                # none from a cloud's own sides, or it would end upright
                if 2 < x + i < width - 3 and reach:
                    under = solid[:, x + i] & solid[:, x + i - 3] & solid[:, x + i + 3]
                    self.hang(solid[:, x + i], x + i, max(1, reach - abs(i - wide // 2)), under)

            x += wide + int(random.integers(0, 3))

    def hang(self, column, x, reach, under):
        for foot in np.flatnonzero(column[:-1] & ~column[1:]):
            for step in range(1, reach + 1 if under[foot] else 1):
                if foot + step < column.size and not column[foot + step]:
                    self.lit[foot + step, x] = min(self.lit[foot, x], 0.24) - 0.02 * step

    def holes(self, spots):
        """Where the sky shows through: (x, y, across, down)."""
        rows, columns = np.mgrid[0:self.lit.shape[0], 0:self.lit.shape[1]]
        for x, y, across, down in spots:
            self.lit[np.hypot((columns - x) / across, (rows - y) / down) + self.ragged * 0.6 < 1] = np.nan


def painted(crown, wood=None, leaves=LEAVES):
    """Its colours, the leaves over whatever `wood` stands behind them."""
    height, width = crown.lit.shape
    out = np.zeros((height, width, 4), np.uint8) if wood is None else wood.copy()
    on = ~np.isnan(crown.lit)
    steps = np.clip((crown.lit[on] * len(leaves)).astype(int), 0, len(leaves) - 1)
    out[on, :3], out[on, 3] = leaves[steps], 255

    return out


def limb(out, start, end, thick, bend=0.0, bark=BARK):
    """A bough from `start` to `end`, thinner toward its tip, lit along its left and upper side."""
    (x0, y0), (x1, y1) = start, end
    steps = max(abs(x1 - x0), abs(y1 - y0), 1)
    for step in range(steps + 1):
        share = step / steps
        x = x0 + (x1 - x0) * share + np.sin(share * np.pi) * bend
        y = y0 + (y1 - y0) * share
        wide = max(1, round(thick * (1 - 0.65 * share)))
        for i in range(wide):
            tone = 4 if i == 0 else 1 if i == wide - 1 and wide > 1 else 2
            row, column = round(y), round(x) + i
            if 0 <= row < out.shape[0] and 0 <= column < out.shape[1]:
                out[row, column] = (*bark[tone], 255)
