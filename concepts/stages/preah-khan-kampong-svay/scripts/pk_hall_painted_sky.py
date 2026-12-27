"""The evening over the Fallen Galleries (`gallery/evening`): the storm of `gal-scene`, and behind the tower that stands before
it there the storm of `gal-far`, over the strip of open sky with the low sun in it. `gallery/evening-early` is the same hour
before that sun is out, over the landing.

    ~/flux3-env/bin/python pk_hall_painted_sky.py
"""
import numpy as np

from pk_hall_painted_open_sky import FAR, FIRST, PLATE, SCENE, UP, WIDE, strip
from pk_hall_painted_seam import beside_along, best, patched
from pk_hall_painted_sun import MOST, around_the_sun
from pk_sheet import onto, palette_of
from pk_wall_painted_cut import LUMA, painting
from pk_wall_painted_save import save
from pk_wall_painted_tones import calmed

# the storm's rows of the game with the copper edge at its foot; the columns and the first row of the tower that hides it, a
# little more than it fills
STORM, TOWER, TOWER_TOP = 71, (186, 293), 29
# how many columns two paintings share where one goes over into the other, how many `gal-far` has past either end, and how far
# it is tried to either side of its own place to find where the two fit best
SHARED, LEFT_MORE, RIGHT_MORE, ASIDE = 70, 24, 40, 14

# the light of the two tones of the storm in each painting, at these rows of the game
AT = (0, 54, 61, 64, 68)
DARKS = {SCENE: (46, 57, 63, 66, 72), FAR: (36, 45, 45, 50, 56)}
LIGHTS = {SCENE: (64, 72, 79, 82, 88), FAR: (67, 73, 69, 66, 68)}
# the copper edge at its foot is so much more red than green, and nothing of the storm is lighter than this
REDDER, OPEN, BESIDE = {SCENE: 86, FAR: 72}, 88, 12
COPPER = (1.02, 1.14, 0.95)
# what the storm is brought to: its dark tone, its light one at the top and at the foot, and both in its far corner
DARK, DARK_FOOT, LIGHT, LIGHT_FOOT = (77, 55, 46), (90, 56, 44), (105, 69, 54), (128, 74, 51)
DARK_FAR, LIGHT_FAR = (63, 59, 56), (88, 73, 65)

# as long as its sun is behind the storm it is a tenth dimmer and a little redder
EARLY = (0.91, 0.87, 0.97)
# the plate's colours: the storm's, the open sky's
COLOURS = (22, 34)


def between(one, other, share):
    return np.array(one, float) + (np.array(other, float) - np.array(one, float)) * share[..., None]


def lifted(name):
    """A painting's storm at the game's rows."""
    return painting(name)[UP[name]:UP[name] + STORM, :WIDE[name]]


def shares(light, dark, pale):
    """How far every pixel is from the dark tone of its row to the light one."""
    rows = np.arange(len(light))
    dark, pale = (np.interp(rows, AT, tone)[:, None] for tone in (dark, pale))

    return np.clip((light - dark) / (pale - dark), -0.1, 1.2)


def painted(name):
    """One painting's storm, its copper edge and the open sky under it, in the tones of this evening: every pixel stays as far
    from the dark tone to the light one as it is painted."""
    art, rows = lifted(name), np.arange(STORM)[:, None]
    share = shares(art @ LUMA, DARKS[name], LIGHTS[name])
    foot = np.broadcast_to(np.clip(rows / 62, 0, 1), share.shape)
    dark, pale = between(DARK, DARK_FOOT, foot), between(LIGHT, LIGHT_FOOT, foot)
    out = dark + (pale - dark) * share[..., None]

    edge = (art[..., 0] - art[..., 1] > REDDER[name]) & (rows > 60)
    out[edge] = (art * COPPER)[edge]
    # where the edge has a gap, the open sky begins where it does beside the gap; that of `gal-far` is too dark
    has = edge.any(0)
    last = np.interp(np.arange(len(has)), np.flatnonzero(has), (STORM - 1 - edge[::-1].argmax(0))[has])
    # and a gleam inside the storm is not its edge: that is lower on both its sides
    near = np.lib.stride_tricks.sliding_window_view(np.pad(last, BESIDE, 'edge'), 2 * BESIDE + 1)
    lower = np.minimum(near[:, :BESIDE + 1].max(1), near[:, BESIDE:].max(1))
    last = np.where(lower - last > 2, lower, last)

    return np.where((rows > last)[..., None], strip()[:STORM, None], out)


def cooled(storm):
    """The storm's far corner, at the upper right, is a cold slate."""
    rows, columns = np.mgrid[:STORM, -FIRST:storm.shape[1] - FIRST]
    light = storm @ LUMA
    share = np.clip((light - LUMA @ DARK) / (LUMA @ LIGHT - LUMA @ DARK), 0, 1.2)
    cold = np.clip((columns - 40) / 260, 0, 1) * np.clip(1.15 - rows / 60, 0, 1) * (light < OPEN)

    return storm + (between(DARK_FAR, LIGHT_FAR, share) - storm) * cold[..., None]


def storm():
    """`gal-scene` in the middle, `gal-far` behind its tower and past both its ends."""
    scene, far = painted(SCENE), painted(FAR)
    wide, shifts = WIDE[SCENE], range(-ASIDE, ASIDE + 1)
    hidden = np.zeros(scene.shape[:2], bool)
    hidden[TOWER_TOP:, slice(*TOWER)] = True

    whole = best(patched(scene, far[:, np.clip(np.arange(wide) + shift, 0, WIDE[FAR] - 1)], hidden) for shift in shifts)
    long = LEFT_MORE + SHARED
    whole = best(beside_along(far[:, first:first + long], whole, SHARED) for first in range(0, WIDE[FAR] - long, 5))
    long = RIGHT_MORE + SHARED
    whole = best(beside_along(whole, far[:, first:first + long], SHARED) for first in range(0, WIDE[FAR] - long, 5))

    return np.pad(whole, ((0, 0), (FIRST - LEFT_MORE, PLATE[0]), (0, 0)), 'edge')[:, :PLATE[0]]


def sunless():
    out = np.repeat(strip()[:, None], PLATE[0], 1)
    out[:STORM] = cooled(storm())

    return out


def plate(sky):
    light = around_the_sun(*np.mgrid[:PLATE[1], -FIRST:PLATE[0] - FIRST])

    return np.minimum(sky + light * (sky @ LUMA > OPEN)[..., None], MOST)


def in_few(art, mask, colours, calm=False):
    """A part of a picture in so many colours; `calm`: no pixel alone in its colour."""
    paint = np.dstack([art[..., :3], np.full(mask.shape, 255.0)]) * mask[..., None]
    ramp = palette_of([paint], colours)
    out = onto(paint, ramp)
    if calm:
        out[mask, :3] = ramp[calmed((out[..., None, :3] == ramp).all(-1).argmax(-1), mask, 1)][mask]

    return out


def finished(sky, light=(1, 1, 1)):
    """In its colours; `light`: on the open sky alone, so the storm is the same to the pixel in every hour of it."""
    dark = sky @ LUMA < OPEN

    return in_few(sky, dark, COLOURS[0], True) + in_few(sky, ~dark, COLOURS[1]) * (*light, 1)


if __name__ == '__main__':
    before = sunless()
    save('evening', finished(plate(before)), sum(COLOURS), 'gallery')
    save('evening-early', finished(before, EARLY), sum(COLOURS), 'gallery')
