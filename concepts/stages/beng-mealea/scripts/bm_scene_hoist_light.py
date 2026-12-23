"""The light in the hoist's shaft: its stone from the hall's slate to the court's blue-jade, the raiders'
lamps on it, and the hall's own gloom that comes up into its foot. Whatever turns, turns a whole stone at a
time, or over so many rows that no line is seen across the screen."""
import numpy as np
from PIL import Image

from bm_art import BACKDROPS
from bm_inks import NEW_TIMBER, ROOT, STONE, in_light
from bm_kit_matter import noise, ramp
from bm_kit_pass_inks import DAMP, MOSS, SLATE
from bm_scene_pass_far import THRESHOLD
from bm_scene_pass_light import LEVEL, TONES, field
from bm_scene_pass_parts import LEFT as WALL_LEFT
from bm_scene_pass_ring import DEEPEST, IN_ZONE

TALL = 684
STEPS = 16
NEUTRAL = 128.0
FAR = ramp('#17232f', '#1e3142', '#274155', '#325369', '#42687e', '#5b8494', '#84a9ac', '#b2cec4')
FAR_TOP = ramp('#0d2830', '#12363f', '#194750', '#235b62', '#337475', '#53948d', '#86bfab', '#c4e6cf')
# the last of the gloom thins out up to this row
CLEAR_OF_THE_HALL = 430


def ramps_for(ink):
    low, high = {
        'slate': (SLATE, STONE['heap']), 'damp': (DAMP, STONE['heap']), 'moss': (MOSS, MOSS * [0.72, 0.94, 0.98]), 'root': (in_light(ROOT, 'pass'), in_light(ROOT, 'heap')),
        'new_timber': (in_light(NEW_TIMBER, 'pass'), in_light(NEW_TIMBER, 'heap')), 'far': (FAR, FAR_TOP),
    }[ink]

    return [np.clip(low + (high - low) * step / STEPS, 0, 255).round() for step in range(STEPS + 1)]


def grid(height, width):
    return np.tile(THRESHOLD, (height // 4 + 1, width // 4 + 1))[:height, :width]


def rising(shape):
    """How far the light has turned from the hall's slate to the court's blue, in steps as small as the eye
    lets go by."""
    height, width = shape
    share = np.clip(1 - (np.arange(height)[:, None] - 40) / 470, 0, 1) + noise((width, height), (60, 30), 77) * 0.06

    return np.clip((share * STEPS).round(), 0, STEPS).astype(int)


def painted(drawing):
    out = np.zeros((drawing.height, drawing.width, 4), np.uint8)
    turn, solid = rising(drawing.light.shape), ~np.isnan(drawing.light)
    for ink in np.unique(drawing.ink[solid]):
        for step, colours in enumerate(ramps_for(str(ink))):
            mine = solid & (drawing.ink == ink) & (turn == step)
            level = np.clip((drawing.light[mine] * (len(colours) - 1)).round().astype(int), 0, len(colours) - 1)
            out[mine, :3], out[mine, 3] = colours[level], 255

    return out


# the hall's tones, then a light that changes nothing, a step or two past the last of them
CLEAR = LEVEL + 1.6
FINE = 6


def tone_at(steps):
    """The colour of the gloom at each of its steps, and at what lies between two of them."""
    steps = np.round(np.clip(steps, 0, CLEAR) * FINE) / FINE
    table = np.vstack([TONES[:LEVEL + 1], [NEUTRAL] * 3])

    return np.dstack([np.interp(steps, [*range(LEVEL + 1), CLEAR], table[:, i]) for i in range(3)])


# how far up the hall's own light and shade on its first row are told from each other
TOLD = 44


def hall_gloom(shape, left=0, deeper=0.0):
    """Which of those tones lies where: at the foot what the hall has on its first row right under it, a little
    higher only how deep it is, so no line is ever seen up the wall."""
    height, width = shape
    first = np.clip(LEVEL + field()[0] * 5, 0, LEVEL)
    at = np.clip(np.arange(width) + left + IN_ZONE - WALL_LEFT, 0, len(first) - 1)
    up = TALL - np.arange(height)[:, None]
    told = np.clip(1 - up / TOLD + 0.2 * noise((width, height), (22, 14), 4), 0, 1)
    share = np.clip(up / (TALL - CLEAR_OF_THE_HALL), 0, 1)
    start = first.mean() + (first[at][None] - first.mean()) * told - deeper

    return start + share ** 0.8 * (CLEAR - start) + 0.35 * noise((width, height), (40, 26), 6) * np.sin(share * np.pi)


def hard_light(rgb, tone):
    """What the game's `hard-light` makes of `rgb` under `tone`, both 0 to 255."""
    below, over = rgb / 255, tone / 255
    out = np.where(over <= 0.5, 2 * below * over, 1 - (1 - below) * (2 - 2 * over))

    return np.maximum(out * 255, DEEPEST)


def unplummed(rgb):
    """A brown root in blue light would come out plum: it goes brown."""
    rgb[..., 2] = np.where(rgb[..., 0] >= rgb[..., 1], np.minimum(rgb[..., 2], rgb[..., 1]), rgb[..., 2])

    return rgb


def in_gloom(pixels, left=0, deeper=0.0, day=0.0):
    """The hall's gloom, thinning out upward, and what `day` takes off it."""
    out = pixels.copy()
    steps = hall_gloom(pixels.shape[:2], left, deeper) + day
    laid = unplummed(hard_light(pixels[..., :3].astype(float), tone_at(steps)))
    lit = (steps < CLEAR) & (pixels[..., 3] > 0)
    out[lit, :3] = laid.round()[lit]

    return out
