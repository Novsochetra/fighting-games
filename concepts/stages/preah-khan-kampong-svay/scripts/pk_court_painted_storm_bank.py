"""The strips of the painted storm: `fx/storm-right` and `fx/storm-left` at the two ends of the Garuda Court, `fx/storm-lean`, the tongue of
it that Krut comes in, and of each the one in which its wind is let go (`-blown`, `-torn`). A billow is moved by whole pixels, out before
the painting that lies still under it; let go, the billows part along the painter's own lines and are carried out one after the other.

    ~/flux3-env/bin/python pk_court_painted_storm_bank.py
"""
import numpy as np
from PIL import Image

from pk_court_painted_storm import LEFT, RIGHT, coming_in
from pk_moat_painted_keep import MOAT
from pk_wall_painted_cut import LUMA, lay_on, solid

FX = MOAT.parent / 'fx'
FRAMES = 8
# how far out a billow comes, and how much of that it rises
REACH, RISE = 4, 0.5
# how the beats of the billows follow each other
BEAT = 3 / 8
# each strip: its storm, a frame's size, the frame's column and row of the storm's own first, and how many of it when it is let go
STRIPS = {
    'storm-right': (RIGHT, (192, 216), (4, -35), ('blown', 12)),
    'storm-left': (LEFT, (192, 216), (32, -13), ('blown', 12)),
    'storm-lean': (RIGHT, (214, 216), (4, -35), ('torn', 10)),
}
# billows that go as one, the first to go first, and how far each is carried by the end: past the screen's side
GOES = {'right': ((0,), (1, 2, 3, 4, 5), (6, 7)), 'left': ((0, 1, 2), (3,), (4, 5))}
FARTHEST, NEAREST, LIFT = 1.05, 0.72, 7
# so many rows of its own lowest pixels go on under the next billow, or a hair of light would stand between the two as they part
UNDER = 4
# a slit of light no higher than this between two billows closes with the lowest pixels of the upper one
SLIT = 5
# the low billows of the left end stand behind whoever walks the left base: their shade starts at this light, or a brown raider is lost in it
LOW, SHADE = (4, 5), 104


def frame(size):
    return np.zeros((size[1], size[0], 4))


def moved(part, by, size):
    return lay_on(frame(size), part, *by)


def part_of(art, number, ones):
    return np.where(np.isin(number, ones)[..., None], art, 0)


def hung(part):
    """A billow whose lowest pixels go on a few rows down."""
    out = part.copy()
    for _ in range(UNDER):
        lower = np.roll(out, 1, 0)
        lower[0] = 0
        out = np.where(solid(out)[..., None], out, lower)

    return out


def closed(art):
    """The storm without the slits at the roots of its billows, where a few pixels of bright sky would stand alone: from the root out."""
    out = art.copy()
    for column in range(art.shape[1] - 2, -1, -1):
        rows = np.flatnonzero(solid(art[:, column:column + 1])[:, 0])
        for row, past in zip(rows, np.diff(rows)):
            if 1 < past <= SLIT and solid(out[row + 1:row + past, column + 1:column + 2]).all():
                out[row + 1:row + past, column] = art[row, column]

    return out


def lit(storm):
    """The storm as it comes in, the low billows of the left end in the lighter ones of its own tones."""
    art, number = coming_in(storm)
    if storm is not LEFT:
        return art, number

    tones = np.unique(art[solid(art)][:, :3], axis=0)
    tones = tones[np.argsort(tones @ LUMA)]
    lights, low = tones @ LUMA, np.isin(number, LOW)
    wanted = SHADE + (art[low, :3] @ LUMA - lights[0]) * (lights[-1] - SHADE) / (lights[-1] - lights[0])
    out = art.copy()
    out[low, :3] = tones[np.abs(wanted[:, None] - lights).argmin(1)]

    return out, number


def playing(storm, size, first, turn):
    art, number = lit(storm)
    on = moved(art, first, size)
    for one in range(number.max() + 1):
        out = round(REACH * (1 - np.cos(2 * np.pi * (turn / FRAMES + one * BEAT))) / 2)
        lay_on(on, part_of(art, number, [one]), first[0] - out, first[1] - int(out * RISE))

    return closed(on)


def going(storm, size, first, share):
    art, number = lit(storm)
    on, goes = frame(size), GOES['left' if storm is LEFT else 'right']
    for place, ones in enumerate(goes):
        far = FARTHEST - (FARTHEST - NEAREST) * place / (len(goes) - 1)
        out = round(size[0] * far * share ** 1.7)
        part = part_of(art, number, ones)
        whole = part if place == len(goes) - 1 else np.where(solid(art)[..., None], hung(part), 0)
        lay_on(on, whole, first[0] + out, first[1] - round(LIFT * share))

    return closed(on)


def without_hairs(art):
    """Where a billow has moved, a column of it one pixel wide may stand alone in the air."""
    out = np.pad(art, ((0, 0), (1, 1), (0, 0)))
    for _ in range(2):
        there = solid(out)
        out[there & ~np.roll(there, 1, 1) & ~np.roll(there, -1, 1)] = 0

    return out[:, 1:-1]


def strip(name, frames):
    art = np.concatenate([without_hairs(one) for one in frames], 1).round().astype(np.uint8)
    art[~solid(art)] = 0
    picture = Image.fromarray(art)
    packed = picture.quantize(64, method=Image.Quantize.FASTOCTREE)
    # it takes the middle of each tone's alphas, and that of a solid one may come out as 254
    alphas = bytes(255 * (alpha > 127) for alpha in packed.palette.tobytes()[3::4])
    packed.save(FX / f'{name}.png', optimize=True, transparency=alphas)
    print(name, picture.size, len(np.unique(art[solid(art)][:, :3], axis=0)), 'colours')


if __name__ == '__main__':
    for name, (storm, size, first, (end, count)) in STRIPS.items():
        strip(name, [playing(storm, size, first, turn) for turn in range(FRAMES)])
        strip(f'{name}-{end}', [going(storm, size, first, turn / count) for turn in range(count)])
