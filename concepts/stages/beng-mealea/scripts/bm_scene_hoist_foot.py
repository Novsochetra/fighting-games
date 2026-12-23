"""Where the shaft stands on the hall: the hall's own masonry gone on up over its picture's last row, and the
cornice round the shaft's foot with what the raiders stood on it, the sill their masts are lashed to and the
feet of their props."""
import numpy as np
from PIL import Image

from bm_inks import NEW_TIMBER, ROOT, ROPE, in_light
from bm_kit_matter import noise
from bm_props_matter import blank, drawn, lay
from bm_save import BACKDROPS
from bm_scene_hoist_light import TALL, hard_light, in_gloom, unplummed
from bm_scene_hoist_parts import WIDE, timber
from bm_scene_pass_bond import aired_inks
from bm_scene_pass_cellar import stone
from bm_scene_pass_light import grid, shade
from bm_scene_pass_parts import LEFT as WALL_LEFT
from bm_scene_pass_ring import IN_ZONE, RING_LEFT, RING_TALL, ringed
from bm_scene_pass_roots import trunk
from bm_scene_pass_stone import INKS, painted as inked
from bm_scene_pass_turned import TURNED

# the hall's stones on the world's own columns and rows, and the shade the kit lies in up there
WORLD, SHADE, DEEP = (5628 + 768, -TALL), np.array([24, 38, 56]), 0.4
JOIN_TALL, JOIN_TOP = 60, TALL - 40
# how much of the hall's air is over each course of the cornice, (from its row on, how much)
AIR = (14, 0.5), (25, 1)
# the last stones of that ceiling, over the line from both its sides: (left, top, right, foot, how light), the rows from
# the line's own
CEILING = ((150, -19, 168, -4, 0.3), (168, -15, 184, 4, 0.36), (184, -20, 203, -5, 0.27), (184, -5, 197, 9, 0.33), (203, -16, 212, 2, 0.31))
# the ceiling the hall's first rows lie under hides the cornice's left end, whose courses come out from it one by one:
# (from its row on, the shaft's column)
COMES_OUT = (0, 219), (14, 210), (25, 217), (33, 213)
TIMBER = {**INKS, 'new_timber': in_light(NEW_TIMBER, 'pass'), 'rope': None, 'root': in_light(ROOT, 'pass')}
MASTS = (237, 347)


def masonry():
    """The hall's wall as the game lays it, gone on over the whole shaft."""
    fill = np.asarray(Image.open(BACKDROPS / 'fill-bm-pass.png').convert('RGB')).astype(float)
    rows, columns = (np.arange(TALL) + WORLD[1]) % fill.shape[0], (np.arange(WIDE) + WORLD[0]) % fill.shape[1]

    stone = fill[np.ix_(rows, columns)]
    for before, after in zip(*TURNED):
        stone[(stone == before).all(-1)] = after

    return (stone * (1 - DEEP) + SHADE * DEEP).round()


def stepped(line, course=13):
    """Where the masonry still stands under a `line`, a course at a time."""
    rows = np.arange(TALL)[:, None]

    return rows // course * course >= (line // course * course)[None]


def standing():
    """Up to about a third of the way to the drifts, its top as broken as any wall's in the hall."""
    line = 578 + 30 * noise((WIDE, 16), (52, 16), 15)[0] + 12 * noise((WIDE, 16), (21, 16), 16)[0]

    return stepped(line)


def sill():
    """The baulk both masts stand on, a rope drawn round each of its two lashings."""
    out = blank(WIDE, JOIN_TALL)
    foot = JOIN_TALL - RING_TALL
    timber(out, (MASTS[0] - 13, foot - 4), (MASTS[1] + 13, foot - 4), 8, 71, base=0.5)
    for x in MASTS:
        for row, ink in enumerate((0.3, 0.62, 0.95, 0.62, 0.3)):
            out.light[foot - 9:foot, x - 5 + row * 2:x - 3 + row * 2] = ink
            out.ink[foot - 9:foot, x - 5 + row * 2:x - 3 + row * 2] = 'rope'

        out.light[foot - 9:foot:3, x - 5:x + 5] = 0.18

    return out, in_light(ROPE, 'pass')


