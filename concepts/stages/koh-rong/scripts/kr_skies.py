"""The Koh Rong sky plates and the far strips that stand on their sea (prompts.md, "Whole road" and
each zone's far layer). A 21:9 painting scaled 0.3214 is 504 x 216 w; a far strip keeps its own
painted sea where the plate's horizon meets it, and fades at both ends into the plate.
"""
import numpy as np
from PIL import Image

from kr_cut import AIR, WIDE, array, fold, hazed, keyed, painting, picture, scaled, trimmed

# the moon of kr-sky-moon wears a thin ring like a planet's: its pixels outside the disc go
MOON = (576, 121, 63)


def ringless(image):
    values = array(image)
    x0, y0, radius = MOON
    ys, xs = np.mgrid[0:values.shape[0], 0:values.shape[1]]
    outside = ((xs - x0) ** 2 + (ys - y0) ** 2) > radius ** 2
    near = (abs(xs - x0) < 150) & (abs(ys - y0) < 60)
    bright = values[..., :3].mean(axis=2) > 120
    ring = outside & near & bright
    for y, x in zip(*np.nonzero(ring)):
        values[y, x, :3] = values[max(0, y - 14), x, :3]

    return picture(values.astype(np.uint8) if values.dtype != np.uint8 else values)


def plate(image):
    return fold(scaled(image, WIDE).convert('RGBA'), 48).convert('RGB')


def deep_lagoon(image, colour=(38, 119, 142), rows=(128, 152)):
    # the plate's pale shallows deepened toward the village far strip's own sea, so where that
    # strip does not yet reach (the village's first screen) no pale band stands on the sea (round 3,
    # row 9)
    values = np.asarray(image.convert('RGB')).astype(float)
    ramp = np.clip((np.arange(values.shape[0]) - rows[0]) / (rows[1] - rows[0]), 0, 1)[:, None, None] * 0.85
    values = values * (1 - ramp) + np.array(colour) * ramp

    return Image.fromarray(np.clip(values, 0, 255).astype(np.uint8))


COVE_SKY = (24, 90, 116)


def plain_corner(image, width=31, rows=19, seed=13):
    # the cliff's leaf tips stood in the plate's top left rows, and turned over above it they hung
    # as a dark scrap in the lamp lift's sky under the grotto's lip (round 8, row 1): plain sky
    # there, the foliage's top ragged a few rows under it
    values = array(image.convert('RGBA'))
    rng = np.random.default_rng(seed)
    tops = rows + np.convolve(rng.integers(0, 6, width), np.ones(3) / 3, mode='same').astype(int)
    for x in range(width):
        values[:tops[x], x, :3] = COVE_SKY
    # and past it the crown's top slopes up to row 4, so its first rows stay plain sky too (round 9)
    for x in range(width, width + rows - 4):
        values[:rows - (x - width) - 1, x, :3] = COVE_SKY

    return picture(values).convert('RGB')


def skies():
    return {
        'back-dusk': plate(painting('kr-sky-dusk')),
        'back-bluehour': deep_lagoon(plate(painting('kr-sky-bluehour'))),
        'back-moon': plate(ringless(painting('kr-sky-moon').convert('RGBA'))),
        'back-cove': plain_corner(plate(painting('kr-sky-cove'))),
    }


def feathered(image, width=16, left=None, right=None):
    # each end fades out over its own width (0: a hard end that runs on under what stands there)
    values = array(image)
    xs = np.arange(values.shape[1])
    left = width if left is None else left
    right = width if right is None else right
    ramp_left = np.clip(xs / left, 0, 1) if left else np.ones(len(xs))
    ramp_right = np.clip((values.shape[1] - 1 - xs) / right, 0, 1) if right else np.ones(len(xs))
    values[..., 3] *= np.minimum(ramp_left, ramp_right)[None, :]

    return picture(values)


def own_haze(image, amount, colour, from_row=60, to_row=190):
    values = array(hazed(image, amount, colour, ground=0.0, from_row=from_row, to_row=to_row))
    values[np.asarray(image)[..., 3] == 0] = 0

    return picture(values)


def cleared(image, test):
    values = array(image)
    rows, cols = np.mgrid[0:values.shape[0], 0:values.shape[1]]
    values[test(values, rows, cols)] = 0

    return picture(values)


SUNSET_RIM = (255, 186, 112)


def sun_right(piece):
    # the headland was brightest on its left face with the sky's glow on the right (round 8, row 8):
    # its light falls off toward the left and its right edges catch the low sun
    values = array(piece)
    across = np.arange(values.shape[1]) / max(1, values.shape[1] - 1)
    values[..., :3] *= (0.62 + 0.5 * across)[None, :, None]
    solid = values[..., 3] > 0
    for shift in (1, 2):
        edge = solid & ~np.pad(solid, ((0, 0), (0, shift)))[:, shift:]
        values[edge, :3] += (np.array(SUNSET_RIM) - values[edge, :3]) * (0.55 if shift == 1 else 0.25)

    return picture(np.clip(values, 0, 255))


