"""The raiders' lookout on the second pillar of the Drowned Causeway (`cwLookout48`), out of
../chatgpt/rework/cw-lookout-b.png: two bamboo legs on two stones, one deck, one rail with a cloth, one brace.
The pillar is narrower than the painter's lookout and the deck lies 48 over it, so a few columns between the
legs are left out and a few rows of the legs are laid twice; the brace is set again in its own upright slices.
Run: PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python np_zone_causeway_lookout.py"""
import numpy as np
from PIL import Image

from np_art import pieces, save
from np_settle import settled
from np_zone_causeway_painted import cut, tinted

WIDE = 70
# the old brown of the crane's bamboo, the quay's honey for the two stones, old linen for the red cloth
DRY = dict(multiply=(0.76, 0.8, 0.74), saturation=0.78)
HONEY = dict(multiply=(0.94, 1.06, 0.9), saturation=0.66)
LINEN = dict(multiply=(0.92, 1.06, 0.84), saturation=0.6)
# no outline darker than this: the painter's is black, and the zone draws in brown
INK = (40, 28, 21)

STONES = 72
CLOTH = (slice(13, 29), slice(35, 49))
# the brace: its columns, and the rows it lies in there
BRACE, UNDER_DECK, THICK = (13, 49), (41, 66), 4
COLUMNS_OUT, ROWS_TWICE = (14, 16, 18, 20, 23, 24), (45, 54, 61)
# each stone's own columns, and those left out of it so that both stand on the pillar
FEET = (((2, 18), (4, 5)), ((44, 60), (56, 57)))


def inked(picture):
    pixels = np.asarray(picture).copy()
    pixels[..., :3] = np.where(pixels[..., 3:] > 0, np.maximum(pixels[..., :3], INK), 0)

    return Image.fromarray(pixels)


def toned(painted):
    out = tinted(painted, **DRY)
    out.paste(tinted(painted, **HONEY).crop((0, STONES, painted.width, painted.height)), (0, STONES))
    raw = np.asarray(painted).astype(int)
    red = np.zeros(raw.shape[:2], bool)
    red[CLOTH] = (raw[..., 1] - raw[..., 2] < 24)[CLOTH] & (raw[..., 0] > 110)[CLOTH]
    out.paste(tinted(painted, **LINEN), (0, 0), Image.fromarray(np.where(red, 255, 0).astype(np.uint8)))

    return np.asarray(settled(inked(out), 0.02)).copy()


def narrowed_feet(pixels):
    """A stone loses columns on its outer side, and its outline comes in with it."""
    for (left, right), lost in FEET:
        stone = np.delete(pixels[STONES:, left:right], [column - left for column in lost], axis=1)
        pixels[STONES:, left:right] = 0
        # the cut lost the outline of the right one's end
        stone[1:, -1] = stone[-1, -2]
        start = left + len(lost) if left == FEET[0][0][0] else left
        pixels[STONES:, start:start + stone.shape[1]] = stone

    return pixels


def without_brace(pixels):
    """The lookout without its brace, and the brace as one upright slice for each of its columns."""
    top, foot = UNDER_DECK
    slices = []
    for column in range(*BRACE):
        rows = top + np.flatnonzero(pixels[top:foot, column, 3])
        # over it, under the deck, hangs the end of a beam
        start = rows[np.append(2, np.diff(rows)) > 1][-1]
        slices.append((start, pixels[start:min(rows[-1] + 1, start + THICK), column].copy()))
        pixels[top:foot, column] = 0

    return pixels, slices


def braced(pixels, slices):
    """The brace from leg to leg again, a straight one, on as many columns as there are now."""
    first, last = slices[0][0], slices[-1][0]
    count = len(slices) - len(COLUMNS_OUT)
    drop = len(ROWS_TWICE)
    for i in range(count):
        share = i / (count - 1)
        painted = slices[round(share * (len(slices) - 1))][1]
        row = round(first + drop + (last - first - drop) * share)
        behind = pixels[row:row + len(painted), BRACE[0] + i]
        behind[:] = np.where(behind[:, 3:] > 0, behind, painted)

    return pixels


def lookout():
    painted = pieces(cut('rework/cw-lookout-b', WIDE, 32), gap=2, smallest=60)[0]
    pixels, slices = without_brace(narrowed_feet(toned(painted)))
    rows = np.sort(np.append(np.arange(len(pixels)), ROWS_TWICE))
    pixels = np.delete(pixels[rows], COLUMNS_OUT, axis=1)

    return Image.fromarray(braced(pixels, slices))


if __name__ == '__main__':
    picture = lookout()
    print(save(picture, 'decks/cwLookout48.png').name, picture.size, len(picture.getcolors(1 << 20)))
