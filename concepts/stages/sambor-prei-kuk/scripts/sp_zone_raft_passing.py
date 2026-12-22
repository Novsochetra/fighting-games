"""What the rafts of the Old Moat pass, cleaned of the painting's pink ground and all in the one sun: the post is old
grey timber, the snag has no mauve left on its edges. Called by sp_rides.py (`passing`).
"""
import numpy as np
from scipy import ndimage

from sp_layers_west_kit import image, rgba
from sp_zone_raft_sun import OLD_POST, SNAG, grain, sunlit


# the knot hole and the rope let down from it, on the post's own pixels: middle, half width
HOLE, ROPE_TONES = (12, 12, 5.4), [(58, 52, 50), (120, 100, 74), (182, 152, 108), (224, 198, 146)]
# the row its end comes apart on
FRAYED = 53
# the lip the bark has grown round it, dark to light, and where that is broken: (its middle, half of it) in turns from the right, down
LIP, BROKEN = [(40, 40, 42), (84, 72, 58), (130, 110, 82), (178, 152, 112)], [(-0.55, 0.42), (2.75, 0.3)]


def knotted(values):
    # a branch rotted out of it: the lip catches the sun at the upper left, thick here and thin there, and lies in its own shade under it
    middle_x, middle_y, half = HOLE
    ys, xs = np.mgrid[0:values.shape[0], 0:values.shape[1]]
    solid = values[..., 3] > 0

    turn = np.arctan2(ys - middle_y, xs - middle_x)
    whole = np.all([np.abs(np.angle(np.exp(1j * (turn - at)))) > wide for at, wide in BROKEN], axis=0)
    uneven = 0.35 * np.sin(turn * 3 + 1.2) + 0.2 * np.sin(turn * 7)
    for down, thick in ((1.6, 1.3), (0, 1.25)):
        far = np.hypot(xs - middle_x - down * 0.5, ys - middle_y - down)
        toward = (-(xs - middle_x) - (ys - middle_y)) / (half * 1.42)
        on = solid & (np.abs(far - half) < (thick + (0 if down else uneven)) * 0.62) & (whole | (down > 0))
        tones = np.array(LIP, float)[np.clip(np.rint(1.5 + toward * 1.7 + uneven), 1, 3).astype(int)]
        values[on, :3] = LIP[0] if down else tones[on]

    return values


def roped(values, light):
    # the rope from the hole, twisted, and its frayed end hanging clear of the wood
    solid = values[..., 3] > 0
    for y in range(int(HOLE[1] + HOLE[2]) + 1, FRAYED):
        for dx, tone in ((0, 3 if y % 3 else 2), (1, 1 if y % 3 else 2), (2, 0)):
            x = 11 + dx - (y > 30) - (y > 46)
            if solid[y, x]:
                values[y, x, :3] = ROPE_TONES[tone]

    rows, columns = np.ogrid[: values.shape[0], : values.shape[1]]
    frayed = solid & (columns < 13) & (rows >= FRAYED)
    ranks = np.digitize(light, (60, 96, 140))
    values[frayed, :3] = np.array(ROPE_TONES, float)[ranks][frayed]

    return values


def weathered(post_picture):
    # the passing post: old grey-brown timber in the sun, darker where the water keeps it wet
    light = rgba(post_picture)[..., :3] @ (0.3, 0.59, 0.11)
    values = rgba(sunlit(post_picture, OLD_POST, bite=0.8, wet=22, bark=1, seed=3))

    return image(roped(knotted(values), light))


# the nest in the snag's fork: the row of its middle and half its size, and its straw from the shade under it to the sun
NEST, STRAW = (50, 24, 15), [(44, 48, 52), (84, 70, 54), (128, 102, 68), (178, 144, 92), (222, 190, 128), (242, 220, 166)]


def sunned(snag, middle_x=30, turned_round=False):
    # the dead tree and its nest (`middle_x` its column) under the sun that lights the brick beside them
    values = rgba(snag)
    ys, xs = np.mgrid[0:values.shape[0], 0:values.shape[1]]
    middle_y, wide, tall = NEST
    red, blue = values[..., 0], values[..., 2]
    within = ((xs - middle_x) / wide) ** 2 + ((ys - middle_y) / tall) ** 2 < 1
    straw = within & (values[..., 3] > 0) & ((red > blue + 14) | (ys < middle_y + 6))

    # the boughs it lies between come down behind it
    straw &= (ys >= middle_y - 7) | (np.abs(xs - middle_x + (-3 if turned_round else 3)) < 7)
    done = rgba(sunlit(snag, SNAG, where=~straw, bark=0.8, seed=5))
    under = ~straw & (values[..., 3] > 0) & (np.abs(ys - middle_y - 14) < 5 + (xs % 3)) & (np.abs(xs - middle_x) < 12)
    done[under, :3] = done[under, :3] * 0.55 + np.array(SNAG[0]) * 0.45

    across = (xs - middle_x) / wide + (ys - middle_y) / tall
    tone = 2.7 - across * 1.5 + grain(values, values[..., 3] > 0, 1.6) * 1.5
    done[straw, :3] = np.array(STRAW, float)[np.clip(np.rint(tone), 0, 5).astype(int)][straw]

    return image(done)


# what the painting's pink ground left on the snag goes to its own wood, dark to light
WOOD_CLEAN = np.array([(37, 57, 75), (58, 62, 62), (84, 74, 62), (118, 100, 78), (148, 124, 96)], float)
STEPS = (62, 92, 128, 172)


def loose(values, least=80):
    # crumbs of its neighbours on the painting's sheet, lying beside a piece
    labels, _ = ndimage.label(values[..., 3] > 0, np.ones((3, 3)))

    return np.bincount(labels.ravel())[labels] < least


def unblushed(picture):
    # no mauve or rose on an edge
    values = rgba(picture)
    values[loose(values)] = 0
    red, green, blue = (values[..., i] for i in range(3))
    stained = (values[..., 3] > 0) & (((red > green + 2) & (blue > green - 14)) | (blue > green + 14))
    light = values[..., :3] @ (0.3, 0.59, 0.11)
    values[stained, :3] = WOOD_CLEAN[np.digitize(light[stained], STEPS)]
    done = image(values)

    return done.crop(done.getbbox())


def in_the_sun(name, picture):
    """each piece as it is seen from the rafts, the sun over its upper left"""

    return weathered(picture) if name == 'post' else sunned(unblushed(picture))
