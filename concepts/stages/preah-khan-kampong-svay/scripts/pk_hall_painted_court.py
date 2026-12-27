"""What lies far behind the Fallen Galleries (`gallery/evening-court`): the flooded wood, the long low row of pillars and the
court's still water, whose strokes rock to and fro (`evening-court-ripple`, its frames side by side). All that is seen of
them in `gal-scene` is from there; what its halls and its tower hide is `gal-far`, brought to the same pale tones.

    ~/flux3-env/bin/python pk_hall_painted_court.py
"""
import numpy as np

from pk_hall_painted_court_edges import OVER, unruled
from pk_hall_painted_court_end import BUSHES, ended
from pk_hall_painted_court_far import uneven
from pk_hall_painted_court_path import BY_THE_SHORE, PATH, sunlit
from pk_hall_painted_court_water import water
from pk_hall_painted_court_wood import GAP, HIGH, ROOF, SHORE, TREE, gap, raised, ramped, trees, wood
from pk_hall_painted_holes import filled
from pk_hall_painted_open_sky import FAR, SCENE
from pk_sheet import onto, palette_of
from pk_wall_painted_cut import painting, solid
from pk_wall_painted_save import in_colours, save

WIDE = 384
# the layer's first column is the painting's 71st from its end, so that at camera 283 the screen shows it once from end to end
LAYER, FIRST, COLOURS = 560, 71, 48
# the pillars as they stand in `gal-scene`, or would behind its tower, and the same ones in `gal-far`
PILLARS = {SCENE: (8, 22, 31, 52, 64, 74, 88, 99, 107, 118, 137, 155, 171, 182, 197, 208, 291, 303, 317, 325, 341, 364, 374),
           FAR: (9, 23, 33, 55, 68, 79, 94, 106, 114, 126, 146, 165, 183, 194, 209, 220, 289, 301, 316, 324, 341, 365, 377)}
PILLAR, FAR_WIDE = 3, 381
# what is free in `gal-scene`: columns, and down to which row of the game
FREE = [((20, 168), 102), ((168, 176), 99), ((306, 381), 113), ((20, 81), 113)]
# light to colour, for the pillars of `gal-far`
STONE = ((48, 123), (90, 59, 48), (152, 92, 60))
DARKEST = (84, 58, 46)
# the water that rocks, down to the near one, and by how many columns, frame after frame
RIPPLES, ROCK = (118, 196), (0, 1, 0, -1)
# the air before all of it: how much of it lies on these rows of the game
AIR, AIR_ROWS, AIR_SHARES = (163, 108, 76), (76, 92, 116, 160), (0.12, 0.3, 0.26, 0.05)


def across():
    """The column of `gal-far` that shows what `gal-scene` has on each of its own: the pillars are whole, and between two of
    them a column comes twice, or one is left out."""
    here, there = (np.array(PILLARS[name]) for name in (SCENE, FAR))
    here = np.concatenate([here[-1:] - WIDE, here, here[:1] + WIDE])
    there = np.concatenate([there[-1:] - FAR_WIDE, there, there[:1] + FAR_WIDE])
    here, there = ((middles[:, None] + (-PILLAR, PILLAR)).ravel() for middles in (here, there))

    return np.interp(np.arange(WIDE), here, there).round().astype(int) % FAR_WIDE


def far(**how):
    art = raised(FAR, painting(FAR))[:, across()]
    # the last rows of its wood are a dark line there
    art[ROOF - 1:ROOF + 1] = np.maximum(art[ROOF - 1:ROOF + 1], DARKEST)
    out = np.where(np.arange(HIGH)[:, None, None] < ROOF, ramped(art, TREE), ramped(art, STONE))
    out[SHORE:] = water(art, SHORE, **how)

    return np.dstack([out, trees(FAR, art) * 255.0])


def scene():
    art = raised(SCENE, painting(SCENE))

    return np.dstack([art, trees(SCENE, art) * 255.0])


def ripple(layer):
    """The water row by row a pixel to one side and the other, those of the next strokes a little later."""
    first, past = RIPPLES
    water = layer[first:past]

    return np.concatenate([np.stack([np.roll(row, ROCK[(at // 2 * 3 + frame) % len(ROCK)], 0) for at, row in enumerate(water)])
                           for frame in range(len(ROCK))], 1)


def aired(part, row=0):
    """With the air before it; `row`: the game's row of its first."""
    air = np.interp(np.arange(row, row + len(part)), AIR_ROWS, AIR_SHARES)[:, None, None]

    return np.dstack([part[..., :3] + (np.array(AIR) - part[..., :3]) * air, part[..., 3]])


def court(**how):
    """`how`: as `water` takes it."""
    own = {FAR: far(**how), SCENE: scene()}
    out = own[FAR].copy()
    for (first, past), below in FREE:
        out[:below, first:past] = own[SCENE][:below, first:past]
    out = aired(filled(gap(out, raised(FAR, painting(FAR))), *GAP))

    return out[:, np.arange(-FIRST, LAYER - FIRST) % WIDE]


def rebuilt(layer):
    """What the screen of the split tower does not show of it: the row's west end, the edges in the water, the sun's way."""
    bushes = {first: wood(raised(FAR, painting(FAR)), columns, lower) for columns, first, lower in BUSHES}
    out = ended(uneven(layer), {first: (aired(part, row), row) for first, (part, row) in bushes.items()})
    out, still = (unruled(on, *(court(lower=by, **how) for by in (-OVER, OVER)), layer)
                  for on, how in ((out, {}), (court(stroke=0), {'stroke': 0})))

    return sunlit(out, still)


if __name__ == '__main__':
    layer = court()
    # that screen is approved: its colours are counted before anything else changes, and stay
    done = in_colours(onto(layer, palette_of([layer], COLOURS)), COLOURS)
    new = rebuilt(layer)
    colours = np.unique(done[solid(done)][:, :3], axis=0)
    layer = np.where((new == layer).all(-1, keepdims=True), done, onto(new, np.concatenate([colours, PATH, BY_THE_SHORE])))
    save('evening-court', layer, COLOURS, 'gallery')
    save('evening-court-ripple', ripple(layer), COLOURS, 'gallery')
