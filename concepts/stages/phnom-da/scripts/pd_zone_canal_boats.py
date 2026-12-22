"""The raiders' boats as the canal shows them, from the crossings' own pictures and beside them:
a step darker, for they lie in the lane beyond the ferry; the longboat's ports, which read as three
stamped letters, painted out and made unevenly spaced oar holes with frayed lashings, and a patched
plank; the punt warmed out of its ghostly grey into wet wood."""
import numpy as np
from PIL import Image

from pd_art import GAME, PIECES

BOATS = GAME / 'sprites/boats'
HOLE = (17, 11, 16)
LIP = (98, 72, 50)
LASHING = [(150, 128, 96), (112, 92, 66)]
PATCH = [(104, 90, 70), (80, 68, 54), (40, 32, 30)]
FAR_STEP = 0.86


def ports_of(pixels):
    """The columns of each stamped port: where the hull's orange runs under its gunwale."""
    rgb = pixels[..., :3].astype(int)
    orange = (rgb[..., 0] > 160) & (rgb[..., 0] - rgb[..., 2] > 70) & (pixels[..., 3] > 0)
    # a port's U has the hull over it; the gunwale's lit edge has only the sky
    under_hull = np.zeros_like(orange)
    under_hull[2:] = (pixels[1:-1, ..., 3] > 0) & (pixels[:-2, ..., 3] > 0)
    orange &= under_hull
    columns = np.flatnonzero(orange.any(0))
    runs = np.split(columns, np.flatnonzero(np.diff(columns) > 2) + 1)

    # a port is four wide: the flag pole's foot and the splinters at the break are not
    return [(int(run.min()), int(run.max()), int(np.flatnonzero(orange[:, run].any(1)).max()))
            for run in runs if len(run) and run.max() - run.min() == 3]


def painted_out(pixels, left, right, foot):
    """A port's box filled with the hull planking beside it, row by row."""
    for row in range(foot - 5, foot + 1):
        for column in range(left - 1, right + 2):
            source = pixels[row, column - 9]
            if pixels[row, column, 3] and source[3]:
                pixels[row, column] = source


def oar_hole(pixels, column, row):
    pixels[row:row + 2, column:column + 2, :3] = HOLE
    pixels[row + 2, column:column + 2, :3] = LIP
    for step, (down, across) in enumerate(((2, 2), (3, 2), (4, 3))):
        if pixels[row + down, column + across, 3]:
            pixels[row + down, column + across, :3] = LASHING[step % 2]


def patch(pixels, left, row, across=11):
    """A plank let in over a split, lighter and greyer than the hull, its nail heads dark."""
    pixels[row:row + 2, left:left + across, :3] = PATCH[0]
    pixels[row + 1, left:left + across, :3] = PATCH[1]
    pixels[row + 2, left:left + across, :3] = PATCH[2]
    for column in (left + 1, left + across - 2):
        pixels[row, column, :3] = PATCH[2]


def far_lane(pixels, step=FAR_STEP, warm=(1.0, 1.0, 1.0)):
    rgb = pixels[..., :3].astype(float) * step * np.array(warm)
    pixels[..., :3] = np.clip(rgb, 0, 255).astype(np.uint8)


# the crossings' thick pole and its rag stand between these columns
POLE = (18, 40)
BAMBOO = [(196, 158, 98), (150, 112, 66), (74, 50, 34)]
RED = [(164, 58, 48), (124, 38, 38), (76, 22, 28)]
# the new pole: its column, the row of its fork, and the krama's rows (how far it blows out, lit first)
STAFF, FORK = 29, 3
KRAMA = [(3, 9), (1, 12), (0, 14), (0, 13), (1, 11), (3, 8)]


def without_pole(pixels):
    """The hull alone: what stands over the line of its rail between POLE's columns is gone."""
    first, last = POLE
    rails = [int(np.argmax(pixels[:, column, 3] > 0)) for column in POLE]
    for column in range(first, last):
        rail = round(rails[0] + (rails[1] - rails[0]) * (column - first) / (last - first))
        pixels[:rail, column] = 0


def staff(pixels, broken=False):
    """A thin mooring pole with a forked head, a krama flying from it as a short pennant: to the left,
    for the boat comes in from ahead, turned round, and so it blows before the storm. Snapped, a stump."""
    foot = int(np.argmax(pixels[:, STAFF, 3] > 0)) + 1
    top = foot - 7 if broken else FORK + 4
    for row in range(top, foot):
        node = (row - FORK) % 9 == 5
        pixels[row, STAFF] = (*BAMBOO[2], 255)
        pixels[row, STAFF + 1] = (*BAMBOO[0 if node else 1], 255)
    if broken:
        pixels[top - 1, STAFF + 1] = pixels[top - 2, STAFF + 1] = (*BAMBOO[0], 255)
        return

    for step in range(4):
        pixels[FORK + step, STAFF - 2 + step // 2] = (*BAMBOO[2], 255)
        pixels[FORK + step, STAFF + 3 - step // 2] = (*BAMBOO[0], 255)
    for down, (first, last) in enumerate(KRAMA):
        for out in range(first, last):
            row = FORK + 6 + down + (out > 4) + (out > 9)
            fold = (out + down) % 7 == 3 or down == len(KRAMA) - 1
            pixels[row, STAFF - 1 - out] = (*RED[2 if fold else 0 if down < 2 else 1], 255)
    pixels[FORK + 6:FORK + 9, STAFF:STAFF + 2] = (*RED[2], 255)


def bare_longboat(name):
    pixels = np.array(Image.open(PIECES / f'boats/{name}.png').convert('RGBA'))
    ports = ports_of(pixels)
    for left, right, foot in ports:
        painted_out(pixels, left, right, foot)

    for index, (left, right, foot) in enumerate(ports):
        oar_hole(pixels, left + (-4, 3, -1)[index % 3], foot - 3)

    if len(ports) > 2:
        patch(pixels, ports[0][1] + 7, ports[0][2] - 2)

    without_pole(pixels)
    far_lane(pixels)

    return pixels


def canal_longboat(name):
    pixels = bare_longboat(name)
    staff(pixels, broken=name.endswith('wreck'))

    return Image.fromarray(pixels)


def canal_punt(name):
    pixels = np.array(Image.open(PIECES / f'boats/{name}.png').convert('RGBA'))
    far_lane(pixels, 0.8, (1.08, 0.98, 0.86))

    return Image.fromarray(pixels)


def canal_boats():
    return {
        **{BOATS / f'{name}-canal{end}.png': canal_longboat(f'{name}{end}')
           for name in ('pd-longboat',) for end in ('', '-wreck')},
        **{BOATS / f'pd-punt-canal{end}.png': canal_punt(f'pd-punt{end}') for end in ('', '-wreck')},
    }
