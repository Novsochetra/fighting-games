"""Brickwork for the Brick Terraces that the tile kit cannot lay: a wall in the world's own pixels, so it
runs on out of the kit's fill with no seam. Here is what it is made of; its vaults and breaks are in
`pd_zone_terraces_openings`, its bands and buttresses in `pd_zone_terraces_dressing`, and what the years
have done to it in `pd_zone_terraces_weather`."""
import numpy as np
from PIL import Image

from pd_art import BACKDROPS
from pd_kit_masonry import courses
from pd_kit_matter import calmed, paint, ramp, shaded
from pd_kit_strewn import recoloured
from pd_kit_terrace import BRICK, FILL, PALE, SHADE, TALLS

ZONE_LEFT = 7560
GROUND = 184
FOOT = -56
LIP = 16
GOLD = ramp('#8a5a34', '#c08848', '#e8b868', '#f8dc98')


def kit_matter():
    """The kit's own fill, and which brick of it each pixel is in."""
    tile = np.asarray(Image.open(BACKDROPS / 'fill-pd-terrace.png').convert('RGB'))

    return dict(tile=tile, stone=courses((384, 128), TALLS, (10, 15), 14, start=8)['stone'], talls=TALLS)


def small_matter(seed=5):
    """Bricks two thirds the size, for walls that stand farther off."""
    talls = (4, 4)
    field = courses((384, 128), talls, (6, 10), seed)
    tones = calmed(shaded(field, dict(FILL, broad=0.6)))
    tile = recoloured(paint(tones, BRICK), field, PALE, tones, 0.24, 5)[..., :3]

    return dict(tile=tile, stone=field['stone'], talls=talls)


def rise_at(heights, x):
    """How high the ground stands at offset `x`; past its first step it goes on level."""
    return ([rise for at, rise in heights if at <= x] or [heights[0][1]])[-1]


class Wall:
    """`heights` is [(offset, rise), ...], each rise up to the next offset; `left` and `right` its ends."""

    def __init__(self, left, right, heights, foot=FOOT, seed=1, matter=None):
        self.matter = matter or kit_matter()
        self.left, self.width = left, right - left
        self.random = np.random.default_rng(seed)
        self.heights = heights
        self.walk = np.array([rise_at(heights, x) for x in range(left, right)])
        self.top = GROUND - int(self.walk.max()) - LIP
        self.height = GROUND - foot - self.top
        rows, columns = np.mgrid[0:self.height, 0:self.width]
        self.row, self.x = rows + self.top, columns + left
        self.under = self.row - (GROUND - self.walk[None])
        self.solid = self.under >= 0
        self.blocks = np.zeros(self.solid.shape, bool)
        self.stairs = np.zeros(self.solid.shape, bool)
        place = self.row % 128, (self.x + ZONE_LEFT) % 384
        self.rgb = self.matter['tile'][place].astype(float)
        across, down = (self.x + ZONE_LEFT) // 384, self.row // 128
        self.stone = self.matter['stone'][place] + 10000 * (across - across.min()) + 100000 * (down - down.min())

    def is_joint(self):
        talls = self.matter['talls']

        # the matter's first course starts on row 8 of its tile, as a cell of the ground does
        return np.isin((self.row - 8) % sum(talls), np.cumsum(talls) - 1)

    def course(self):
        """Which course each pixel is in, counted down from the first row over the picture."""
        talls = self.matter['talls']
        down = self.row - 8 + 8 * sum(talls)

        return down // sum(talls) * len(talls) + np.searchsorted(np.cumsum(talls), down % sum(talls), 'right')

    def lay(self, mask, tones, colours, alpha=1.0):
        steps = np.clip(np.nan_to_num(np.round(tones)), 0, len(colours) - 1).astype(int)
        self.rgb[mask] += (colours[np.broadcast_to(steps, mask.shape)[mask]] - self.rgb[mask]) * alpha

    def darken(self, mask, alpha, colour=SHADE):
        share = np.broadcast_to(alpha, mask.shape)[mask][:, None]
        self.rgb[mask] += (np.array(colour, float) - self.rgb[mask]) * share

    def whole_bricks(self, mask, share=0.5):
        """Every brick of which more than `share` is in `mask`."""
        ids, place = np.unique(self.stone, return_inverse=True)
        place = place.reshape(self.stone.shape)
        inside = np.bincount(place.ravel(), mask.ravel().astype(float), len(ids))
        whole = np.bincount(place.ravel(), minlength=len(ids))

        return (inside / whole > share)[place]

    def by_brick(self, field):
        """A field's mean over each brick, for every pixel of it."""
        ids, place = np.unique(self.stone, return_inverse=True)
        place = place.reshape(self.stone.shape)
        total = np.bincount(place.ravel(), np.where(self.solid, field, 0).ravel(), len(ids))
        count = np.maximum(np.bincount(place.ravel(), self.solid.ravel().astype(float), len(ids)), 1)

        return (total / count)[place]

    def picture(self):
        out = np.dstack([np.clip(self.rgb, 0, 255), np.where(self.solid, 255, 0)]).round().astype(np.uint8)
        out[~self.solid] = 0

        return Image.fromarray(out)


def shifted(mask, by):
    """The mask moved `(rows, columns)`, nothing coming in from the other side."""
    down, right = by
    out = np.zeros_like(mask)
    rows, columns = mask.shape
    out[max(down, 0):rows + min(down, 0), max(right, 0):columns + min(right, 0)] = mask[
        max(-down, 0):rows + min(-down, 0), max(-right, 0):columns + min(-right, 0)]

    return out


def grown(mask, by):
    out = mask.copy()
    for _ in range(by):
        out = out | shifted(out, (1, 0)) | shifted(out, (-1, 0)) | shifted(out, (0, 1)) | shifted(out, (0, -1))

    return out
