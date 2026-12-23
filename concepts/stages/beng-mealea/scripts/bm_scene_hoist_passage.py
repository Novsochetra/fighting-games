"""The corbelled passage in the far wall of the hoist's shaft, a raider's lamp far in it: drawn as light with the wall
(bm_scene_hoist_wall.py), then lit on its pixels. Its columns are the wall's own."""
import numpy as np

from bm_kit_matter import ramp
from bm_scene_pass_cellar import stone
from bm_scene_pass_far import THRESHOLD

# the passage: its middle, its sill, half its width course by course from the top, and where its lamp stands
PASSAGE, SILL, COURSE = 194, 502, 6
HALVES = (5, 10, 15, 19, 22, 23, 23, 23, 23, 23)
LAMP = (189, 498)
# its three arches farther in stand before their own lamp: each a step warmer than the one before it, and the edge of
# its opening that looks at the flame lit, the nearer the more
FACES = ramp('#1b3145', '#28343f', '#443c38', '#5f4934', '#7c552f')
ARCHES = 3
# how many steps warmer an arch is right by the flame than far over it, and over how many pixels that thins out
WARMER, THINS = 1.7, 40
JOINT = 0.78
EDGES = ramp('#2f4a58', '#5a5a50', '#a06a38', '#e09a40')
# the wall at its end, a stone at a time, by how far that is from the flame
END = ramp('#bb813a', '#a8702f', '#78512f', '#584334', '#483d38')
NEAR = (6, 10, 15, 21)
# how far each arch's courses lie off the ones of the arch before it
OFF = 3


def passage(out):
    """The mouth of a corbelled passage, a course of the wall at a time, and three more of its arches farther in, each
    a little lower and narrower than the last: only flat edges, one behind the other."""
    random = np.random.default_rng(14)
    for deep, tone in enumerate((0.2, 0.13, 0.18, 0.1)):
        for i, half in enumerate(HALVES[:len(HALVES) - deep]):
            half -= deep * 4
            top = SILL - (len(HALVES) - deep - i) * COURSE
            if half < 2:
                continue

            # the arch that stands there, then what is through it
            out.light[top:top + COURSE, PASSAGE - half:PASSAGE + half] = tone
            out.light[top:top + COURSE, PASSAGE + half - 1] = 0.5
            out.light[top, PASSAGE - half:PASSAGE + half] = np.minimum(out.light[top, PASSAGE - half:PASSAGE + half], 0.08)

    for i, half in enumerate(HALVES):
        top = SILL - (len(HALVES) - i) * COURSE
        for side in (-1, 1):
            wide = int(random.integers(9, 17))
            near, away = PASSAGE + side * half, PASSAGE + side * (half + wide)
            stone(out, (min(near, away), top, max(near, away), top + COURSE), 0.42 + 0.05 * (i % 2), 80 + i * 2 + side)

    stone(out, (PASSAGE - 12, SILL - 11 * COURSE - 3, PASSAGE + 14, SILL - 10 * COURSE), 0.5, 77)
    for left, right, seed in ((-42, -9, 3), (-9, 16, 4), (16, 40, 5)):
        stone(out, (PASSAGE + left, SILL, PASSAGE + right, SILL + 8), 0.52, seed)
        out.light[SILL, PASSAGE + left:PASSAGE + right - 1] = 0.82


def opening(deep):
    """The mouth of the arch `deep` arches in, as (row, half its width), course by course."""
    halves = [(SILL - (len(HALVES) - deep - i) * COURSE, half - deep * 4) for i, half in enumerate(HALVES[:len(HALVES) - deep])]

    return [(top, half) for top, half in halves if half >= 2]


def lamplit(pixels):
    """The lamp far in: the arches before it dark but for their edges, the wall behind it warm, and its light on the
    sill between the two jambs."""
    for deep in range(ARCHES + 1):
        for top, half in opening(deep):
            there = np.s_[top:top + COURSE, PASSAGE - half:PASSAGE + half]
            if deep < ARCHES:
                arch_face(pixels[there][..., :3], deep, top, PASSAGE - half)
            else:
                end_wall(pixels[there][..., :3], top, PASSAGE - half)

        edged(pixels, deep)

    for x in range(PASSAGE - HALVES[-1], PASSAGE + HALVES[-1]):
        far = np.searchsorted((6, 12, 19), abs(x - LAMP[0]))
        pixels[SILL, x, :3] = EDGES[3 - far] if far < 3 else pixels[SILL, x, :3]

    for row, line in enumerate(BOWL):
        for column, letter in enumerate(line):
            if letter != '.':
                pixels[LAMP[1] - 4 + row, LAMP[0] - 3 + column, :3] = BURNING[letter]

    return pixels


def arch_face(face, deep, top, left):
    """A course of one arch: stone by its lower joint, and the warmer the nearer to the flame it lies."""
    y, x = np.mgrid[top:top + len(face), left:left + face.shape[1]]
    far = np.hypot(x - LAMP[0], y - LAMP[1] + 4)
    steps = deep + (deep > 0) * WARMER * np.clip(1 - far / THINS, 0, 1)
    level = np.floor(steps + 0.5 + (THRESHOLD[y % 4, x % 4] - 0.5) * 0.36).astype(int).clip(0, len(FACES) - 1)
    # no joint of one arch goes on in the one before it
    joint = (y == top + COURSE - 1 - deep % 2)[..., None]
    face[:] = np.where(joint, FACES[level] * JOINT, FACES[level])


def edged(pixels, deep):
    """The edge of an opening: its right side looks at the flame, its left one has less of it, its head the least."""
    courses = opening(deep)
    for i, (top, half) in enumerate(courses):
        up = (SILL - top) // COURSE
        for side, less in ((PASSAGE + half, 0), (PASSAGE - half - 1, 1)):
            level = deep - less - (up > 4) - (up > 7)
            if level > 0:
                pixels[top:top + COURSE - 1, side, :3] = EDGES[level]


def end_wall(face, top, left):
    """A course's worth of it, its own stones greater and none of their joints on the arches' ones."""
    y, x = np.mgrid[top:top + len(face), left:left + face.shape[1]]
    course = (y + OFF) // 8
    along = x + course * 7
    joint = ((y + OFF) % 8 == 0) | (along % 13 == 0)
    middle = along // 13 * 13 + 6.5 - course * 7, course * 8 + 4 - OFF
    far = np.hypot(middle[0] - LAMP[0], (middle[1] - LAMP[1] + 5) * 0.9)
    face[:] = END[np.searchsorted(NEAR, far)]
    face[joint] = face[joint] * JOINT


BOWL = ('...y...', '..ww...', '..wwy..', '.ywwo..', '..yo...', 'cccccck', '.ccckk.', '..ckk..')
BURNING = dict(w=(255, 240, 190), y=(255, 205, 110), o=(240, 150, 60), c=(190, 112, 62), k=(98, 58, 44))
