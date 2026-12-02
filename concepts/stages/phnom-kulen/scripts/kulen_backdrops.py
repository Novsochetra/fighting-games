"""The Phnom Kulen backdrop: the dawn plate, the trail ground and each zone's near and front layer.

Boxes are in the paintings' own pixels. Near layers stand their pieces on row 189 (the road is row
184) and are hazed toward the dawn air, more from row 100 down, so the near-black hero reads in
front of them. Front layers are low silhouettes standing on the layer's last row: their feet are
cut by the painting's bottom edge and run on below the screen, so the game draws them `offsetY`
rows lower still.
"""
import numpy as np
from PIL import Image
from scipy import ndimage

from kulen_cut import (
    array, best_period, cut, dissolved_ends, unmixed, without_edge_specks, fold, hazed, keyed_band, lit, mirrored_end, picture, resized,
    strip, tapered, trimmed,
)

BASE = 189
FRONT_BASE = 215
# the trail's canopy runs off the layer's top: it is laid this many rows lower and drawn as many
# higher (offsetY), so a screen shake never shows the sky over it
TRAIL_LIFT = 8
# a near layer's ends thin out over this many columns
NEAR_END = 40
# the trail ground: a close-up cross-section 1368 x 768, cut to 72 rows; its deep earth repeats the
# band of red laterite and stones under raised ground
GROUND_SCALE = 0.166
GROUND_ROWS = 434
DEEP_FROM = 32
DEEP_BAND = 36
# front pieces are a little darker and cooler than the fight, silhouettes with their gold rim
SHADE = (0.78, 0.8, 0.86)
# the first row of the falls' lip and the rock beside it in climb-back scaled to 307 x 547
CLIMB_LIP = 42
# the dark of the trail soil under the grass blades
SOIL_DARK = (58, 42, 34)
# the river's carved bank: the band of k2-river-mid kept
RIVER_BOX = (0, 120, 1568, 645)
# the round left end of the god's boulder: its centre and radii
RIVER_GOD = (382, 332, 76, 112)
# the lotus boulder's centre and radii
RIVER_LOTUS = (1237, 400, 106, 114)


def back(painting):
    # round 1's plate without its near tree (columns 1236 on) and its near-black foot (rows 460
    # on), the lower rows lifted toward the air so they read as far jungle behind the zone layers
    band = painting.crop((0, 0, 1236, 460)).resize((580, 216), Image.Resampling.LANCZOS).convert('RGBA')

    return fold(hazed(band, 0.0, ground=0.3, from_row=110, to_row=216), 48).convert('RGB')


def ground(painting):
    # the painting has no pink: above the grass on its top edge is a flat dark grey, made clear
    values = array(painting.crop((0, 0, painting.width, GROUND_ROWS)))
    red, green, blue = values[..., 0], values[..., 1], values[..., 2]
    rows = np.arange(values.shape[0])[:, None]
    air = (rows < 24) & (green - blue < 12) & (values.mean(axis=2) < 80)
    alpha = np.where(air, 0, 255)
    small = resized(picture(np.dstack([values, alpha])), GROUND_SCALE)

    left, right = best_period(small, range(1, 60), range(130, small.width), 128)
    tile = fold(small.crop((left, 0, right, small.height)), 32)
    last = np.asarray(tile)[-1]
    plain = max(map(tuple, last), key=lambda colour: (last == colour).all(axis=1).sum())
    tile.paste(Image.new('RGBA', (tile.width, 1), plain), (0, tile.height - 1))
    alpha = np.asarray(tile.getchannel('A'))
    top = next(y for y in range(tile.height) if alpha[y].all())

    return tile, top


def tree_band(painting):
    # five huge trunks over ferns; the canopy and the ferns run across, so the band is cut between
    # the two gaps whose columns match best and laid twice: it tiles with no tree sliced
    band = keyed_band(painting, (0, 0, 1568, 600), 0.32)
    left, right = best_period(band, range(78, 125), range(390, 445), 280)

    return band.crop((left, 0, right, band.height))


