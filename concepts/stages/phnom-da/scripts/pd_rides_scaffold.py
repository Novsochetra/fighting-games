"""The raiders' roped stage that hauls him up the last wall: the stage, the wall of the summit with the
flood spilling over it, and the wall's foot behind the stage on the last terrace."""
from types import SimpleNamespace

import numpy as np
from PIL import Image

from pd_kit_court import SAND
from pd_kit_matter import calmed, noise
from pd_rides_cut_marks import capped
from pd_rides_fields import KITS
from pd_rides_gallows import stage
from pd_rides_matter import edges, lay_matter, spread
from pd_rides_roots import lay_fern, painted
from pd_rides_stage_drains import drains, running

# the wall, by the middle of the stage: 200 rows of it on the ride, and a screen under them, of which
# the last terrace shows the first 88
WALL = SimpleNamespace(width=380, height=416, foot=200, deck=22, left=-15)
# the world's column on its first one as he reaches the court
COURT_COLUMN = 9012 + 36 - WALL.deck
# how far down the wall its drains' water shows
SPILLS = 160


def wall(height=WALL.height, first=216):
    """The wall from world row `first` down, `height` rows of it."""
    size = (WALL.width, height)
    field, tones, colours, (odd, odd_tones, odd_colours) = KITS['court']()
    start = (COURT_COLUMN, first)
    laid = spread(field, tones, size, start)
    row, column = np.mgrid[0:height, 0 : WALL.width]
    row = row + 216 - first
    solid = laid['x'] >= WALL.deck + WALL.left + 3 * np.sin(laid['y'] * 0.7)
    ends = edges(solid)
    # the low sun is on its left: gold on the corner and a hand's breadth in, dusk along the wall
    share = np.clip(1 - (column - WALL.deck - WALL.left) / 70, 0, 1)
    lit = share * np.interp(row, (0, 200, 416), (1.1, 0.5, 0.1)) - 0.45
    out = laid['tones'] + lit + noise((WALL.width, height), (60, 26), 71) * 0.5
    out[ends['left']] = 6
    out = calmed(out)

    picture = np.zeros((height, WALL.width, 4), np.uint8)
    lay_matter(picture, out, colours, solid)
    mine = spread(field, np.where(odd[field['stone']], odd_tones, np.nan), size, start)['tones']
    lay_matter(picture, out, odd_colours, solid & ~np.isnan(mine))

    return picture, solid, laid


def course(picture, solid, up, tall=9):
    """A sandstone string course round the wall, a little proud of it, gold on its upper edge."""
    top = WALL.foot - up
    random = np.random.default_rng(up)
    joints = np.cumsum(random.integers(18, 34, 30))
    for x in range(WALL.width):
        if not solid[top, x] and not (x + 2 < WALL.width and solid[top, x + 2]):
            continue
        tones = np.array((5.6, 4.4, 4.0, 3.6, 3.4, 3.0, 2.6, 1.8, 0.4))[:tall] + random.normal(0, 0.2, tall)
        tones -= 0.9 * (x in joints) + min(max(x - WALL.deck, 0) / 120, 0.9)
        steps = np.clip(tones.round().astype(int), 0, 6)
        picture[top : top + tall, x, :3], picture[top : top + tall, x, 3] = SAND[steps], 255
        picture[top + tall : top + tall + 3, x, :3] = (picture[top + tall : top + tall + 3, x, :3] * 0.6).astype(np.uint8)

    return picture


# each by the row it breaks out of the wall on
ROOTS = [(30, (26, 4.6, 0.04, 130, 14)), (62, (76, 5.4, -0.02, 150, 21)), (22, (152, 6.4, 0.03, 190, 28)), (50, (240, 5.6, -0.03, 170, 35))]
FERNS = [('tile-terrace-dress-r2', 2, 24, 40, 96), ('tile-terrace-dress-r2b', 2, 20, 118, 60), ('tile-foot-dress-r2', 5, 26, 176, 116),
         ('tile-terrace-dress-r2', 2, 22, 214, 108), ('tile-foot-dress-r2', 5, 20, 184, 162), ('tile-terrace-dress-r2b', 2, 18, -6, 140)]


def pictures():
    picture, solid, place = wall()
    for up in (150, 34):
        course(picture, solid, up)
    drains(picture, place)
    bare = picture.copy()
    for row, root in ROOTS:
        painted(WALL, picture, [root], 'near', ~solid, WALL.foot - row)
        capped(picture, bare, WALL, [root], WALL.foot - row, ~solid)
    for fern in FERNS:
        lay_fern(WALL, picture, fern)

    out = {
        'ride/stage-wall': picture[: WALL.foot],
        'ride/stage-wall-foot': picture[WALL.foot : WALL.foot + 88, :120],
        # what is over the end of the last terrace's road, from its own end on
        'ride/stage-wall-low': picture[WALL.foot :, WALL.deck + 32 :],
        'ride/stage': stage(),
    }
    for frame in range(4):
        out[f'ride/stage-spill-{frame}'] = running(WALL.width, SPILLS, frame)

    return {name: Image.fromarray(pixels) for name, pixels in out.items()}
