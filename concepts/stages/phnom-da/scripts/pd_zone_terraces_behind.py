"""What stands behind the Brick Terraces' vaults, so that no two of them look out on the same wall: a second row of
piers farther back in the dark, and under the corbel vault's hanging roots a raiders' boat made fast, a bowl of oil lit
in it. A vault is `(middle, wide, spring, crown)`, as `Wall.vault` takes it."""
import numpy as np
from PIL import Image

from pd_art import home
from pd_kit_matter import ramp
from pd_zone_terraces_rings import inside, place
from pd_zone_terraces_roots import DARK, FRAMES
from pd_zone_terraces_wall import shifted

# the brick back there: its joints, the side turned away, its face, and the edge the day beyond falls on
BACK = ramp('#2f2628', '#43342f', '#574239', '#6a5144', '#8d6e58')
# the order set back in every vault, which narrows what is open of it
ORDER = 5


def farther_row(wall, vault, pier, half=5, wide=31, spring=-4, crown=12):
    """A second arcade seen through `vault`: one pier of it at offset `pier`, and the vaults it bears on either side,
    what lies past them in the light."""
    hole = inside(wall, vault, -ORDER) & ~wall.solid
    openings = np.zeros_like(hole)
    for way in (-1, 1):
        openings |= inside(wall, (pier + way * (half + wide / 2), wide, spring, crown))
    row = hole & ~openings
    joint = (wall.row % 4 == 3) | ((wall.x + (wall.row // 4) % 2 * 4) % 8 == 0)
    tones = np.where(wall.x > pier, 1.0, 2.0) + (place(wall, (pier, 0, 0, 0))[1] < 8) * 0.6 - joint
    wall.lay(row, tones, BACK)
    lit = row & (shifted(openings, (0, 1)) | shifted(openings, (-1, 0))) & hole
    wall.lay(lit, np.full(row.shape, 4.0), BACK)
    # deepest under the near vault's own ring
    wall.darken(row & ~shifted(hole, (3, 2)), 0.4, BACK[0])
    wall.solid |= row

    return wall


# the corbel vault: what is open of it, the left end of that and its crown's row
OPEN = dict(left=779, wide=26, middle=13, crown=137, tall=27)
# its roots: [across, how long]
ROOTS = ((2, 9), (5, 15), (8, 7), (10, 19), (15, 10), (17, 14), (20, 6), (23, 12))


def hung_roots(frame):
    pixels = np.zeros((44, OPEN['wide'], 4), np.uint8)
    for i, (x, long) in enumerate(ROOTS):
        top = OPEN['tall'] - round(OPEN['tall'] * max(1 - ((x + 0.5 - OPEN['middle']) / OPEN['middle']) ** 2, 0) ** 0.5)
        for down in range(long):
            swing = (down / 18) ** 1.5 * 1.6 * np.sin(2 * np.pi * (frame / FRAMES + i / 8))
            column = int(round(x + 0.6 * np.sin(down / 3 + x) + swing))
            if 0 <= column < OPEN['wide']:
                pixels[top + down, column] = (*DARK[max(2 - down * 3 // long, 0) + i % 2].astype(int), 255)

    return Image.fromarray(pixels)


# the end of the boat that shows: columns of its picture, the rest of it is behind the pier
BOW = (33, 59)
SHADED = (0.86, 0.8, 0.8)
CLAY = ramp('#5a2c1e', '#8e4a30', '#c07048')
FLAME = ('.o.', '.y.', 'oyo', 'ywy')
FLAMES = (0, 1, 0, -1)
HEAT = {'o': (238, 138, 48), 'y': (255, 206, 108), 'w': (255, 244, 208)}
LAMP = 11


def moored(frame):
    """Its bow, tied to the pier it lies against, a bowl of oil on its thwart; it is lit from the bowl and from nowhere
    else. Cut to the width of what is open, so it slides behind both piers."""
    boat = np.asarray(Image.open(home(f'dress/float-boat-{frame}.png')).convert('RGBA'))[:, BOW[0]:BOW[1]].astype(float)
    pixels = np.zeros((26, OPEN['wide'], 4))
    pixels[-boat.shape[0]:] = boat
    pixels[..., :3] *= SHADED
    top = int(np.flatnonzero(pixels[:, LAMP, 3])[0])
    rows, columns = np.mgrid[0:pixels.shape[0], 0:pixels.shape[1]]
    warm = np.clip(1 - np.hypot(columns - LAMP, rows - top) / 11, 0, 1)
    pixels[..., :3] += (np.array((236, 150, 74)) - pixels[..., :3]) * (np.floor(warm * 4) / 4 * 0.6)[..., None]
    for row, (reach, tone) in enumerate(((3, 2), (2, 1), (1, 0))):
        pixels[top - 2 + row, LAMP - reach:LAMP + reach + 1] = (*CLAY[tone], 255)
    for row, line in enumerate(FLAME):
        for across, mark in enumerate(line):
            if mark != '.':
                pixels[top - 6 + row, LAMP - 1 + across + (FLAMES[frame] if row < 2 else 0)] = (*HEAT[mark], 255)

    return Image.fromarray(pixels.round().clip(0, 255).astype(np.uint8))


def behinds():
    out = {f'hung-roots-{frame}': hung_roots(frame) for frame in range(FRAMES)}

    return out | {f'moored-{frame}': moored(frame) for frame in range(FRAMES)}