def trail_near(painting):
    # three spans of the tree band, so its ends stay out of the trail's lock screens and the
    # river's (it drifts at 0.6); the props stand clear of the ends
    base = BASE + TRAIL_LIFT
    haze_rows = {'from_row': 100 + TRAIL_LIFT, 'to_row': 190 + TRAIL_LIFT}
    trees = hazed(tree_band(painting('k2-trail-mid')), 0.25, ground=0.2, top=base + 3 - 192, **haze_rows)

    props = painting('k2-trail-near')
    scale = 0.17
    spirit = cut(props, (28, 320, 198, 614), scale)
    boulder = cut(props, (402, 210, 782, 614), scale, main=True)
    bamboo = cut(props, (745, 70, 1032, 614), scale, drop=[(745, 300, 788, 614), (976, 348, 1032, 614)])
    stone = cut(props, (198, 340, 402, 614), scale, main=True)
    skull = cut(props, (1140, 360, 1298, 614), scale)
    mound = cut(props, (1296, 195, 1562, 614), scale, main=True)

    width = trees.width * 3
    laid = strip(width, [
        (spirit, 44, base), (boulder, 128, base), (skull, 236, base), (bamboo, 330, base), (stone, 448, base),
        (mound, 540, base), (stone, 680, base), (spirit, 760, base), (boulder, 830, base),
    ])

    layer = Image.new('RGBA', (width, 216))
    for x in range(0, width, trees.width):
        layer.alpha_composite(trees, (x, base + 3 - trees.height))
    layer.alpha_composite(hazed(laid, 0.12, ground=0.15, **haze_rows))

    return fold(dissolved_ends(layer, NEAR_END), 48)


def river_near(painting):
    # the carved bank is one long shelf of boulders, and the painting's edges slice the first and
    # the last: the tile runs from the reclining god's left side to the lotus boulder's round right
    # side, the boulders beyond them cleared, and only the bank and water run on across the seam
    keyed = np.asarray(unmixed(painting('k2-river-mid').crop(RIVER_BOX))).copy()
    ys, xs = np.indices(keyed.shape[:2])
    xs, ys = xs + RIVER_BOX[0], ys + RIVER_BOX[1]
    god_x, god_y, god_rx, god_ry = RIVER_GOD
    # the foot of the boulder stack left of the small boulder (painted x 320) goes too
    beyond_left = ((xs < god_x) & (ys < 430) & (((xs - god_x) / god_rx) ** 2 + ((ys - god_y) / god_ry) ** 2 > 1)) | (
        (xs < 322) & (ys < 512)
    )
    lotus_x, lotus_y, radius_x, radius_y = RIVER_LOTUS
    outside = ((xs - lotus_x) / radius_x) ** 2 + ((ys - lotus_y) / radius_y) ** 2 > 1
    # the tree crown over the lotus boulder reaches to painted x 1272, down to row 272: it stays
    crown = (xs < 1272) & (ys < 272)
    beyond_right = (xs > lotus_x) & outside & (ys < 515) & ~crown
    keyed[beyond_left | beyond_right] = 0
    shelf = resized(Image.fromarray(keyed, 'RGBA'), 0.3)

    left, right = best_period(shelf, range(86, 96), range(398, 412), 300)
    tile = without_edge_specks(shelf.crop((left, 0, right, shelf.height)))
    tile = hazed(tile, 0.18, ground=0.15, top=BASE + 1 - shelf.height)
    layer = Image.new('RGBA', (tile.width * 2, 216))
    for x in (0, tile.width):
        layer.alpha_composite(tile, (x, BASE + 1 - tile.height))

    # only the bank and its water run on to the layer's ends, and they thin out there
    return fold(dissolved_ends(layer, 28, from_row=140), 48)


