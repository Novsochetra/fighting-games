"""The raiders' dugout by the ferry's stage (`fx/moat-dugout-0..3`): short enough to be seen whole beside the gong,
riding low with a roped stone in it. It lies in the shade of the stage, so the sunlit boards over it stay the brighter
thing; it rocks a pixel, and the moat holds its side in pieces."""
import numpy as np
from PIL import Image

from bm_art import onto
from bm_inks import SHARED, in_light, inks
from bm_kit_matter import noise
from bm_save import BACKDROPS, home_of
from bm_sets_cut import in_zone
from bm_sets_dugout import dugout as as_cut

FRAMES = 4
WIDE, TALL = 76, 46
# the row its water lies on, and the rows of the painted hull, its pole and its own water left out
LINE, HULL = 34, (24, 46)
# the columns of its straight side that are left out
SHORTER = (14, 38)
RIDES = (0, 1, 1, 0)
WATER = np.array([52, 116, 128])
FOAM, GLINT = (251, 233, 164), (197, 222, 190)
INKS = inks('new_timber', 'krama', 'rope', 'stone', 'odd_stone', 'moss', 'bamboo', zone='moat')


def hull():
    boat = in_zone(as_cut(), 'moat').crop((0, HULL[0], 92, HULL[1] - 3))
    pixels = np.asarray(boat).copy()
    # the stump of the pole over the gunwale
    pixels[:10, 11:18] = 0

    short = np.asarray(onto(Image.fromarray(pixels), INKS)).copy()

    return Image.fromarray(shaded(np.delete(short, slice(*SHORTER), 1)))


def shaded(pixels):
    """Its boards a step down their own ramp."""
    boards = in_light(SHARED['new_timber'], 'moat')
    away = np.abs(pixels[..., None, :3].astype(int) - boards[None, None]).sum(-1)
    wood = (pixels[..., 3] > 0) & (away.min(-1) == 0)
    step = away.argmin(-1)[wood]
    pixels[wood, :3] = boards[np.where(step > 1, step - 1, step)]

    return pixels


def cargo():
    """One roped stone, low behind the gunwale."""
    return Image.open(home_of(BACKDROPS / 'dress/moat-carvings.png')).convert('RGBA').crop((0, 11, 20, 27))


def reflected(boat, frame):
    """Its side upside down, squashed, in dashes the ripple moves."""
    pixels = np.asarray(boat)
    grain = noise((WIDE, 64), (9, 1.5), 12)
    out = np.zeros((TALL - LINE, WIDE, 4), np.uint8)
    for row in range(TALL - LINE):
        source = pixels[LINE - 1 - min(LINE - 1, row * 2)]
        push = round(np.sin(row * 1.7 + frame * np.pi / 2) * (0.6 + row * 0.16))
        line = np.roll(source, push, 0)
        on = (line[:, 3] > 0) & (grain[(row * 2 + frame) % 64] > -0.5 + row * 0.07)
        out[row, on, :3] = (line[on][:, :3] * 0.5 + WATER * 0.5).astype(np.uint8)
        out[row, on, 3] = 255

    return out


def dugout(frame):
    boat = Image.new('RGBA', (WIDE, TALL))
    ride = RIDES[frame]
    boat.alpha_composite(cargo(), (13, LINE - 20 + ride))
    side = hull()
    boat.alpha_composite(side, (4, LINE - side.height + 1 + ride))

    pixels = np.asarray(boat).copy()
    foot = pixels[LINE, :, 3] > 0
    pixels[LINE:] = reflected(boat, frame)

    columns = np.flatnonzero(foot)
    lap = noise((WIDE, 16), (7, 4), 31)[(frame * 4) % 16]
    for x in range(columns[0] - 3, columns[-1] + 4):
        if lap[x] > -0.25:
            pixels[LINE, x] = (*(FOAM if lap[x] > 0.2 else GLINT), 255)

    return Image.fromarray(pixels)
