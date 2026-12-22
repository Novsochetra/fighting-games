"""The sluice's lower way, where the hero wades under the road: a recess under the lintel, its back
wall two shades darker than the face and darkest under the lintel, the gate at its back hauled half
up over a slot of daylight that the fields' water pours through, the keeper's lamp in its wall; in
front of it the stone steps out of the channel and the two jambs that carry the lintel."""
import numpy as np

from pd_kit_masonry import courses, pieces_field
from pd_kit_matter import calmed, noise, paint, shaded
from pd_zone_fields_kit import BRICK, MOSS, STONE
from pd_zone_fields_lamp import SPOUT, keepers_corner
from pd_zone_fields_sluice import boards
from pd_zone_fields_stone import CUT, DAY, GREEN, SILT, laid, rimmed
from pd_zone_fields_tools import picture
from pd_zone_fields_wet import WET_FROM, wet_stones

WIDE, TALL = 96, 72
POSTS = ((14, 20), (44, 50))
SLOT = (20, 44)
BOARD_FOOT, LIP = 20, 27
WARM = np.array((236, 168, 92), float)
BACK = dict(base=1.7, joint=0.5, joint_tone=0.3, round=0.3, own=0.45, rough=0.5, broad=0.5, edge=0.4, faint=0.2, patch=(40, 20))


def back_wall():
    """Thin old bricks in the dark of the recess, darkest under the lintel, the lowest courses green
    with what the water left on them, and drips run down from the lintel's underside."""
    tones = calmed(shaded(courses((WIDE, TALL), (4, 4, 4, 4), (7, 12), 205), BACK))
    rows = np.arange(TALL)[:, None]
    tones -= np.select([rows < 4, rows < 8, rows < 12], [1.3, 0.8, 0.35], 0)
    random = np.random.default_rng(206)
    for x in (6, 31, 58, 92):
        tones[3:3 + int(random.integers(14, 34)), x] -= 0.7
    pixels = paint(tones, BRICK)
    algae = (noise((WIDE, TALL), (6, 3), 207) + (rows - 40) / 22 > 0.6) & (tones < 1.6)
    pixels[algae] = (*MOSS[1].round().astype(int), 255)

    return pixels


def gate_in_back(pixels):
    """The gate at the back of the recess: its stone grooves, the board's rotted foot over the slot,
    and through the slot the pale fields the water comes from, falling at its lip."""
    for left, right in POSTS:
        tones = rimmed(shaded(pieces_field((right - left, TALL), [(0, 0, right - left, 11), (0, 11, right - left, 14),
                                                                     (0, 25, right - left, 12), (0, 37, right - left, 24)],
                                           np.random.default_rng(left), 0.4), {**CUT, 'base': 1.7}))
        laid(pixels, paint(calmed(tones), STONE)[:60], left, 0)
    planks = boards(SLOT[1] - SLOT[0], BOARD_FOOT + 3, 211).astype(int)
    planks[..., :3] = (planks[..., :3] * 0.62).astype(int)
    laid(pixels, planks.astype(np.uint8), SLOT[0], 0)
    seen = (DAY[3], DAY[2], DAY[2], DAY[1], GREEN[1], GREEN[0], SILT[3], SILT[2])
    for i, colour in enumerate(seen):
        row = BOARD_FOOT + i
        clear = pixels[row, SLOT[0]:SLOT[1], 3] == 0
        pixels[row, SLOT[0]:SLOT[1]][clear | (row >= BOARD_FOOT + 2)] = (*colour, 255)
    pixels[LIP:LIP + 2, SLOT[0]:SLOT[1]] = (*SILT[1], 255)
    threshold = paint(3.0 + noise((48, 16), (5, 2), 213)[:3, :POSTS[1][1] - POSTS[0][0]] * 0.6 - np.array([[0], [1.2], [2]]), STONE)
    laid(pixels, threshold, POSTS[0][0], 55)
    pixels[58:64, SLOT[0] - 3:SLOT[1] + 3] = paint(np.full((6, SLOT[1] - SLOT[0] + 6), 2.0) + noise((48, 16), (7, 2), 214)[:6, :SLOT[1] - SLOT[0] + 6], np.array(SILT, float))

    return pixels


def warmed(pixels, flames, reach=42, strength=0.62):
    """What the flames light: toward their colour and brighter, the nearer the more."""
    y, x = np.mgrid[0:pixels.shape[0], 0:pixels.shape[1]]
    near = np.zeros(pixels.shape[:2])
    for fx, fy in flames:
        near = np.maximum(near, np.clip(1 - np.hypot(x - fx, (y - fy) * 1.3) / reach, 0, 1))
    rgb = pixels[..., :3].astype(float)
    lit = rgb + (WARM * (0.45 + rgb.mean(-1, keepdims=True) / 255) - rgb) * (near[..., None] * strength)
    pixels[..., :3] = np.clip(lit, 0, 255).round().astype(np.uint8)

    return pixels


def reveal(pixels):
    """The opening's right side, where the lintel rests: squared stones, lit by the lamp."""
    tones = rimmed(shaded(pieces_field((6, 40), [(0, 0, 6, 9), (0, 9, 6, 13), (0, 22, 6, 10), (0, 32, 6, 8)],
                                       np.random.default_rng(231), 0.5), {**CUT, 'base': 2.6}))
    laid(pixels, paint(calmed(tones), STONE)[:34], WIDE - 6, 0)
    for column, share in enumerate((0.55, 0.65, 0.78, 0.9)):
        pixels[:, column, :3] = (pixels[:, column, :3] * share).astype(np.uint8)

    return pixels


def in_shade(pixels, keep):
    """The recess under the lintel, out of the day's light: duller and darker but where `keep`."""
    rgb = pixels[..., :3].astype(float)
    grey = rgb.mean(-1, keepdims=True)
    # the light off the water finds the wall's foot
    lift = np.interp(np.arange(TALL), [0, WET_FROM, WET_FROM + 10, TALL], [0.72, 0.8, 0.98, 0.94])[:, None, None]
    dull = (grey + (rgb - grey) * 0.72) * np.array((1, 1.01, 0.97)) * lift
    pixels[..., :3] = np.where(keep[..., None], rgb, dull).round().astype(np.uint8)

    return pixels


def recess():
    pixels = gate_in_back(laid(back_wall(), wet_stones(WIDE, TALL), 0, 0))
    keep = np.zeros((TALL, WIDE), bool)
    keep[BOARD_FOOT:LIP + 2, SLOT[0]:SLOT[1]] = True
    pixels = in_shade(pixels, keep)
    pixels = keepers_corner(pixels)
    pixels = reveal(pixels)

    return picture(warmed(pixels, [(SPOUT[0], SPOUT[1] - 3)]))
