"""The line the far bank meets the moat on: low spits of meadow that come out into the water, and between two
of them an inlet the mist lies in, a canoe tied at its mouth and a pair of oxen on the next spit."""
import numpy as np

from bm_inks import BAMBOO, EARTH, OLD_TIMBER, in_light
from bm_kit_matter import noise
from bm_scene_crossing_life import grid
from bm_scene_crossing_parts import RAMPS, SHORE, WATERS, aired, clear, lay, picture

AIR = np.array((207, 224, 189), float)
# (middle, half its length, how far it comes out into the water, or, less than nothing, how far that runs in)
OUTLINE = ((16, 24, 3), (112, 52, 6), (206, 18, 2), (334, 36, 6), (398, 30, -5), (468, 42, 7), (548, 26, 2), (630, 48, 6), (742, 38, 4))
# the sky on the still water of the inlet: where mist lies over it, and clear of that
STILL = np.array(((203, 226, 205), (150, 198, 189)), float)
# where the canoe is tied and the oxen graze: their middle and the row their foot is on
CANOE, OXEN = (404, 141), ((470, 141), (483, 143))
CANOE_ROWS = (
    '..................b...', '..................b...', '..................b...', 'tt................b.tt', 'Tttt.....TTT....tttttT',
    '.TTttttttttttttttttTT.', '..kTTTTTTTTTTTTTTTTk..', '....kkkkkkkkkkkkkk....')
# each stands with its head down in the grass, then up, looking about
OX_ROWS = (
    ('.............', '...oooooo....', '..oOOOOOOoo..', '..oOOOOOOOoo.', '..kOOOOOOk.oo', '..k.kk..kk..o', '..k.k...k.k..', '..k.k...k.k..'),
    ('............o', '...oooooo.ooo', '..oOOOOOOooO.', '..oOOOOOOOk..', '..kOOOOOOk...', '..k.kk..kk...', '..k.k...k.k..', '..k.k...k.k..'),
)


def hazy(colour, x, more=0.0):
    return colour + (AIR - colour) * (np.interp(x, (0, 300, 560), (0.42, 0.22, 0.06)) + more)


def edge(wide):
    """The first row of the water at every column: it goes out and in by whole rows, a few columns at a time."""
    x = np.arange(wide)
    rows = np.full(wide, SHORE + 1.0)
    for middle, half, out in OUTLINE:
        rows += out * np.clip(1 - ((x - middle) / half) ** 2, 0, 1) ** 0.7

    rows += noise((wide, 2), (13, 2), 9)[0] * 0.45

    return np.floor(rows + 0.5).astype(int)


def inlet(pixels, foot):
    """Where the water runs in behind the bank's line it lies still and takes the sky's light, in level
    streaks out past its mouth, a little of the green on its far side broken on it."""
    leaf, wide = RAMPS['leaf'], len(foot)
    streaks = noise((wide, 12), (19, 1.4), 21)
    for x in np.flatnonzero(foot < SHORE):
        out = SHORE + 3 + round(streaks[0, x] * 2)
        for row in range(foot[x], out):
            down = row - foot[x]
            green = down < 3 and (x * 5 + row * 11) % 13 < 6 - down * 2
            light = STILL[0 if streaks[down, x] > 0.05 else 1]
            pixels[row, x] = (*np.round(hazy(leaf[3], x) if green else light).astype(np.uint8), 255)


def meadow(pixels, seed=4):
    """The bank itself: grass in tufts, long and short, level lights on the flat of a spit, the wet earth
    under all of it bare for a few steps where cattle come down to drink."""
    wide = pixels.shape[1]
    foot, random = edge(wide), np.random.default_rng(seed)
    inlet(pixels, foot)
    leaf, earth = RAMPS['moss'], in_light(EARTH, 'moat')
    tufts = noise((wide, 2), (9, 2), seed)[0] * 1.5 + noise((wide, 2), (4, 2), seed + 1)[0] * 0.9
    lights, bare = noise((wide, 16), (17, 1.3), seed + 2), noise((wide, 2), (22, 2), seed + 3)[0] > 0.42
    # the ground lies higher here and lower there under the wood
    humps = np.round(np.clip(noise((wide, 2), (36, 2), seed + 6)[0] * 3.4 + 0.6, 0, 3)).astype(int)
    for x in range(wide):
        back = min(foot[x], SHORE + 1) - 2 - humps[x]
        blade = max(0, round(tufts[x] + random.uniform(0, 0.9)))
        for row in range(back - blade, foot[x]):
            step = 5 if row <= back - blade + (blade > 1) else 4
            if row > back:
                light = lights[(row - back) % 16, x] + (0.2 if row <= back + 1 else -0.12)
                step = 5 if light > 0.2 else 4 if light > -0.22 else 3

            colour = leaf[step]
            if row == foot[x] - 1:
                colour = earth[4] if bare[x] else leaf[2]

            pixels[row, x] = (*hazy(colour, x, 0.13).round().astype(np.uint8), 255)

    return foot


def shone(pixels, foot, seed=2):
    """The bright line where the water meets the bank, broken now and then, and the bank's own dark under it."""
    random = np.random.default_rng(seed)
    for x, row in enumerate(foot):
        pixels[row, x] = (*WATERS[6 if random.uniform() < 0.8 else 4], 255)
        if (x + row) % 11 < 7:
            pixels[row + 1, x] = (*np.round(hazy(RAMPS['leaf'][2], x) * 0.6 + WATERS[3] * 0.4).astype(np.uint8), 255)


def canoe():
    wood = in_light(OLD_TIMBER, 'moat')

    return aired(grid(CANOE_ROWS, dict(t=wood[5], T=wood[2], k=wood[0], b=in_light(BAMBOO, 'moat')[2])), 0.1)


def ox(mood, pale):
    hide = RAMPS['stone'][[3, 6, 7]] if pale else in_light(EARTH, 'moat')[[2, 4, 5]]

    return aired(grid(OX_ROWS[mood], dict(zip('kOo', hide))), 0.1)


def alive(wide, beat):
    """The canoe on its rope and the oxen, as they are at each of the shore's four pictures."""
    out = clear(wide)
    x, row = CANOE
    lay(out, canoe(), x - 11, row + (beat in (1, 2)))
    for number, ((x, row), moods) in enumerate(zip(OXEN, ((0, 0, 1, 0), (1, 0, 0, 0)))):
        lay(out, ox(moods[beat], number == 0), x - 6, row, flip=number == 0)

    return out


def solid_rows(foot, tall):
    """True where there is bank, or anything over it."""
    return np.arange(tall)[:, None] < foot[None]


def onto_bank(image, foot):
    """`image` without what of it would stand in the water of the inlet."""
    pixels = np.asarray(image)

    return picture(pixels[..., :3].astype(float), (pixels[..., 3] > 0) & solid_rows(foot, image.height))
