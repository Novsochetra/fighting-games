"""The Cave's light, laid over its road: the tint the game multiplies onto the rock (cold dusk that thickens
toward the roof's top and under the floors, amber round every flame, clear where the day falls), and the
warm and cold light it adds where those fall: big soft pools, the cell's spill over its doorstep."""
import numpy as np

from pd_fx_tools import glow, picture, stepped
from pd_kit_matter import noise

WIDTH, HEIGHT = 1152, 216
WET = 186
# multiplied on, never to black: the air no light reaches, the roof's top, the rock near the water
DUSK, ROOF, DEEP = (np.array(tint, float) for tint in ((200, 194, 212), (116, 106, 128), (152, 152, 182)))
AMBER, DAY = np.array([255, 226, 184], float), np.array([246, 252, 255], float)
WARM = (255, 156, 74)
COLD = (176, 204, 216)
# where a flame holds the dusk off, as (offset, row, reach): the camp's fire and the roof it lights, the cell, the clay lamp, the torches,
# the canoe's lamp and the hoist's (`phnom-da-air-cave-lights.js` puts the lights themselves there)
FLAMES = [(192, 128, 112), (196, 58, 46), (483, 112, 108), (588, 111, 74), (786, 100, 88), (806, 172, 34), (1081, 82, 58), (1112, 100, 84)]
# and the day: down the hole he fell by, the crack over the sump and the foot of its fall, the great chamber's hole (all
# of it in one light, so no step of the shade shows on its clouds) and where it lands, the hoist's shaft
DAYS = [(52, 26, 92), (74, 96, 66), (250, 30, 48), (300, 108, 56), (900, 30, 98, 44), (946, 112, 74), (1040, 60, 62), (656, 150, 50),
        # through the crack in the arch, down to the pool under it
        (346, 168, 40)]


def held_off(x, y, lights):
    """0 under no light, 1 at the heart of one."""
    held = np.zeros_like(x, float)
    for lx, ly, reach, *even in lights:
        away = np.maximum(np.hypot(x - lx, (y - ly) * 1.2) - sum(even), 0)
        held = np.maximum(held, np.clip(1 - away / (reach - sum(even)), 0, 1) ** 0.75)

    return held


def shade():
    y, x = np.mgrid[0:HEIGHT, 0:WIDTH].astype(float)
    mixed = lambda under, over, share: under + (over - under) * share[..., None]
    roof = np.clip((88 - y) / 88, 0, 1) ** 1.15
    deep = np.clip((y - 140) / 56, 0, 1)
    tint = mixed(mixed(np.broadcast_to(DUSK, (HEIGHT, WIDTH, 3)), ROOF, stepped(roof, 10)), DEEP, stepped(deep, 6))
    tint = mixed(tint, DAY, stepped(held_off(x, y, DAYS), 8))
    tint = mixed(tint, AMBER, stepped(held_off(x, y, FLAMES), 9))

    # the rock is wet a hand's breadth over the first flood
    soaked = y > WET + (noise((WIDTH, 8), (19, 8), 541)[0] * 3 + noise((WIDTH, 8), (5, 8), 542)[0] * 2.6)[None]
    tint = tint * np.where(soaked, 0.76, 1)[..., None]

    return picture(np.dstack([tint, np.full((HEIGHT, WIDTH), 255)]))


def on_the_line(offsets):
    """How light the zone is on the screen's first row, colour by colour, at these offsets into it: what is
    drawn over that row for a ride begins as dark as this."""
    top = np.asarray(shade()).astype(float)[:3, :, :3].mean(0) / 255
    wide = np.pad(top, ((8, 8), (0, 0)), mode='edge')
    smooth = np.stack([wide[at:at + 17].mean(0) for at in range(WIDTH)])

    return smooth[np.clip(offsets, 0, WIDTH - 1)]


def pool(width, height, colour, strength):
    """A soft oval of light, brightest in its middle."""
    y, x = np.mgrid[0:height, 0:width]
    far = np.hypot((x - width / 2 + 0.5) / (width / 2), (y - height / 2 + 0.5) / (height / 2))

    return glow(np.clip(1 - far, 0, 1) ** 1.6, colour, strength)


def spill():
    """The cell's candlelight out of its door and over the floor before it, widening as it goes."""
    width, height = 120, 34
    y, x = np.mgrid[0:height, 0:width]
    down = y / (height - 1)
    half = 18 + down * 40
    across = np.abs(x - width / 2 + 0.5) / half
    share = np.clip(1 - across, 0, 1) ** 0.9 * (1 - down * 0.55) * np.clip(down * 6, 0, 1) * np.clip((1 - down) * 2.6, 0, 1)

    return glow(share, WARM, 0.55)
