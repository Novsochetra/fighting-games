"""The rooms behind the gallery's two doors, a wall away: a lintel from pier to pier, a window and a door of the
court between them, each in its frame, and the day that falls in over the floor and what lies on it. The piers
stand so close that no opening is ever seen by itself. Part of the wall's second plane (bm_scene_pass_mid.py)."""
from dataclasses import dataclass

import numpy as np

from bm_kit_matter import noise
from bm_scene_pass_bond import small_stones
from bm_scene_pass_court import AIR as OUTSIDE, court
from bm_scene_pass_ends import broken_end
from bm_scene_pass_light import grid
from bm_scene_pass_parts import spread
from bm_scene_pass_room_stones import block, framed, lintel, pier

TALL = 216
# a step under the shafts of day that fall into the gallery itself
DIM = (OUTSIDE * (0.88, 0.94, 0.98)).round()


@dataclass(frozen=True)
class Room:
    """Its columns, the row its lintel starts on and that of its floor, its piers' left edges, its openings as
    (middle, half its width, top row, sill, the court's seed) and what fell on its floor as (left, wide, tall)."""
    span: tuple
    lintel: int
    floor: int
    piers: tuple
    openings: tuple
    fallen: tuple
    # the seed of its right end, where the wall has come down
    broken: int = None


ROOMS = (
    Room((366, 512), 83, 147, (394, 458), ((432, 12, 99, 131, 3), (489, 11, 101, 147, 5)), ((408, 13, 8), (420, 9, 5), (474, 8, 5))),
    Room((956, 1090), 45, 135, (970, 1036), ((1010, 14, 72, 112, 21),), ((984, 15, 9), (998, 10, 6), (1050, 9, 5)), 11),
)


def walled(room):
    """Its back wall, hardly lit but round the openings."""
    left, right = room.span
    x, y = np.arange(left, right)[None].astype(float), np.arange(TALL)[:, None].astype(float)
    light = np.nan_to_num(spread(small_stones(base=0.36, bite=0.75), right - left, TALL, left, 60).light, nan=0.1)
    near = np.zeros((TALL, right - left))
    for middle, half, top, sill, _ in room.openings:
        near = np.maximum(near, np.clip(1.3 - np.hypot((x - middle) / (half * 2.7), (y - (top + sill) / 2) / 46), 0, 1))

    tones = light * 7 * (0.52 + 0.62 * near)

    return tones - 1.1 * np.clip((room.lintel + 22 - y) / 22, 0, 1) * (y > room.lintel)


def day_of(room, shape):
    """What falls in: a slanted bar under every opening, and where it lies on the floor."""
    left, right = room.span
    x, y = np.arange(left, right)[None].astype(float), np.arange(TALL)[:, None].astype(float)
    out = np.zeros(shape)
    for middle, half, top, sill, _ in room.openings:
        aside = middle + (y - (top + sill) / 2) * 0.42
        across = np.abs(x - aside) / (half * (0.9 + np.clip(y - sill, 0, 60) * 0.018))
        out = np.maximum(out, np.clip(1.3 - across, 0, 1) * (y >= top + 4) * np.interp(y, (top, top + 14, room.floor, TALL), (0, 0.8, 1, 0.55)))

    return out


def floored(tones, room):
    """Flags that go away from us in level courses, their edge the first of them."""
    left, right = room.span
    x, y = np.arange(left, right)[None], np.arange(TALL)[:, None]
    course = (y - room.floor) // 7
    joint = ((y - room.floor) % 7 == 6) | ((x + course * 13) % 25 == 0)
    flags = 1.25 - 0.55 * joint - 0.09 * course + 0.3 * noise((right - left, TALL), (17, 3), 8)
    tones[:] = np.where(y >= room.floor, flags, tones)
    tones[room.floor] = 2.6
    for at, wide, tall in room.fallen:
        block(tones, at - left, room.floor - tall + 2, wide, tall)


def room_of(room):
    """Tones on the plane's own ramp, met in a dither."""
    left, right = room.span
    tones = walled(room)
    lintel(tones, room.lintel)
    for opening in room.openings:
        framed(tones[:, :], tuple([opening[0] - left, *opening[1:]]))

    for at in room.piers:
        pier(tones, at - left, room.lintel + 9, room.floor)

    floored(tones, room)
    tones += 1.5 * day_of(room, tones.shape) * (1 - np.clip((tones - 3.6) / 2, 0, 1))
    if room.broken is not None:
        broken_end(tones, room.broken)

    stands = ~np.isnan(tones)
    tones = np.nan_to_num(tones)
    whole = np.floor(tones)

    return np.clip(whole + (tones - whole > 0.4 + 0.2 * grid(*tones.shape)), 0, 6).astype(int), stands


LOOKS = (
    dict(foot=(0.62, 0.97), lean=0.13, tree=0.18, top_leaves=((0.1, 0.02), (0.55, 0.0), (0.98, 0.08), (0.05, 0.24), (1.0, 0.3))),
    dict(foot=None, tree=0.6, top_leaves=((0.1, 0.05), (0.8, 0.0), (0.12, 0.4), (1.0, 0.5))),
)


def court_in(opening, look):
    """The court through one opening, in its own few values."""
    _, half, top, sill, seed = opening

    return DIM[np.clip(court(2 * half, sill - top, seed=seed, **look).round().astype(int), 0, 6)]


def furnished(pixels, ramp):
    """Every room laid into the plane's pixels."""
    for room in ROOMS:
        left, right = room.span
        tones, stands = room_of(room)
        pixels[:, left:right, :3], pixels[:, left:right, 3] = ramp[tones], 255 * stands
        for opening, look in zip(room.openings, LOOKS):
            middle, half, top, sill, _ = opening
            pixels[top:sill, middle - half:middle + half, :3] = court_in(opening, look)

    return pixels
