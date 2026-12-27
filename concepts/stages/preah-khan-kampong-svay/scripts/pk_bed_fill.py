"""The baray's mud in section, 512 x 160 and seamless: floods laid down one on the other, each a crust that
cracked into clods and sank on clay. One flood keeps its brown clay and its line of shells; the rest are pale.
"""
from dataclasses import dataclass

import numpy as np

from pk_sheet import clear, cut, light, regions, solid
from pk_sheet_stones import is_dark

WIDTH, HEIGHT = 512, 160
# where things lie on the halved sheet: (left, top, right, bottom)
SECTION, CLODS, PLATES = (7, 30, 98, 66), (7, 30, 98, 49), (122, 52, 236, 65)
# what stands in the section and would come round with it: (its box, clean clay to lay there instead)
STANDING = [((28, 44, 38, 51), (66, 57)), ((19, 47, 29, 51), (76, 57)), ((56, 45, 65, 51), (10, 57)), ((64, 47, 72, 51), (38, 41)),
            ((72, 43, 83, 51), (64, 57)), ((10, 49, 16, 51), (34, 41)), ((20, 56, 33, 64), (37, 56)), ((53, 56, 66, 64), (72, 57))]
# a crack like a hook, which the eye finds again wherever it returns
HOOK, BESIDE_HOOK = (14, 30, 20, 36), [(8, 30), (24, 33)]
SHELLS = [(27, 44, 39, 51), (55, 45, 65, 51), (64, 47, 72, 51), (72, 42, 84, 50)]


@dataclass
class Flood:
    """One bed of the section. `y`: the world row it starts on; `sway`: how far it rises and falls; `phase`: beds
    of one phase swing together, as the ground they lie on did."""
    source: np.ndarray
    y: int
    phase: int
    sway: float = 3
    spans: tuple = (50, 86)


def relaid(sheet, box, donor, only_dark=False):
    left, top, right, bottom = box
    low, high = donor
    there = np.s_[top:bottom, left:right]
    clay = sheet[high:high + bottom - top, low:low + right - left].copy()
    keep = is_dark(sheet[there]) if only_dark else np.ones(clay.shape[:2], bool)
    sheet[there] = np.where(keep[..., None], clay, sheet[there])


def cleaned(sheet):
    out = sheet.copy()
    for donor in BESIDE_HOOK:
        relaid(out, HOOK, donor, only_dark=True)
    for box, donor in STANDING:
        relaid(out, box, donor)

    return out


def levelled(values, share=0.8):
    """A bed that was painted lit from above, every row as light as the next: in the ground no sun falls on it."""
    out, rock, tone = values.copy(), ~is_dark(values), light(values)
    middle = tone[rock].mean()
    for y in np.flatnonzero(rock.any(1)):
        out[y, rock[y], :3] *= 1 + (middle / tone[y][rock[y]].mean() - 1) * share

    return out


def swayed(phase, reach, width=WIDTH):
    turns = np.random.default_rng(phase).uniform(0, 2 * np.pi, 3)

    return lambda x: round(reach * sum(
        share * np.sin(2 * np.pi * x / width * times + turn) for share, times, turn in zip((0.7, 0.35, 0.2), (2, 5, 9), turns)))


def piece_of(source, spans, random):
    """A stretch of a bed, as painted or in the mirror, and the place it came from."""
    size = min(int(random.integers(*spans)), source.shape[1])
    low = int(random.integers(source.shape[1] - size + 1))
    is_turned = bool(random.integers(2))
    piece = source[:, low:low + size]

    return (piece[:, ::-1], -low - size / 2) if is_turned else (piece, low + size / 2)


def returning(place, before):
    """How much the eye would mind a piece whose like lies near by. In the mirror beside itself it makes a face."""
    alike = [max(0, 1 - abs(abs(place) - abs(other)) / 20) * (60 if place * other < 0 else 40) for other in before]

    return sum(alike)


def lay_flood(quilt, flood, random, tries=20, apart=170):
    """A bed from end to end: of many pieces tried at each place, the one that joins best and has not been near."""
    x = start = int(random.integers(quilt.width))
    laid, sway = [], swayed(flood.phase, flood.sway, quilt.width)
    is_near = lambda one, other: min((one - other) % quilt.width, (other - one) % quilt.width) < apart
    while x < start + quilt.width:
        found = []
        for turn in range(tries):
            piece, place = piece_of(flood.source, flood.spans, random)
            y = flood.y + sway(x + piece.shape[1] / 2)
            found.append((quilt.cost(x, y, piece) + returning(place, [other for other, at in laid if is_near(x, at)]), turn, y, place, piece))
        _, _, y, place, piece = min(found, key=lambda one: one[:2])
        quilt.lay(x, y, piece)
        laid.append((place, x))
        x += int(piece.shape[1] * 0.72)


def lay_whole(quilt, flood, places):
    """Stretches of the painting as it is, shells, slabs and roots together, let into a flood laid without them:
    (their columns in the section, where they go, in the mirror or not)."""
    sway = swayed(flood.phase, flood.sway, quilt.width)
    for (low, high), x, is_turned in places:
        piece = flood.source[:, low:high]
        quilt.lay(x, flood.y + sway(x + (high - low) / 2), piece[:, ::-1] if is_turned else piece, core=0.8)


def closed_up(quilt, clods, random, size=(26, 12)):
    """Where one flood rose off the one under it, clods between them."""
    width, height = size
    while (~solid(quilt.canvas)).any():
        y, x = np.argwhere(~solid(quilt.canvas))[0]
        tried = []
        for _ in range(16):
            left = int(random.integers(clods.shape[1] - width))
            tried.append(clods[:height, left:left + width])
        across, down = x - 4, y - height // 2
        quilt.lay(across, down, min(tried, key=lambda one: quilt.cost(across, down, one)), core=0)


def thing(sheet, box, least=128):
    """A shell alone, with the dusk that lies under it."""
    band = cut(sheet, box)
    pale = (light(band) > least) & (band[..., 0] - band[..., 2] < 62)
    # a shell lies flat: a row of a pixel or two under it is the slab's
    pale[pale.sum(1) < 3] = False
    left, top, right, bottom, _ = max(regions(pale), key=lambda one: one[4])
    out = clear(bottom - top + 2, right - left + 2)
    keep = np.pad(pale[top:bottom, left:right], ((0, 2), (1, 1)))
    out[keep] = band[pale & np.pad(np.ones((bottom - top, right - left), bool), ((top, len(band) - bottom), (left, band.shape[1] - right)))]
    under = (np.roll(keep, 1, 0) | np.roll(keep, 1, 1)) & ~keep
    out[under] = [52, 52, 53, 255]

    return out


def set_in(quilt, piece, x, y, dim=1.0):
    dull = piece.copy()
    dull[..., :3] *= dim
    at = quilt.at(x, y, dull)
    quilt.canvas[at] = np.where(solid(dull)[..., None], dull, quilt.canvas[at])