def join():
    """The cornice over the line the hall's picture ends on, its lower half the same as the hall's."""
    out = blank(WIDE, JOIN_TALL)
    foot = JOIN_TALL - RING_TALL
    lay(out, ringed(), RING_LEFT, foot)
    baulk, ropes = sill()
    lay(out, baulk)
    # a stone under each prop, as the hoist's own posts have
    for x in (214, 414):
        lay(out, drawn(('.kkkkkkkkkk.', 'khhhhhhhhmmk', 'khmmmkmmmmdk', 'kmmmdkmmmddk', 'kkkkkkkkkkkk'), dict(
            k=('slate', 0.06), h=('slate', 0.74), m=('slate', 0.52), d=('slate', 0.34))), x - 6, foot - 4)

    pixels = np.asarray(inked(out, {**TIMBER, 'rope': ropes})).copy()
    # by its last course the hall's air is over it, as it is over the stones that go on from there
    aired = np.asarray(inked(out, {**TIMBER, 'rope': ropes, **aired_inks(INKS)}))
    for row, much in AIR:
        pixels[foot + row:] = (pixels[foot + row:] * (1 - much) + aired[foot + row:] * much).round() if much < 1 else aired[foot + row:]

    for row, column in COMES_OUT:
        pixels[foot + row:, :column] = 0

    line = JOIN_TALL - 20
    stones = blank(WIDE, JOIN_TALL)
    for i, (left, top, right, low, light) in enumerate(CEILING):
        stone(stones, (left, line + top, right, line + low), light, 40 + i)

    roof = np.asarray(inked(stones, INKS))
    pixels = np.where(roof[..., 3:] > 0, roof, pixels)
    root = np.asarray(inked(trunk(blank(WIDE, JOIN_TALL), 0, JOIN_TOP), INKS))
    pixels = np.where(root[..., 3:] > 0, root, pixels)

    whole = np.zeros((TALL + 20, WIDE, 4), np.uint8)
    whole[JOIN_TOP:] = pixels

    return whole


def footed(pixels, light, sides):
    """The hall's masonry round the shaft's foot, up to its open `sides`."""
    left, right = sides
    x = np.arange(WIDE)[None]
    ragged = 8 * noise((TALL, 16), (13, 16), 8)[0][np.arange(TALL) // 13 * 13][:, None]
    stone = standing() & ((x < left[:, None] + ragged) | (x > right[:, None] + ragged))
    wall = masonry()
    timbered = np.isin(np.arange(WIDE), np.r_[209:220, 409:420])[None] & (light > 0) & (np.arange(TALL)[:, None] > 487)
    here = stone & ~timbered
    pixels[here, :3], pixels[here, 3] = wall[here], 255
    light[here] = (wall.mean(-1) / 200)[here]
    top = here & ~np.roll(stone, 1, 0)
    pixels[top, :3] = (92, 116, 131)

    return pixels, light


def cornice():
    """Its upper half in the shaft's light, its lower half in what the game lays over the hall's first rows."""
    whole = join()
    upper = in_gloom(whole[:TALL])
    tone = np.asarray(shade())[:20, IN_ZONE - WALL_LEFT:, :3].astype(float)
    lower = whole[TALL:].copy()
    tone = np.pad(tone, ((0, 0), (0, max(0, WIDE - tone.shape[1])), (0, 0)), mode='edge')[:, :WIDE]
    lower[..., :3] = np.where(lower[..., 3:] > 0, unplummed(hard_light(lower[..., :3].astype(float), tone)).round(), 0)

    return Image.fromarray(np.vstack([upper[JOIN_TOP:], lower]))
