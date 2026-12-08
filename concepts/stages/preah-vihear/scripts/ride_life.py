"""The basket ride's cliff at the scale of every other layer, and the life it passes.

Each of the three cliff stretches is 384 x 440 at 0.3214: the painted plate gives the cliff's
ragged left edge and `pv-shaft-cliff-wall` fills from it to the screen's right edge; the middle
stretch is that wall alone with a ragged edge cut like the plates'. Each upper stretch fades in
over its lowest FADE rows, so no plate ends on a hard line. Owls, a honeycomb, a lit lamp niche
and a nest of swifts sit in the cliff; the hawk, the burst of swifts and the mist band are layers
of their own, passing at their own speeds.
"""
import numpy as np
from PIL import Image

from pv_cut import array, despeckled, fold, light_pieces, painting, picture, pure, resized, sheet_pieces, trimmed, unmixed
from ramps import rgb, toward_ramps

WIDE = 504 / 1568
WIDTH = 384
# the plate stands so its cliff edge meets the air where the earlier plates' did
PLATE_X = 56
FADE = 12
# the lowest rows of the low plate are trees: the dock's wall starts above them
DOCK_WALL_CROP = 70
# (piece of pv-cliff-dressing, width) for what lives in the cliff
MIST = (250, 236, 210)
# the Cliff Edge's slate, for the strata hung under its shelf
EDGE_STRATA = ['#141a2a', '#1c2333', '#2a3550', '#3d4e6e']
HONEYCOMB, OWL, LAMP, SWALLOWS = (3, 26), (5, 24), (10, 22), (2, 24)


def wall():
    return resized(painting('pv-shaft-cliff-wall').convert('RGBA'), WIDE)


def edge_of(plate):
    # the cliff's left edge in each row: its first painted column
    solid = np.asarray(plate)[..., 3] > 0

    return np.where(solid.any(axis=1), solid.argmax(axis=1), plate.width)


def walled(plate, edges, offset=PLATE_X):
    # the wall behind the plate from its cliff edge on, out to the screen's right edge
    # past the wall's own left edge it goes on mirrored, which joins it without a seam
    texture = np.asarray(wall())
    behind = np.concatenate([texture[:, ::-1], texture], axis=1)[:plate.height, -WIDTH:]
    out = behind.copy()
    columns = np.arange(WIDTH)[None, :]
    out[columns < (offset + edges[:, None] + 6)] = 0

    return Image.fromarray(out, 'RGBA')


def faded_right(plate, columns=24):
    values = array(plate)
    ramp = np.clip((plate.width - 1 - np.arange(plate.width)) / columns, 0, 1)
    values[..., 3] *= ramp[None, :]

    return picture(values)


def faded_bottom(image, rows=FADE):
    values = array(image)
    ramp = np.clip((image.height - 1 - np.arange(image.height)) / rows, 0, 1)
    values[..., 3] *= ramp[:, None]

    return picture(values)


def life(index_width, flip=False):
    index, width = index_width
    piece = sheet_pieces('pv-cliff-dressing')[index][1]
    piece = despeckled(trimmed(resized(piece, width / piece.width)), 4)

    return piece.transpose(Image.Transpose.FLIP_LEFT_RIGHT) if flip else piece


def plate(name, redder=0.0, dwellers=()):
    painted = despeckled(resized(unmixed(pure(painting(name))), WIDE), 12)
    if redder:
        values = array(painted)
        values[..., 1] *= 1 - redder
        painted = picture(values)
    edges = edge_of(painted)
    out = walled(painted, edges)
    out.alpha_composite(faded_right(painted), (PLATE_X, 0))
    for dweller, x, y in dwellers:
        out.alpha_composite(life(dweller), (x, y))

    return out


def middle(high_edges, dwellers=()):
    # the wall alone, its left edge the high plate's turned upside down, so it reads as more cliff
    edges = high_edges[::-1]
    out = walled(Image.new('RGBA', (1, len(edges))), edges)
    for dweller, x, y in dwellers:
        out.alpha_composite(life(dweller), (x, y))

    return out


def finished(image, fade=True):
    image = faded_bottom(image) if fade else image

    return toward_ramps(fold(image, 48), 0.2)


def cliff():
    low = plate('pv-shaft-cliff-low', dwellers=[(HONEYCOMB, 300, 210)])
    high_painted = despeckled(resized(unmixed(pure(painting('pv-shaft-cliff-high'))), WIDE), 12)
    high = plate('pv-shaft-cliff-high', redder=0.06, dwellers=[(SWALLOWS, 250, 300)])
    mid = middle(edge_of(high_painted), dwellers=[(OWL, 270, 90), (LAMP, 214, 300)])
    dock = low.crop((0, 0, low.width, low.height - DOCK_WALL_CROP))

    return {
        'shaft-cliff-mid': finished(mid),
        'shaft-cliff-high': finished(high),
        # its cut foot thins away, so where the ride carries it on there is no ruled join (R9)
        'dock-wall': finished(dock),
    }


