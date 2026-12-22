"""The third vault of the first terrace, which has fallen open: its left haunch still springs from the
pier, broken off under the deck, and behind it, set back and cool, the far wall of the terrace's drain in
grey-buff stone, with the drain's mouth in it and a lamp somebody left. The fighters stand before that
wall, so it is the light thing there."""
import numpy as np
from PIL import Image

from pd_kit_masonry import courses
from pd_kit_matter import calmed, noise, paint, ramp, shaded
from pd_kit_terrace import BRICK, MOSS, PAVING
from pd_zone_terraces_dressing import band
from pd_zone_terraces_fallen import loose
from pd_zone_terraces_niche import plastered
from pd_zone_terraces_openings import arch_ring, broken, hung, vault
from pd_zone_terraces_wall import GROUND, Wall, shifted
from pd_zone_terraces_weather import paved, stains

DEEP = (34, 32, 32)
WARM = (240, 176, 104)
DRAIN = ramp('#34342f', '#54544a', '#716f60', '#8a8674', '#a09a84', '#b3ac94', '#c6bfa6')
STONES = dict(base=3.5, joint=0.5, joint_tone=1.5, round=0.2, own=0.34, rough=0.3, broad=0.45, edge=0.5, faint=0.4, patch=(40, 26))
TALLS = (9, 8, 8, 7)


def at(block):
    return block * 16 + 8


# the drain's mouth in the back wall, and the vault that stood before it, a twin of the two beside it
MOUTH = dict(middle=at(28) + 14, half=17, spring=15, crown=33)
VAULT = dict(middle=at(26) + 38, wide=60, spring=12, crown=41)


def drain_matter():
    field = courses((384, 128), TALLS, (17, 28), 31, start=8)
    tones = calmed(shaded(field, STONES))

    return dict(tile=paint(tones, DRAIN)[..., :3], stone=field['stone'], talls=TALLS, ramp=DRAIN)


def mouth(wall):
    """An arch of stone, and in it the plaster of the drain's own vault, with a lamp before it."""
    half, crown, spring = MOUTH['half'], MOUTH['crown'], MOUTH['spring']
    across, up = wall.x + 0.5 - MOUTH['middle'], GROUND - wall.row - 0.5

    def inside(by):
        return ((across / (half + by)) ** 2 + (np.maximum(up - spring, 0) / (crown - spring + by)) ** 2 < 1) & (up > 0)

    ring = inside(6) & ~inside(0)
    arch_ring(wall, ring & (up > spring), across, up - spring, (half + 3, crown - spring + 3), DRAIN)
    plastered(wall, inside)
    # what the lamp throws on the wall beside the mouth
    lamp = np.clip(1 - np.hypot(across + 10, (wall.row - GROUND + 11) * 1.05) / 34, 0, 1)
    wall.darken(~inside(0) & wall.solid & (wall.row < GROUND), np.floor(lamp * 4) / 4 * 0.42, WARM)

    return wall


# which stones of the mouth's ring have dropped out, as shares of its half circle from the right
DROPPED = (0.1, 0.37)


