"""The hermit's cell inside its frame: brown plaster going down to dark in its corners, one candle in a dark
niche over a stone shelf, a worn step at its threshold and soot over its lintel."""
import numpy as np

from pd_kit_matter import noise, ramp
from pd_zone_cave_belongings import AMBER, STEP, belongings, offering

OLD = ramp('#8c7a5e', '#a08b69', '#b59d76', '#c9b188')
# in the piece's own columns and rows: the room, the candles' light in it, the frame round it
ROOM = (91, 78, 132, 121)
FLAME = (111, 97)
# the niche as (its middle, half its width, its crown's row) and the shelf as (from, to, its top row)
NICHE = (111.5, 10, 83)
SHELF = (95, 129, 108)
WAX = np.array([(255, 240, 200), (240, 208, 146), (190, 142, 84)], float)
FRAME = (84, 70, 140, 133)


def hermitage(pixels):
    return stepped(sooted(dulled(browned(room(pixels)))))


def browned(pixels):
    """The frame's red mouldings, which showed as rows of lights once the room was amber, go to soot brown."""
    left, _, right, foot = FRAME
    here = pixels[64:foot, left:right]
    red, green, blue = here[..., 0], here[..., 1], here[..., 2]
    hot = (red > green * 1.55) & (red - blue > 26) & (np.arange(foot - 64)[:, None] < 24)
    light = here[..., :3] @ np.array([0.3, 0.59, 0.11])
    here[hot, :3] = AMBER[np.clip(light[hot] / 34, 0, 2).round().astype(int)]
    pixels[64:foot, left:right] = here

    return pixels


def dulled(pixels):
    """The painting's white flowstone over the boulder goes to old buff, its lit rims a tone over it."""
    light = pixels[..., :3] @ np.array([0.3, 0.59, 0.11])
    y = np.arange(pixels.shape[0])[:, None]
    pale = (light > 128) & (y < 104) & (np.ptp(pixels[..., :3], axis=-1) < 70)
    pixels[pale, :3] = OLD[np.clip((light[pale] - 128) / 26, 0, 3).round().astype(int)]

    return pixels


def room(pixels):
    """The back wall repainted in three clear values: brown plaster going down to dark in its corners, a dark
    arched niche with one candle in it, and the stone shelf that stands on, its upper edge lit hard."""
    left, top, right, foot = ROOM
    y, x = np.mgrid[top:foot, left:right]
    here = pixels[top:foot, left:right]
    flame_x, flame_y = FLAME
    far = np.hypot(x - flame_x, (y - flame_y) * 0.9)
    plaster = noise((48, 48), (7, 5), 201)[: foot - top, : right - left] * 0.45
    tones = 2.75 - np.clip((far - 9) / 13, 0, 1.6) + plaster - np.clip((SHELF[2] + 9 - y) / 4, 0, 1) * (y > SHELF[2] + 3) * 1.1
    # the top third keeps the dark, and the niche's candle has blackened the plaster over it up to the lintel
    tones -= np.clip((top + 15 - y) / 9, 0, 1) * 1.1
    up = np.clip((NICHE[2] + 2 - y) / 6, 0, 1)
    tones -= np.clip(1.3 - np.abs(x - flame_x - up * 1.5) / (4.5 + up * 3), 0, 1) * 1.5 * (y < NICHE[2] + 2)
    tones = shelf(niche(tones, x, y, far), x, y)
    here[..., :3] = AMBER[np.clip(tones, 0, 6).round().astype(int)]
    pixels[top:foot, left:right] = lit_candle(here, flame_x - left, SHELF[2] - top)

    return belongings(offering(pixels))


def niche(tones, x, y, far):
    """The arched niche: near black at its head, a little of the candle on its back, its right reveal lit."""
    middle, half, head = NICHE
    across = np.abs(x + 0.5 - middle) / half
    crown = head + 9 * np.clip(across, 0, 1) ** 2.6
    inside = (across < 1) & (y >= crown) & (y < SHELF[2])
    glow = np.where(far < 4.5, 2.4, np.where(far < 7, 1.2, 0))
    ring = (across < 1.22) & (y >= crown - 1.6) & (y < SHELF[2]) & ~inside

    return np.where(inside, glow, np.where(ring & (x > middle), 4.2, np.where(ring, 1.0, tones)))


def shelf(tones, x, y):
    """A slab let into the wall, its top edge the lightest line in the cell but for the flame."""
    left, right, top = SHELF
    on = (x >= left) & (x < right)
    near = np.clip(1 - np.abs(x - FLAME[0]) / 19, 0, 1)
    for row, tone in ((0, 4.6 + near), (1, 3.1 + near * 0.6), (2, 2.8 + near * 0.6), (3, 2.0), (4, 0.4), (5, 0.9)):
        tones = np.where(on & (y == top + row), tone, tones)

    return tones


def lit_candle(here, column, foot):
    """One candle in the niche with a flame a pixel wide, a cold stub either side, the incense bowl."""
    for up in range(7):
        here[foot - 1 - up, column - 1:column + 2, :3] = WAX if up < 6 else WAX[::-1]
    here[foot - 8, column, :3] = (92, 52, 28)
    for up, colour in ((9, (255, 190, 88)), (10, (255, 236, 168)), (11, (255, 246, 206)), (12, (255, 196, 92))):
        here[foot - up, column, :3] = colour
    for side, tall in ((-13, 3), (12, 4), (15, 2)):
        here[foot - tall:foot, column + side:column + side + 2, :3] = (AMBER[5], AMBER[3])
    bowl = column - 10
    here[foot - 3, bowl:bowl + 6, :3] = AMBER[5]
    here[foot - 2, bowl:bowl + 6, :3] = AMBER[1]
    here[foot - 1, bowl + 1:bowl + 5, :3] = AMBER[1]

    return here


def sooted(pixels):
    """What the candles have left on the stone over the door, and up out of it."""
    left, top, right, _ = FRAME
    y, x = np.mgrid[0:pixels.shape[0], 0:pixels.shape[1]]
    middle = (left + right) / 2
    up = np.clip((top + 4 - y) / 20, 0, 1)
    share = np.clip(1.15 - np.abs(x - middle + (y - top) * 0.12) / (19 - up * 9), 0, 1) * (1 - up) * ((y < top + 4) & (up < 1))
    share += noise((pixels.shape[1], pixels.shape[0]), (5, 4), 202) * 0.16 * (share > 0)
    for least, tone in ((0.2, 0.84), (0.5, 0.78), (0.78, 0.8)):
        pixels[(share > least) & (pixels[..., 3] > 0), :3] *= tone

    return pixels


def stepped(pixels):
    """A worn slab before the threshold, lit on its tread by the candles."""
    wear = np.round(noise((72, 8), (9, 8), 203)[0] * 0.8).astype(int)
    for i in range(72):
        column = 76 + i
        inset = 2 if i < 2 or i > 69 else 0
        glow = np.clip(1.2 - abs(i - 36) / 34, 0, 1)
        for row in range(131 + max(wear[i], 0) + inset, 138):
            tone = (3.2 if row <= 132 + max(wear[i], 0) else 1.6 - (row - 133) * 0.25) + glow * 0.9
            tone -= 1.3 * (i % 25 == 11 and row > 132)
            pixels[row, column] = (*STEP[int(np.clip(round(tone), 0, 4))], 255)

    return pixels
