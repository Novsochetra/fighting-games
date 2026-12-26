"""The low sun on the Island once the water is free, laid as light on what is painted there and never as a shape
of its own: `dress/is-rim-*` a soft low sun along the left edges of the sanctuary, its serpents and the horse,
`dress/is-road-*` a narrow path of it on the lake under the temple; and `dress/is-way-*` the light that comes
down the gate's own steps and through the trees behind its doorway once the way is free. They lie on
`island-temple` and the gate (np_door.py), so build those first.

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python np_zone_island_glory.py
"""
import numpy as np
from PIL import Image

from np_art import BACKDROPS, labelled
from np_door import DOORS
from np_water_light import strokes
from np_zone_island_kit import LIGHT, TALL, picture_of, values_of
from np_zone_island_life import PAD, overlay
from np_zone_island_temple import MIDDLE

GOLD, DEEP_GOLD, WHITE_GOLD = (255, 224, 122), (250, 186, 78), (255, 250, 214)
# the rows the stone stands on dry, and how many pixels up to its left must be air for the sun to reach an edge
DRY, OPEN_AIR = 124, 5
# the rows of its path on the lake, from the plinth to where the nearer water begins, and how far it spreads
PATH, SPREAD = (133, 157), (5, 13)
# where the gate's picture lies on the screen, its doorway and its steps there, and how light a pixel of the
# way behind it or of a step's edge must be painted for the light to rest on it
GATE = (304, 49)
DOORWAY, STEPS = (slice(93, 130), slice(343, 360)), (slice(129, 152), slice(304, 360))
PALE, EDGE = 112, 122


def pushed(mask, across, down):
    return np.roll(np.roll(mask, across, 1), down, 0)


def facing(solid):
    """The edge pixels that look up to the left with open air before them: none of a hanging underside, none of
    a dent between two leaves."""
    edge = solid & ~(pushed(solid, 1, 0) & pushed(solid, 0, 1))
    for away in range(1, OPEN_AIR + 1):
        edge &= ~pushed(solid, away, away)

    return edge


def in_runs(edge, beat):
    """The edge in runs of 3 to 8 pixels with gaps, as it is walked; a shorter piece of it is left dark."""
    labels, count = labelled(edge)
    out = np.zeros(edge.shape, bool)
    for label in range(1, count + 1):
        rows, columns = np.nonzero(labels == label)
        order = np.lexsort((-rows, columns))
        rng = np.random.default_rng(700 + label)
        at = int(rng.integers(0, 4)) + beat % 2
        while at < len(order):
            run = order[at:at + int(rng.integers(3, 9))]
            if len(run) > 2:
                out[rows[run], columns[run]] = True

            at += len(run) + int(rng.integers(3, 7))

    return out


def rims(temple):
    """A soft low sun where a mass meets its light, wandering a pixel as the swell throws it back."""
    values = values_of(temple)
    solid = values[..., 3] > 0
    edge = facing(solid)
    edge[:2], edge[DRY:], edge[:, :PAD] = False, False, False

    red, green = values[..., 0], values[..., 1]
    frames = []
    for beat in range(4):
        out = np.zeros(values.shape)
        run = in_runs(edge, beat)
        out[run] = (*GOLD, 140)
        out[run & (green > red)] = (*DEEP_GOLD, 84)
        frames.append(picture_of(out))

    return frames


def road(temple):
    """The path of it on the swell under the temple: strokes of the painter's own net of light, one now left, now
    right of its middle, with dark water between them."""
    dry = np.asarray(temple)[..., 3] > 0
    shapes = strokes()
    frames = []
    for beat in range(4):
        rng = np.random.default_rng(90 + beat)
        out = np.zeros((*dry.shape, 4))
        for turn, row in enumerate(range(PATH[0] + beat % 2, PATH[1] - 1, 3)):
            away = (1 if turn % 2 else -1) * rng.uniform(0.25, 1)
            lit = shapes[int(rng.integers(len(shapes)))] > 0
            x = int(PAD + MIDDLE + away * np.interp(row, PATH, SPREAD) - lit.shape[1] / 2)
            out[row:row + 2, x:x + lit.shape[1]][lit] = (*GOLD, 176 if abs(away) < 0.6 else 120)

        out[dry] = 0
        frames.append(picture_of(out))

    return frames


def gate():
    """The gate as the screen shows it, one pixel to a world pixel."""
    sprite = Image.open(DOORS / 'neak-pean.png').convert('RGBA')
    small = sprite.resize((sprite.width // 2, sprite.height // 2), Image.BOX)
    screen = Image.new('RGBA', (GATE[0] + small.width, TALL), (0, 0, 0, 0))
    screen.paste(small, GATE)

    return values_of(screen)


def way():
    """The light on the pale of the way behind the doorway, and on the edges of the steps before it."""
    painted = gate()
    light = (painted[..., :3] @ LIGHT) * (painted[..., 3] > 0)
    behind, steps = np.zeros(light.shape, bool), np.zeros(light.shape, bool)
    behind[DOORWAY] = light[DOORWAY] > PALE
    steps[STEPS] = light[STEPS] > EDGE
    frames = []
    for beat in range(3):
        out = np.zeros(painted.shape)
        out[behind] = (*WHITE_GOLD, 96 + beat * 22)
        out[steps] = (*GOLD, 70 + beat * 18)
        frames.append(picture_of(np.pad(out, ((0, 0), (PAD, 0), (0, 0)))))

    return frames


def build():
    temple = Image.open(BACKDROPS / 'island-temple.png').convert('RGBA').crop((0, 0, 416, TALL))
    overlay('is-rim', rims(temple))
    overlay('is-road', road(temple))
    overlay('is-way', way())


if __name__ == '__main__':
    build()