def bitten(wall):
    """The ring's right haunch has dropped out and taken the wall behind it along: from its crown down there is
    only the plaster's own broken edge, and the day."""
    half, crown, spring = MOUTH['half'], MOUTH['crown'], MOUTH['spring']
    across, up = wall.x + 0.5 - MOUTH['middle'], GROUND - wall.row - 0.5
    far = np.hypot(across / half, np.maximum(up - spring, 0) / (crown - spring))
    turn = np.arctan2((up - spring) / (crown - spring), across / half) / np.pi
    bite = (far > 1) & (turn > DROPPED[0]) & (turn < DROPPED[1]) & (up > spring)
    # what is left of the wall over the bite goes in steps, a course at a time
    over = (up >= spring + 4) & (across > 9 + (np.maximum(up - 38, 0) // 5) * 4)
    gone = wall.solid & (bite | over & (far > 1.3))
    wall.solid &= ~gone
    # the drain's lining where it broke: brick on end under the plaster, no two of one length
    ragged = 0.9 - 0.09 * np.random.default_rng(3).random(40)[np.clip(turn * 26, 0, 39).astype(int)]
    lining = wall.solid & (far > ragged) & (far <= 1.02) & (turn > DROPPED[0]) & (turn < DROPPED[1] + 0.03)
    wall.lay(lining, np.where(turn * 26 % 1 < 0.2, 0.8, 3.4 + 1.4 * (far > 0.97)), BRICK)
    wall.lay(wall.solid & shifted(gone, (-1, 0)), np.full(gone.shape, 0.6), DRAIN)
    wall.lay(wall.solid & shifted(gone, (1, 0)) & (far > 1), np.full(gone.shape, 5.6), DRAIN)

    return wall


def damp(wall):
    """Water has stood in it: dark and green at the foot, and runs of it down from the deck."""
    line = 7 + noise((192, 16), (11, 8), 4)[0][:wall.width] * 5
    up = GROUND - wall.row
    wet = (up < line[None]) & (up > 0)
    green = noise((192, 128), (6, 4), 9)[:wall.height, :wall.width] > 0.3
    wall.darken(wall.solid & wet, 0.28, (52, 52, 40))
    wall.lay(wall.solid & wet & green, 1.0 + (up > 5), MOSS)
    stains(wall, [(at(29) + 11, 44, 7, 34), (at(30) + 10, 40, 6, 22)])

    return wall


def tunnel():
    """The far wall: under the deck's shade at its top, light where the fighters stand."""
    wall = Wall(at(26) - 8, at(33), [(-99, 58)], foot=-24, seed=14, matter=drain_matter())
    bitten(damp(mouth(wall)))
    ragged = wall.x > at(30) + 10 - np.abs(wall.row - 158) * 0.4
    broken(wall, ragged & (wall.row < GROUND - 8), 0.45)
    wall.solid &= ~((wall.x > at(30) + 22) & (wall.row < GROUND))
    shade = np.clip(1 - (wall.row - 134) / 18, 0, 1) * 0.55 * (wall.row < GROUND)
    beside = np.clip(1 - (wall.x - at(26)) / 26, 0, 1) * 0.42 * (wall.row < GROUND)
    wall.darken(wall.solid, np.floor(np.maximum(shade, beside) * 8) / 8, DEEP)
    footing(wall)

    return wall.picture()


def footing(wall):
    """Under the floor it is the terrace's own brick again, a course of stone along its top."""
    brick = Wall(wall.left, wall.left + wall.width, [(-99, 58)], foot=-24, seed=14)
    low = wall.row >= GROUND
    wall.rgb[low], wall.solid[low] = brick.rgb[low], True
    band(wall, at(26) - 8, at(30) + 6, 3, 4)


# thin roots from under the deck, [offset, how long]: the longest hold the two bricks that have not fallen yet
ROOTLETS = ((431, 9), (437, 5), (449, 13), (456, 7), (463, 10), (468, 6), (474, 14), (479, 19), (483, 9), (486, 12))
# how far each course of the roof reaches, from the one under the paving down
REACH = (485, 480, 471, 463)
# bricks that hang on by a root: [offset, row, turned by]
HANGING = ((474, 144, 24), (480, 137, -14))


def brow():
    """In front of it, what is left of the vault and of the way over it: paving to the roof's torn end, brick from
    the pier to a third of the way over, its ring broken off at the end of a brick, and loose ends under it."""
    wall = Wall(at(25) + 4, at(30) + 2, [(-99, 64)], foot=0, seed=31)
    vault(wall, VAULT['middle'], VAULT['wide'], VAULT['spring'], VAULT['crown'])
    up, across = GROUND - wall.row, wall.x - at(26)
    wander = noise((128, 96), (12, 9), 27)[:wall.height, :wall.width]
    teeth = 47 + 9 * noise((96, 16), (9, 8), 12)[0][:wall.width][None]
    broken(wall, (across > 21 + (up - 30) * 0.55 + wander * 6) & (up < teeth), 0.5)
    wall.solid &= wall.row < GROUND
    fallen_ring(wall)
    hung(wall, (wall.x > at(26) + 24) & (wall.row > 129))
    torn_end(wall)
    stains(wall, [(at(25) + 8, 50, 9, 26)])
    paved(wall, moss=4)
    # the pier behind it is the terrace's own, and higher: this starts under its paving there
    wall.solid &= (wall.x >= at(26)) | (wall.row >= 126)
    # the fallen step at its foot, the way back up, stays in sight
    wall.solid &= ~((wall.x >= at(26) - 1) & (GROUND - wall.row <= 17))
    last_slab(wall)

    return dressed(wall)


def torn_end(wall):
    """Each course ends where its own brick broke, the lower the sooner."""
    course = np.clip(wall.course() - wall.course()[GROUND - 64 + 6 - wall.top, 0], 0, 3)
    wall.solid &= wall.x < np.array(REACH)[course]
    end = wall.solid & ~shifted(wall.solid, (0, -1))
    wall.darken(end & (wall.x > at(26) + 24), 0.6)


def last_slab(wall):
    """The last stone of the paving has lost its lower corner and hangs out over the hole."""
    under = wall.row - (GROUND - 64)
    wall.solid &= (under < 0) & (wall.x < 484) | (wall.x < 488 - np.maximum(under - 2, 0) * 1.6) | (under >= 7)
    torn = wall.solid & ~shifted(wall.solid, (0, -1)) & (under >= 0) & (under < 7) & (wall.x > 470)
    wall.lay(torn, 2.6 - under * 0.2, PAVING)


def fallen_ring(wall):
    """No crumb of ring hangs where the brick that bore it is gone."""
    loosened = wall.solid & (GROUND - wall.row < 44) & (wall.x > at(26) + 30)
    wall.solid &= ~loosened


def dressed(wall):
    """Its shade, two bricks that hang on, and rootlets from the deck, thin and each its own length."""
    under = wall.solid & ~shifted(wall.solid, (-1, 0)) & (wall.x > at(26))
    wall.darken(under, 0.6)
    roots = [(x, long, np.flatnonzero(wall.solid[:, x - wall.left]).max() + 1) for x, long in ROOTLETS]
    pixels = np.dstack([wall.rgb, wall.solid * 255.0])
    for x, row, turn in HANGING:
        loose(pixels, (x - wall.left, row - wall.top), (10, 5), turn, base=2.6)
    for x, long, top in roots:
        for step in range(long):
            row, sway = top + step, int(round(np.sin(step / 3 + x) * 0.8))
            if row < wall.height:
                pixels[row, x - wall.left + sway] = (*MOSS[3 - (step * 3 // long)], 255)

    pixels[pixels[..., 3] == 0] = 0

    return Image.fromarray(pixels.round().clip(0, 255).astype(np.uint8))


HOLLOW = {'tunnel': tunnel, 'tunnel-brow': brow}
