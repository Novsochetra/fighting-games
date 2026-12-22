"""What the near strikes light, one of the storm's flashes in four: the bolt itself inside the rain, the tower's own
stones through the haze that hides them else, and the wet of every bench, tread and deck, deeper into the stone
than the far lightning reaches. All to be added on for the few frames it lasts. Columns are offsets in the zone,
rows rows of the screen."""
import numpy as np

from pd_fx_tools import wavy
from pd_hill_cut import hill
from pd_hill_kit import canvas, picture_of, rgba, stand
from pd_zone_cut_ground import ground, surface
from pd_zone_cut_rims import DECKS, PALE

BOLT = (64, 66)
CORE, HALO = (236, 244, 250), (122, 150, 178)


def broken_way(start, end, sway, rng):
    """A crooked way between two points, each half bent again by less."""
    points = [np.array(start, float), np.array(end, float)]
    while abs(points[1][1] - points[0][1]) > 4:
        bent = [points[0]]
        for near, far in zip(points, points[1:]):
            bent += [(near + far) / 2 + (rng.uniform(-sway, sway), 0), far]
        points, sway = bent, sway * 0.56

    return points


def struck(light, points, strength):
    """One arm of it onto a field of light: a core that thins toward its end, a halo a pixel either side."""
    total = len(points) - 1
    for i, (near, far) in enumerate(zip(points, points[1:])):
        for step in np.linspace(0, 1, 8):
            x, row = np.round(near + (far - near) * step).astype(int)
            now = strength * (1 - 0.55 * (i + step) / total)
            for across, share in ((-2, 0.16), (-1, 0.42), (0, 1), (1, 0.42), (2, 0.16)):
                if 0 <= row < light.shape[0] and 0 <= x + across < light.shape[1]:
                    light[row, x + across] = max(light[row, x + across], now * share)


def bolt():
    """`cut-bolt`: out of the cloud's belly on the left, down and to the right as the storm goes, its last rows
    lost in the rain."""
    wide, tall = BOLT
    rng = np.random.default_rng(77)
    light = np.zeros((tall, wide))
    trunk = broken_way((18, 0), (40, tall - 1), 11, rng)
    struck(light, trunk, 1)
    for at, end, strength in ((0.3, (58, 44), 0.6), (0.52, (22, 58), 0.5)):
        struck(light, broken_way(trunk[int(at * len(trunk))], end, 6, rng), strength)
    light *= np.clip((tall - np.arange(tall)) / 26, 0, 1)[:, None]
    colours = np.where((light > 0.5)[..., None], np.array(CORE, float), np.array(HALO, float))

    return picture_of(np.dstack([colours, np.round(light * 8) / 8 * 255]))


# the tower's own stones, over the trees round its foot: `(left, right, last row)`
TOWER = (76, 121, 84)


def struck_tower():
    """`cut-strike-tower`: how much of the storm's light each of its courses throws back."""
    scene = rgba(stand(canvas(208), hill(250), 2, 148))
    left, right, foot = TOWER
    light = scene[..., :3] @ np.array([0.3, 0.59, 0.11])
    share = np.clip((light - 38) / 120, 0, 1) * (scene[..., 3] > 0)
    share[foot:] = share[:, :left] = share[:, right:] = 0

    return picture_of(np.dstack([np.broadcast_to(PALE, share.shape + (3,)), np.round(share * 6) / 6 * 150]))


STONE_TOP, STONE_FOOT, WIDTH = 64, 168, 1152
# how far down a face the light goes, and how far in from a side that faces the storm
DOWN, INWARD = 26, 7


def lit_from(edges, x):
    """How near a column stands to an open left side of the ground, and the row that side ends on."""
    for step in range(INWARD):
        if x - step > 0 and edges[x - step] < edges[x - step - 1] - 4:
            return 1 - step / INWARD, edges[x - step - 1]

    return 0, 0


def struck_stone():
    """`cut-strike-stone`: the kit's own stones by how pale and wet they are, most at each brow and down each side
    that faces the storm; and a film along every deck."""
    stone = ground(0, WIDTH, STONE_TOP, STONE_FOOT)[..., :3] @ np.array([0.3, 0.59, 0.11])
    wet = np.clip((stone - 30) / 70, 0, 1) + wavy(stone.shape, 9, 5, 71) * 0.2
    tops = np.array([surface(x // 16) for x in range(WIDTH)])
    share = np.zeros(stone.shape)
    for x in range(WIDTH):
        side, foot = lit_from(tops, x)
        for row in range(max(tops[x], STONE_TOP), STONE_FOOT):
            brow = max(0, 1 - (row - tops[x]) / DOWN) ** 1.2
            share[row - STONE_TOP, x] = max(brow, side * 0.9 * (row < foot)) * wet[row - STONE_TOP, x]
    for left, right, row in DECKS:
        for down in range(10):
            film = share[row - STONE_TOP + down, left:right]
            film[:] = np.maximum(film, 0.55 * (1 - down / 10))

    return picture_of(np.dstack([np.broadcast_to(PALE, share.shape + (3,)), np.round(np.clip(share, 0, 1) * 6) / 6 * 132]))


def strikes():
    return {'cut-bolt': bolt(), 'cut-strike-tower': struck_tower(), 'cut-strike-stone': struck_stone()}
