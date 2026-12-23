"""Half a vault in the far wall of the hoist's shaft, behind the deck where the climb is longest: its left haunch and
its crown still stand, the light from the court on their backs, the rest has come down on its sill, and a mason's
lamp has gone out there. On the far wall's own columns and rows (bm_scene_hoist_wall.py)."""
import numpy as np
from PIL import Image

from bm_kit_matter import noise
from bm_props_matter import lay
from bm_save import BACKDROPS, home_of
from bm_scene_pass_cellar import stone
from bm_scene_pass_heap import tilted

# the middle its stones are laid round, and how far their inner and their outer edge are from that
MIDDLE, INNER, OUTER = (96, 266), 35, 52
# its stones from the left springer round to where it broke, in degrees, and how far each has slipped out of the ring
STANDS = ((180, 0), (160, 0), (141, 1), (121, 0), (103, 2), (84, 0), (66, 3))
BROKE = 50
# the sill: (left, row, right), and what lies on it as (left, top, right, foot, light)
SILL = 38, 268, 156
FELL = (118, 246, 141, 262, 0.62), (134, 253, 152, 266, 0.5), (106, 257, 119, 268, 0.44)
# the lamp of whoever worked by it: (picture, its left edge), and the shaft's air that is over it
LEFT_BEHIND = ('pass-lamp-floor-dark', 74),
AIR = (62, 104, 112)


def ring(x, y):
    across, up = x - MIDDLE[0], MIDDLE[1] - y

    return np.hypot(across, up), np.degrees(np.arctan2(up, across))


def mouth(out, x, y):
    """The dark behind it: deepest under the crown, a little of the evening on its floor, and at its right no edge but
    the stones that lie there."""
    far, _ = ring(x, y)
    inside = (far < INNER) | (np.abs(x - MIDDLE[0]) < INNER) & (y >= MIDDLE[1])
    inside &= y < SILL[1]
    courses = 0.05 * (((y - 220) % 9) > 0) * (((x + 7 * ((y - 220) // 9)) % 17) > 0)
    deep = 0.1 + courses + 0.1 * np.clip((y - 236) / 30, 0, 1) + 0.04 * noise((out.width, out.height), (9, 6), 41)
    out.light[inside] = deep[inside]


def voussoirs(out, x, y):
    """The stones of the ring, wedge by wedge: pale along their backs, dark in their joints and under their feet."""
    grain = noise((out.width, out.height), (6, 4), 23)
    for i, (start, slipped) in enumerate(STANDS):
        end = STANDS[i + 1][0] if i + 1 < len(STANDS) else BROKE
        turn = np.radians((start + end) / 2)
        far, angle = ring(x - slipped * np.cos(turn), y + slipped * np.sin(turn))
        angle = np.where(angle < -90, angle + 360, angle)
        back = OUTER + (0, 2, -1, 1, 3, 0, -2)[i]
        mine = (far >= INNER) & (far < back) & (angle <= start) & (angle > end)
        # degrees to rows and columns along the ring
        along = np.minimum(start - angle, angle - end) * np.pi / 180 * far
        light = 0.46 + 0.07 * (i % 3 - 1) + 0.12 * np.sin(turn) + 0.16 * grain
        light = np.where(back - far < 2.2, 0.62 + 0.24 * np.sin(turn), light)
        light = np.where(far - INNER < 3, 0.24, light)
        light = np.where((along < 0.8) | (far - INNER < 1), 0.06, light)
        out.light[mine] = np.clip(light, 0.05, 0.92)[mine]


def vault(out):
    y, x = np.mgrid[0:out.height, 0:out.width].astype(float)
    # what of the wall is over its back is in the light with it
    far, angle = ring(x, y)
    over = (far >= OUTER) & (far < OUTER + 10) & (angle > BROKE)
    out.light[over] *= 0.72
    mouth(out, x, y)
    voussoirs(out, x, y)

    left, row, right = SILL
    for i, (wide, deep, sunk) in enumerate(((23, 8, 1), (34, 11, 0), (22, 7, 1), (37, 10, 0))):
        last = min(right, left + wide)
        stone(out, (left, row + sunk, last, row + deep), 0.5 - 0.05 * (i % 2), 60 + i)
        out.light[row + sunk, left + 1:last - 1] = 0.84
        # the shade it throws thins out to both its ends
        for down in range(5):
            out.light[row + deep + down, left + 2 * down:last + 2 - down] *= 0.62 + 0.07 * down

        left = last

    # its left pier, and all there is of the right one
    stone(out, (MIDDLE[0] - OUTER, MIDDLE[1], MIDDLE[0] - INNER, row), 0.4, 71)
    for i, (first, top, last, foot, light) in enumerate(FELL):
        lay(out, tilted((first, top, last, foot), light, 11 + i), first - 4, top - 4)

    return out


def with_things(image):
    """What was left on the sill, before the shaft's light is on it."""
    for name, left in LEFT_BEHIND:
        thing = Image.open(home_of(BACKDROPS / f'dress/{name}.png')).convert('RGBA')
        # nothing burns here any more: its clay is as cold as the stones
        cold = Image.blend(thing.convert('RGB'), Image.new('RGB', thing.size, AIR), 0.62)
        thing = Image.merge('RGBA', (*cold.split(), thing.getchannel('A')))
        image.alpha_composite(thing, (left, SILL[1] + 1 - thing.height))

    return image