def beach_far():
    # the pink haze bands Krea laid along the sea at the right end go; the plate has the sea
    image = keyed('kr-beach-far')
    image = cleared(image, lambda v, y, x: (v[..., 0] > 190) & (v[..., 2] > v[..., 1] - 10) & (x > 1150))
    image = cleared(image, lambda v, y, x: y > 590)
    # only the headland and its unlit lighthouse, at the right: the open sea and the sun on its
    # edge stay in view on the left, and the sun goes down behind the headland as the beach ends
    values = array(image)
    # cut along a ragged slope that falls toward the sea, never along an upright line
    rng = np.random.default_rng(4)
    ys = np.arange(values.shape[0])
    edge = HEADLAND - 80 + np.clip(590 - ys, 0, None) * 0.45 + np.convolve(rng.integers(-14, 15, len(ys)), np.ones(9) / 9, mode='same')
    values[np.arange(values.shape[1])[None, :] < edge[:, None], 3] = 0
    headland = trimmed(picture(values))
    # smaller, so its painted blocks come down to the game's pixel (round 5, rows 1 and 2), and
    # wholly opaque: nothing of the far island or the horizon shows through its foot
    small = sun_right(crisp(headland, WIDE * HEADLAND_SCALE))
    out = Image.new('RGBA', (round(image.width * WIDE), round(image.height * WIDE)))
    out.alpha_composite(small, (out.width - small.width, round(590 * WIDE) - small.height))

    return out


HEADLAND = 860
HEADLAND_SCALE = 0.6


def pier_far():
    # the plate has the moon: the strip's own goes
    image = keyed('kr-pier-far')
    image = cleared(image, lambda v, y, x: (y < 175) & (x > 1330) & (v[..., :3].mean(axis=2) > 150))
    # the islets left of the headland sat above the strip's own horizon: they go, but the headland
    # stays whole with its own rounded cliff and its lighthouse (round 3: its straight cut showed
    # as a wedge over the Hill's cloud, and the beam turned with no tower)
    image = cleared(image, lambda v, y, x: (y < 352) & (x < 985))

    return crisp(image, WIDE)


def crisp(image, scale, hard=True):
    # painted pixels three wide brought down to one each without the blur of a smooth resize
    from PIL import ImageFilter

    size = (round(image.width * scale), round(image.height * scale))
    small = image.resize(size, Image.Resampling.BOX)
    values = array(small)
    sharp = array(small.convert('RGB').filter(ImageFilter.UnsharpMask(radius=1, percent=70, threshold=2)).convert('RGBA'))
    values[..., :3] = sharp[..., :3]
    if hard:
        values[..., 3] = np.where(values[..., 3] > 110, 255, 0)

    return picture(values)


def rimmed(image, seed=3):
    # the cloud bank over the hill's far ridge: its staircase top smoothed into soft billows, a
    # moonlit rim along it and a shade under the rim, so it has form and not one flat tone
    values = array(image)
    height, width = values.shape[:2]
    solid = values[..., 3] > 0
    top = np.where(solid.any(axis=0), solid.argmax(axis=0), height)
    smooth = np.convolve(np.pad(top, 7, mode='edge'), np.ones(15) / 15, mode='valid')
    rng = np.random.default_rng(seed)
    billow = 2.2 * np.sin(np.arange(width) / 7 + rng.uniform(0, 6)) + 1.2 * np.sin(np.arange(width) / 3.1)
    edge = np.round(smooth + billow).astype(int)
    for x in range(width):
        if top[x] >= height:
            continue

        values[:edge[x], x, 3] = 0
        below = values[edge[x]:edge[x] + 12, x]
        for i in range(len(below)):
            if i < 2:
                below[i, :3] += (np.array([214, 236, 232]) - below[i, :3]) * (0.55 if i == 0 else 0.3)
            elif 4 <= i < 11:
                below[i, :3] *= 0.9

    return picture(values)


def two_toned(image):
    # the headland in the low sun: its left sides a tone deeper, a warm rim down its right edges
    values = array(image)
    solid = values[..., 3] > 0
    right_open = solid & ~np.pad(solid, ((0, 0), (0, 3)))[:, 3:]
    shade = solid & ~right_open
    lum = values[..., :3].mean(axis=2)
    deep = shade & (lum < np.percentile(lum[solid], 45))
    values[deep, :3] *= np.array([0.78, 0.72, 0.8])
    values[right_open, :3] += (np.array([255, 214, 150]) - values[right_open, :3]) * 0.55

    return picture(values)


def lifted(image, floor):
    # the night foreground came near black: every channel is raised to at least `floor` of the air
    values = array(image)
    solid = values[..., 3] > 0
    values[solid, :3] = floor + values[solid, :3] * (1 - floor / 255)

    return picture(values)


def fars():
    import kr_bay

    beach = two_toned(own_haze(beach_far(), 0.3, AIR['beach']))
    village = own_haze(scaled(keyed('kr-village-far'), WIDE), 0.3, AIR['village'])
    # its far boats at the game's own pixel (kr_bay.py, round 7, row 11)
    pier = own_haze(kr_bay.fine_far_boats(pier_far()), 0.25, AIR['pier'])
    hill = rimmed(own_haze(lifted(scaled(keyed('kr-hill-far'), WIDE), np.array([18, 44, 50])), 0.3, AIR['hill']))

    # the pier's far band fades out slowly at its left end (behind the village's last stilt house)
    # and runs hard to its right end, under the hoist's cliff (round 6, rows 4 and 7)
    out = {name: fold(feathered(image), 48) for name, image in
           {'beach-far': beach, 'village-far': village, 'hill-far': hill}.items()}
    out['pier-far'] = fold(feathered(pier, left=64, right=0), 48)

    return out