def hawk():
    bird = sheet_pieces('pv-life-raptor')[0][1]

    return toward_ramps(fold(despeckled(trimmed(resized(bird, 30 / bird.width)), 4), 24), 0.1)


def swifts():
    # a burst of swifts out of their nest: small birds strewn up and away to the left
    sheet = sheet_pieces('pv-life-swifts')
    flock = Image.new('RGBA', (130, 80))
    for index, x, y, width in [(9, 76, 44, 13), (11, 56, 30, 12), (12, 94, 22, 13), (18, 34, 18, 12),
                               (19, 10, 4, 11), (10, 62, 6, 12), (13, 108, 56, 12)]:
        bird = trimmed(resized(sheet[index][1], width / sheet[index][1].width))
        flock.alpha_composite(bird, (x, y))

    return toward_ramps(fold(flock, 16), 0.1)


def mist():
    # the cloud bank as a veil with its own scalloped top, the same turned over for its bottom, and
    # its ends thinning away; its light is its cover, so the cliff shows through its thin parts
    bank = max(light_pieces('pv-fx-cloud-bank', WIDE), key=lambda piece: piece.width)
    top = resized(bank, size=(WIDTH, 60))
    # the bank's left third is cut flat in its painting: the right half's scallops, turned, stand there
    right = top.crop((WIDTH // 2, 0, WIDTH, 60))
    top.paste(right.transpose(Image.Transpose.FLIP_LEFT_RIGHT), (0, 0))
    values = array(top)
    shape = values[..., :3].max(axis=2) > 24
    values = np.concatenate([values, values[::-1]], axis=0)
    shape = np.concatenate([shape, shape[::-1]], axis=0)
    values[..., 3] = np.where(shape, 150, 0)
    # the bank's shaded underside, turned over, would meet itself as a dark seam: all of it pales
    values[..., :3] += (np.array(MIST) - values[..., :3]) * 0.85
    columns = np.arange(WIDTH)
    values[..., 3] *= np.clip(np.minimum(columns, WIDTH - 1 - columns) / 48, 0, 1)[None, :]

    return fold(picture(values), 24)


def ride_life():
    return {'ride-hawk': hawk(), 'ride-swifts': swifts(), 'ride-mist': mist()}


def quoined(values, depth=7, course=10):
    # a bastion's corners: long and short dressed blocks by turns down both edges, lit a step
    # above the wall, a dark joint under each
    out = values.copy()
    width = out.shape[1]
    for top in range(0, out.shape[0], course):
        reach = depth + (4 if (top // course) % 2 else 0)
        for columns in (slice(0, reach), slice(width - reach, width)):
            block = out[top:top + course, columns, :3]
            out[top:top + course, columns, :3] = block + (255 - block) * 0.22
        joint = min(top + course - 1, out.shape[0] - 1)
        out[joint, :reach, :3] *= 0.55
        out[joint, width - reach:, :3] *= 0.55

    return out


def bastion_picture():
    painted = np.asarray(resized(painting('pv-shaft-wall').convert('RGBA'), WIDE)).astype(float)

    return quoined(painted)


def temple_wall():
    # the bastion the scaffold climbs: the painted wall at its own width, quoined on both edges,
    # the same picture in the zone and on the ride; its middle stretch is it upside down, and the
    # upper ones fade in over their lowest rows
    wall = bastion_picture()
    low = picture(wall)

    return {
        'shaft-wall': finished(low, fade=False),
        'shaft-wall-mid': finished(picture(quoined(wall[::-1]))),
        'shaft-wall-high': finished(low),
    }


def sky_wisps(tint, rows, seed=3):
    # long wisps of cloud strewn across a sky's width, the cloud's light as its cover, leaning
    # toward the zone's light; a layer of its own that drifts right on the wind
    wisps = [piece for piece in light_pieces('pv-fx-cloud-wisps', WIDE * 0.5) if piece.width >= 4 * piece.height]
    rng = np.random.default_rng(seed)
    out = Image.new('RGBA', (504, 216))
    x = 10
    while True:
        wisp = wisps[int(rng.integers(len(wisps)))]
        if x + wisp.width > 500:
            break
        values = array(wisp.convert("RGBA"))
        values[..., 3] = np.clip(values[..., :3].max(axis=2) * 1.1, 0, 235)
        values[..., :3] = values[..., :3] * 0.3 + np.array(tint) * 0.7
        out.alpha_composite(picture(values), (x, int(rng.integers(*rows))))
        x += wisp.width // 2 + int(rng.integers(30, 80))

    return fold(out, 24)


def cloud_shadows(seed=21, tint=(138, 86, 52)):
    # three broad soft cloud shadows lying on the far ridge, darkening it about 12 % as they drift
    rng = np.random.default_rng(seed)
    out = np.zeros((216, 504, 4))
    out[..., :3] = tint
    ys, xs = np.indices((216, 504))
    for _ in range(3):
        cx, cy = rng.integers(60, 444), rng.integers(70, 150)
        rx, ry = rng.integers(60, 110), rng.integers(14, 26)
        share = np.clip(1.2 - np.sqrt(((xs - cx) / rx) ** 2 + ((ys - cy) / ry) ** 2), 0, 1)
        out[..., 3] = np.maximum(out[..., 3], share * 34)

    return picture(out)


def skies_alive():
    return {
        'cloud-shadows': cloud_shadows(),
        'wisps-foot': sky_wisps((255, 244, 228), (20, 80)),
        'wisps-ridge': sky_wisps((255, 196, 140), (14, 90), seed=5),
        'dress/scaffold-wall': scaffold_wall(),
        **skirts(),
    }


def scaffold_wall(haze=(244, 184, 120)):
    # the bastion behind the back terrace: its lowest 40 rows lean up to a quarter toward the warm
    # haze, the lean itself fading in over 16 rows, so the fighters at the scaffold's foot read
    # against it and no line shows where it starts
    wall = bastion_picture()
    rows = np.arange(wall.shape[0])[:, None]
    share = np.clip((rows - (wall.shape[0] - 40)) / 16, 0, 1) * 0.25
    wall[..., :3] += (np.array(haze) - wall[..., :3]) * share[..., None]

    return toward_ramps(fold(picture(wall), 48), 0.2)


def ragged_bottom(values, seed, depth=24):
    # the foot of a skirt is broken rock, not a line: each column stops at its own row
    rng = np.random.default_rng(seed)
    out = values.copy()
    height, width = out.shape[:2]
    stops = height - depth + np.cumsum(rng.integers(-3, 4, width)).clip(-depth, depth) // 2
    rows = np.arange(height)[:, None]
    out[rows >= np.clip(stops, height - depth, height)[None, :], 3] = 0

    return out


def torn_underside(width, height, seed=11):
    # the shelf's strata where the plinth overhangs the bastion: the edge kit's own deep cells,
    # thickest against the bastion and tapering to nothing on the left, a ragged foot with three
    # hanging teeth of different lengths, a dry root or two, and the sunset on its right-hand breaks
    import tiles
    atlas = np.asarray(tiles.kits()['pv-edge']).astype(float)
    rng = np.random.default_rng(seed)
    out = np.zeros((height, width, 4))
    for y in range(0, height, 16):
        for x in range(-(y // 16 % 2) * 8, width, 16):
            pick = int(rng.integers(0, 8))
            cell = atlas[32:48, 16 * pick:16 * pick + 16]
            left, right = max(x, 0), min(x + 16, width)
            out[y:y + 16, left:right] = cell[: height - y, left - x:right - x]
    columns = np.arange(width)
    depth = 4 + (height - 6) * (columns / width) ** 1.3 + np.cumsum(rng.integers(-2, 3, width)).clip(-4, 4)
    for tooth, length in ((32, 10), (74, 18), (108, 12)):
        depth[tooth:tooth + 5] += length
    rows = np.arange(height)[:, None]
    out[rows >= depth[None, :]] = 0
    for root_x in (52, 96):
        for y in range(int(depth[root_x]), min(height, int(depth[root_x]) + 9)):
            out[y, root_x + (y % 3 == 0)] = (*rgb('#5a3a26'), 255)
    edge = (out[..., 3] > 0) & ~(np.roll(out[..., 3] > 0, -1, axis=1))
    out[edge, :3] = out[edge, :3] * 0.5 + np.array(rgb('#f2843c')) * 0.5

    return out


def skirts():
    # art hung below an arriving zone's screen, seen only on the ride: the cliff's own rock under
    # the Gate Stairs' rim, all the way across, and under the Cliff Edge's shelf its slate strata
    # with the bastion's head in them, so neither zone ends on a straight line
    # under the rim, the high cliff's own head: the same picture the shaft ends on, so the rim
    # and the ride's last stretch of cliff are one rock
    rock = array(cliff()['shaft-cliff-high'])[:150]
    rim = ragged_bottom(rock, 3)
    head = bastion_picture()[:90]
    shelf = np.zeros((90, WIDTH, 4))
    shelf[:, 140:] = head[:, :WIDTH - 140]
    shelf[:, :140] = torn_underside(140, 90)

    # where the terraces' masonry meets the rim's rock, the rock rises over the foot of the courses
    # in a ragged line, so stone grows out of rock instead of being ruled onto it
    rise = rock[40:80, 232:].copy()
    rise[..., 3] = 255
    # high in two or three places, low between, never a ruled top
    columns = np.arange(rise.shape[1])
    tops = 14 + 10 * np.cos(columns / 22.0) + np.cumsum(np.random.default_rng(13).integers(-2, 3, rise.shape[1])).clip(-4, 4)
    rise[np.arange(40)[:, None] < tops[None, :]] = 0

    return {
        'dress/rim-skirt': finished(picture(rim), fade=False),
        'dress/shelf-skirt': finished(picture(shelf), fade=False),
        'dress/rim-rock-rise': finished(picture(rise), fade=False),
    }