def climb_near(painting):
    # the great falls from round 1's tall plate: its upper half, the rock and water kept as one
    # smooth shape, the dark jungle down both sides and the sky over the lip made clear
    plate = painting('climb-back').resize((307, 547), Image.Resampling.LANCZOS)
    values = array(plate)
    red, green, blue = values[..., 0], values[..., 1], values[..., 2]
    light = values.mean(axis=2)
    rock_or_water = ((red > green + 12) & (light > 55)) | ((blue >= red - 10) & (light > 120))
    shape = ndimage.gaussian_filter(rock_or_water.astype(float), 5) > 0.4
    rows, columns = np.indices(shape.shape)
    # the sky over the lip is cut off with the rows above it; what is left is the dawn glow in
    # the spray over the lip (the water itself is as pale, but bluer)
    sky = (rows < CLIMB_LIP + 12) & (abs(columns - 155) < 30) & (red > 200) & (green > 130) & (blue < 130)
    shape = largest(shape & ~sky)
    for y in range(shape.shape[0]):
        xs = np.nonzero(shape[y])[0]
        if len(xs):
            shape[y, xs[0]:xs[-1] + 1] = True

    # over the rock's top edge only lit leaves and sky are left: the falls start at the lip, and
    # each column's top few rows are taken off by its own amount, so the rock's top is ragged
    shape[:CLIMB_LIP] = False
    columns = np.arange(shape.shape[1])
    bite = np.rint(3 + 2.5 * np.sin(columns / 3.1) + 1.5 * np.sin(columns / 1.7 + 1)).astype(int)
    for x in columns:
        ys = np.nonzero(shape[:, x])[0]
        if len(ys):
            shape[ys[0]:ys[0] + bite[x], x] = False

    shape = ndimage.binary_fill_holes(largest(shape & ~sky))

    cliff = picture(np.dstack([values, np.where(shape, 255, 0)])).crop((0, 0, 307, 216))
    layer = Image.new('RGBA', (384, 216))
    layer.alpha_composite(hazed(cliff, 0.15, ground=0.15), ((384 - cliff.width) // 2, 0))

    return fold(layer, 48)


def largest(mask):
    labels, count = ndimage.label(mask)
    sizes = ndimage.sum(mask, labels, range(1, count + 1))

    return labels == int(np.argmax(sizes)) + 1


def climb_front(painting):
    # lianas, a knotted rope and fig roots hang into the top of the screen at both sides, clear of
    # the middle where the fighters climb; the fern's bright green is turned to the olive the
    # jungle keeps (the bright green is the hero's)
    dressing = painting('k2-cliff-dressing')
    fern = olive(cut(dressing, (86, 74, 330, 356), 0.26, main=True))
    roots = cut(dressing, (446, 70, 624, 360), 0.3, main=True)
    moss = olive(cut(dressing, (736, 96, 956, 332), 0.2, main=True))
    liana = tapered(cut(painting('k2-vines-b'), (18, 0, 222, 800), 0.13, main=True), 12)
    rope = cut(painting('k2-vines'), (626, 400, 748, 1192), 0.11, main=True)

    layer = Image.new('RGBA', (384, 216))
    right = 384 - moss.width - 2
    for piece, x in ((liana, 20), (fern, 2), (rope, right - 30), (roots, right - 14), (moss, right)):
        layer.alpha_composite(lit(piece, SHADE), (x, 0))

    return fold(layer, 40)


def olive(piece):
    # leaves greener than the jungle's olive lean to it
    values = array(piece)
    red, green, blue = values[..., 0], values[..., 1], values[..., 2]
    bright = green > red + 30
    values[bright, 0] = values[bright, 0] * 0.5 + green[bright] * 0.42
    values[bright, 1] = green[bright] * 0.82
    values[bright, 2] = blue[bright] * 0.8

    return picture(values)


def summit_near(painting):
    # the four brick ruins of k2-summit-mid, with the stone elephant, a lion and a frangipani of
    # k2-summit-near among them, smaller as they stand a little nearer the road
    ruins = painting('k2-summit-mid')
    scale = 0.2
    tower = cut(ruins, (40, 35, 382, 568), scale, main=True)
    split = cut(ruins, (400, 140, 772, 568), scale, main=True)
    wall = cut(ruins, (800, 300, 1162, 568), scale, main=True)
    # the painting's right edge slices the pyramid's lowest step: it ends as its left end does
    pyramid = cut(ruins, (1180, 225, 1568, 568), scale, main=True)
    pyramid = mirrored_end(pyramid.crop((0, 0, pyramid.width - 2, pyramid.height)), 'right', pyramid.height - 6, 8)

    statues = painting('k2-summit-near')
    small = 0.14
    elephant = cut(statues, (12, 195, 302, 580), small, main=True)
    lion = cut(statues, (302, 395, 408, 580), small, main=True)
    frangipani = cut(statues, (1246, 240, 1546, 580), 0.19, drop=[(1246, 470, 1336, 580)], main=True)
    heap = cut(statues, (836, 370, 1104, 580), small, main=True)
    laid = strip(640, [
        (tower, 10, BASE), (lion, 86, BASE), (split, 116, BASE), (frangipani, 202, BASE),
        (wall, 262, BASE), (elephant, 350, BASE), (pyramid, 418, BASE), (heap, 520, BASE),
    ])

    return fold(hazed(laid, 0.15, ground=0.2), 48)


def pool_near(painting):
    # the arena's own plate, the pool at the top of the falls, the tower in its fig and the sun
    # behind the trees: opaque, it covers the sky of the zones before it
    plate = painting('k2-pool-back').resize((504, 216), Image.Resampling.LANCZOS).convert('RGBA')

    return fold(dissolved_ends(darkened_foot(plate), 48, sides=('left',)), 48)


def darkened_foot(plate):
    # the plate's pale rock slab under the road would show as a comb between the grass blades: from
    # row 176 down it is shaded toward the dark of the road's soil
    values = np.asarray(plate).astype(float)
    rows = np.arange(values.shape[0])[:, None]
    amount = np.clip((rows - 176) / 16, 0, 0.85)[..., None]
    values[..., :3] = values[..., :3] * (1 - amount) + np.array(SOIL_DARK) * amount

    return Image.fromarray(values.astype(np.uint8), 'RGBA')


def trail_front(painting):
    sheet = painting('k2-trail-front')
    scale = 0.13
    leaves = cut(sheet, (28, 284, 700, 672), scale, drop=[(640, 560, 700, 672)])
    boulder = cut(sheet, (1022, 452, 1318, 672), scale, main=True)
    post = cut(sheet, (1306, 322, 1532, 672), scale, main=True)
    laid = strip(640, [(leaves, 18, FRONT_BASE), (boulder, 330, FRONT_BASE), (post, 366, FRONT_BASE)])

    return fold(lit(laid, SHADE), 40)


def river_front(painting):
    sheet = painting('k2-river-front')
    scale = 0.14
    boulders = round_left_boulder(cut(sheet, (0, 300, 562, 672), scale))
    driftwood = cut(sheet, (536, 526, 910, 672), scale, main=True)
    crate = cut(sheet, (922, 532, 1134, 672), scale, main=True)
    laid = strip(640, [(boulders, 20, FRONT_BASE), (driftwood, 330, FRONT_BASE), (crate, 378, FRONT_BASE)])

    return fold(lit(laid, SHADE), 40)


def round_left_boulder(piece):
    # the painting's left edge slices the first boulder: its left side is rounded off as a boulder's
    values = np.asarray(piece).copy()
    height = values.shape[0]
    top = int(np.nonzero(values[:, :8, 3].any(axis=1))[0].min())
    centre_x, centre_y = 13, (top + height) / 2 + 2
    radius_x, radius_y = 12.5, (height - top) / 2 + 3
    for y in range(height):
        for x in range(min(14, values.shape[1])):
            if ((x - centre_x) / radius_x) ** 2 + ((y - centre_y) / radius_y) ** 2 > 1:
                values[y, x] = 0

    return trimmed(Image.fromarray(values, 'RGBA'))


def summit_front(painting):
    sheet = painting('k2-summit-front')
    scale = 0.13
    # the column's plinth runs off the painting's left edge: it ends as its right end does
    column = cut(sheet, (0, 430, 276, 672), scale, main=True)
    column = mirrored_end(column, 'left', column.height - 10, 3)
    bricks = cut(sheet, (270, 436, 620, 672), scale, main=True)
    grass = cut(sheet, (572, 360, 862, 672), scale, drop=[(820, 390, 862, 672), (572, 456, 618, 672)], main=True)
    jar = cut(sheet, (826, 388, 1196, 672), scale, main=True)
    laid = strip(640, [(column, 18, FRONT_BASE), (bricks, 54, FRONT_BASE), (grass, 330, FRONT_BASE), (jar, 362, FRONT_BASE)])

    return fold(lit(laid, SHADE), 40)


def pool_front(painting):
    # Krea's own pool front drew plain blobs: ferns, boulders and a root arch from the other fronts,
    # low in the two corners and the middle left clear for the tiger
    trail = painting('k2-trail-front')
    river = painting('k2-river-front')
    fern = cut(trail, (300, 440, 700, 672), 0.11, drop=[(640, 560, 700, 672)], main=True)
    boulders = round_left_boulder(cut(river, (0, 300, 440, 672), 0.11, drop=[(400, 300, 440, 672)]))
    arch = cut(river, (1156, 560, 1560, 672), 0.12, main=True)
    reeds = cut(river, (400, 300, 562, 672), 0.1, main=True)
    laid = strip(504, [
        (boulders, 6, FRONT_BASE), (fern, 40, FRONT_BASE), (arch, 400, FRONT_BASE), (reeds, 472, FRONT_BASE),
    ])

    return fold(lit(laid, SHADE), 40)


def layers(painting):
    # name: (image, edges a piece may touch, offsetY to draw a front layer at)
    near = ('top',)
    front = ('bottom',)

    return {
        'trail-near': (trail_near(painting), near, -TRAIL_LIFT),
        'trail-front': (trail_front(painting), front, 12),
        'river-near': (river_near(painting), near, None),
        'river-front': (river_front(painting), front, 12),
        'climb-near': (climb_near(painting), ('top', 'bottom'), None),
        'climb-front': (climb_front(painting), ('top',), -8),
        'summit-near': (summit_near(painting), near, None),
        'summit-front': (summit_front(painting), front, 12),
        'pool-near': (pool_near(painting), ('right', 'top', 'bottom'), None),
        'pool-front': (pool_front(painting), front, 12),
    }
