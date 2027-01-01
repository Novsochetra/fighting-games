"""The Signal Tyrant's poses on the game's pixels. ChatGPT painted two to a picture and never quite as large twice, so each
is brought to one size by the length of his helmet, and all of them go through Pixelize on one sheet, for one set of
colours. Nothing is drawn."""
import numpy as np
from PIL import Image, ImageFilter

from sd_art import MISSION, cleared, labelled, trimmed
from sd_one_sheet import pixelized

# (painting, which of its two): how long his helmet is painted there. Where its plates stand open, by his cannon
HELMETS = {
    (1, 0): 80, (1, 1): 81, (2, 0): 82, (2, 1): 82, (4, 0): 84, (4, 1): 85, (5, 0): 89, (5, 1): 91, (6, 1): 80,
    (7, 0): 82, (7, 1): 84, (8, 0): 80, (8, 1): 81, (9, 0): 87, (9, 1): 87, (10, 0): 91, (10, 1): 86, (11, 0): 92,
    (11, 1): 92, (12, 0): 74, (12, 1): 75, (13, 0): 81, (13, 1): 81, (14, 0): 83,
}
HELMET = 68
# a painted pixel is two of the picture's
PAINTED = 2
# what Pixelize found in the paintings, cold and blue, and under it, ink by ink, the set he wears in the game: the warm iron
# and the sandstone of his zone, with the blue of his lamps left as it is
PAINTED_INKS = MISSION / 'palettes/tyrant-painted.hex'
INKS = MISSION / 'palettes/tyrant.hex'


def inks_of(path):
    return np.array([list(bytes.fromhex(ink)) for ink in path.read_text().split()], np.int32)


def toned(painting):
    """the painting in the zone's light: each spot moved as far as the ink nearest to it moves"""
    picture = np.asarray(painting.convert('RGBA')).astype(np.int32)
    was, now = inks_of(PAINTED_INKS), inks_of(INKS)
    colours, spots = np.unique(picture[..., :3].reshape(-1, 3), axis=0, return_inverse=True)
    nearest = np.concatenate([((part[:, None] - was) ** 2).sum(-1).argmin(1) for part in np.array_split(colours, 64)])
    moved = np.clip(colours + (now - was)[nearest], 0, 255)[spots.ravel()].reshape(*picture.shape[:2], 3)

    return Image.fromarray(np.dstack([moved, picture[..., 3]]).astype(np.uint8))


def halves(number):
    """the two poses of a picture, left to right: its two great pieces, each with the small ones nearest to it"""
    picture = np.asarray(cleared(Image.open(MISSION / f'chatgpt/boss/tyrant-{number}.png')))
    coarse = 4
    labels, count = labelled(picture[::coarse, ::coarse, 3] > 0)
    sizes = np.bincount(labels.ravel())
    middles = np.array([np.nonzero(labels == one)[1].mean() for one in range(1, count + 1)])
    great = sorted(np.argsort(sizes[1:])[-2:], key=lambda one: middles[one])
    side = np.concatenate([[-1], np.abs(middles[:, None] - middles[great]).argmin(1)])
    # one coarse step wider, so the thin outline between two coarse points is kept
    mine = [np.asarray(Image.fromarray(side[labels] == one).filter(ImageFilter.MaxFilter(3))) for one in (0, 1)]
    whole = [part.repeat(coarse, 0).repeat(coarse, 1)[:picture.shape[0], :picture.shape[1], None] for part in mine]

    return [trimmed(Image.fromarray(np.where(part, picture, 0).astype(np.uint8))) for part in whole]


def sized(spot, picture):
    scale = HELMET / HELMETS[spot] / PAINTED

    return round(picture.width * scale), round(picture.height * scale)


def poses():
    """{(painting, which): his pose, cut to its edges}, in one set of colours"""
    numbers = sorted({number for number, _ in HELMETS})
    found = {(number, which): half for number in numbers for which, half in enumerate(halves(number))}
    found = {spot: half for spot, half in found.items() if spot in HELMETS}
    done = pixelized('tyrant', [(toned(half), sized(spot, half)) for spot, half in found.items()], INKS)

    return dict(zip(found, done))
