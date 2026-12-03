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
    HAZE,
    array, best_period, cut, dissolved_ends, hemmed, stepped_end, unmixed, without_edge_specks, fold, hazed, keyed_band, lit, mirrored_end, picture, resized,
    strip, trimmed,
)

BASE = 189
FRONT_BASE = 215
# the trail's gully, in world pixels: the breach it is drawn across, how deep it is drawn, how far
# each wall leans in a row and how deep the walls go on leaning
GULLY_WIDTH = 40
GULLY_HEIGHT = 52
GULLY_LEAN = 0.24
GULLY_LEAN_ROWS = 30
# the morning mist pools in the gully's mouth and thins into its dark over these many rows
GULLY_FOG_ROWS = 24
# the trail's canopy runs off the layer's top: it is laid this many rows lower and drawn as many
# higher (offsetY), so a screen shake never shows the sky over it
TRAIL_LIFT = 8
# a near layer's ends thin out over this many columns
NEAR_END = 40
# the climb's near layer: treetops far below, the falls, and the rim the climb ends at
CLIMB_WIDTH = 640
# the rim's rock runs on under the road
RIM_BASE = 200
SUMMIT_WIDTH = 780
# the pool's plate stands this far in from the layer's left end, behind a fig tree that hides its
# edge, and is laid this many rows lower than it is drawn (offsetY), as the trail's canopy is
POOL_EDGE = 70
POOL_LIFT = 8

# the gap after the tree band's first trunk, where the trail's last part-span ends
TRAIL_GAP = 105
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
# the grey an axe's and a saw's steel lean to
STEEL = (120, 128, 136)
# the shade under a clump of jungle trees
UNDER_TREES = (38, 52, 44, 255)
# the dark of the trail soil under the grass blades
SOIL_DARK = (58, 42, 34)
# the river's carved bank: the band of k2-river-mid kept
RIVER_BOX = (0, 120, 1568, 645)
# the round left end of the god's boulder: its centre and radii
RIVER_GOD = (382, 332, 76, 112)
# the first layer row of the carved bank's strip of water and pebbles, under every boulder's foot
RIVER_BANK_ROW = 176
# the far bank's trees and sandstone in k2-river-far, short of its edges
RIVER_FAR_BOX = (40, 0, 1530, 600)
# the small boulder at the god's foot: its centre and radii
RIVER_SMALL = (365, 470, 62, 52)
# the lotus boulder's centre and radii
RIVER_LOTUS = (1237, 400, 106, 114)


def back(painting):
    # round 1's plate without its near tree (columns 1236 on) and its near-black foot (rows 460
    # on), the lower rows lifted toward the air so they read as far jungle behind the zone layers
    band = painting.crop((0, 0, 1236, 460)).resize((580, 216), Image.Resampling.LANCZOS).convert('RGBA')

    # the far falls would be the brightest thing on every screen: their water, and only their
    # water, leans a third into the air, through a soft mask so no box shows round it
    values = array(band)
    box = values[105:175, 340:400]
    water = (box[..., :3].mean(axis=2) > 150) & (box[..., 2] >= box[..., 0] - 10)
    mask = ndimage.gaussian_filter(ndimage.binary_dilation(water).astype(float), 2.5)
    box[..., :3] += (np.array(HAZE) - box[..., :3]) * (0.35 * mask)[..., None]
    band = picture(values)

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

    # three spans and the first trunk of a fourth, so the layer's end stays out of the trail's last
    # screen and the river's first
    width = trees.width * 3 + TRAIL_GAP
    laid = strip(width, [
        (spirit, 44, base), (boulder, 128, base), (skull, 236, base), (bamboo, 330, base), (stone, 448, base),
        (mound, 540, base), (skull, 690, base), (spirit, 760, base), (boulder, 830, base),
    ])

    layer = Image.new('RGBA', (width, 216))
    for x in range(0, width, trees.width):
        layer.alpha_composite(trees, (x, base + 3 - trees.height))
    layer.alpha_composite(hazed(laid, 0.12, ground=0.15, **haze_rows))

    # a short fade, so it ends off the trail's last screen
    return fold(hemmed(dissolved_ends(layer, 24), TRAIL_LIFT), 48)


def river_near(painting):
    # the carved bank is one long shelf of boulders, and the painting's edges slice the first and
    # the last: the tile runs from the reclining god's left side to the lotus boulder's round right
    # side, the boulders beyond them cleared, and only the bank and water run on across the seam
    keyed = np.asarray(unmixed(painting('k2-river-mid').crop(RIVER_BOX))).copy()
    ys, xs = np.indices(keyed.shape[:2])
    xs, ys = xs + RIVER_BOX[0], ys + RIVER_BOX[1]
    god_x, god_y, god_rx, god_ry = RIVER_GOD
    # under it, the boulders beyond the small one in front of its foot go too, round its left side
    small_x, small_y, small_rx, small_ry = RIVER_SMALL
    small_outside = ((xs - small_x) / small_rx) ** 2 + ((ys - small_y) / small_ry) ** 2 > 1
    # and the bank and its water start in a rounded end under it
    bank_outside = ((xs - small_x - 60) / 90) ** 2 + ((ys - RIVER_BOX[3]) / 133) ** 2 > 1
    beyond_left = ((xs < god_x) & (ys < 430) & (((xs - god_x) / god_rx) ** 2 + ((ys - god_y) / god_ry) ** 2 > 1)) | (
        (xs < small_x) & (ys >= 430) & small_outside & ((ys < 512) | bank_outside)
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

    # the far trees start behind the lotus boulder, so their left end steps down out of sight
    layer = Image.new('RGBA', (tile.width * 2, 216))
    trees = far_trees(painting, RIVER_FAR_BOX, 0.2)
    trees = stepped_end(stepped_end(trees, 'left', depth=48), 'right')
    trees_top = RIVER_BANK_ROW + 3 - trees.height
    layer.alpha_composite(hazed(trees, 0.18, ground=0.15, top=trees_top), (tile.width - 50, trees_top))

    # the carvings once, so no carved stone shows twice on one screen
    top = BASE + 1 - tile.height
    layer.alpha_composite(tile, (0, top))

    # the bank and its water run on, taken from past the bank's rounded start and laid twice to
    # reach the layer's end
    strip_part = tile.crop((40, RIVER_BANK_ROW - top, tile.width, tile.height))
    for x in (tile.width, tile.width + strip_part.width):
        layer.alpha_composite(strip_part, (x, RIVER_BANK_ROW))

    # the raiders' logging works stand on it
    layer.alpha_composite(logging_works(painting, tile.width))

    return fold(bank_end(painting, layer), 48)


def bank_end(painting, layer):
    # the bank and its water end under a heap of boulders sloping down to the water at the layer's
    # right end, its tall side rounded off
    heap = hazed(rounded_heap(cut(painting('k4-bank-ends'), (55, 130, 760, 595), 0.09, main=True)), 0.18, ground=0.15)
    left = layer.width - heap.width - 4
    values = np.asarray(layer).copy()
    values[140:, left + heap.width // 2:] = 0

    ended = Image.fromarray(values, 'RGBA')
    ended.alpha_composite(heap, (left, BASE + 1 - heap.height))

    return ended


def steel(piece):
    # the axe and saw on the sledge are near white at this size: they are turned to dull steel
    values = array(piece)
    bright = values[..., :3].mean(axis=2) > 190
    values[bright, :3] = values[bright, :3] * 0.62 + np.array(STEEL) * 0.38 - 40

    return picture(values)


def rounded_heap(heap):
    # the painting's card cuts the heap's tall left side straight: its rock is rounded into a dome
    # that rises from its foot, and the leaves of the tree on top are left whole
    values = np.asarray(heap).copy()
    height, width = values.shape[:2]
    ys, xs = np.indices((height, width))
    outside = ((xs - width * 0.62) / (width * 0.62)) ** 2 + ((ys - height) / height) ** 2 > 1
    leaves = values[..., 1].astype(int) > values[..., 0].astype(int) + 10
    values[outside & (xs < width * 0.62) & ~leaves] = 0

    # fern and moss the rounding cut loose from the heap go
    solid = values[..., 3] > 0
    labels, count = ndimage.label(solid)
    sizes = ndimage.sum(solid, labels, range(1, count + 1))
    values[labels != int(np.argmax(sizes)) + 1] = 0

    return trimmed(Image.fromarray(values, 'RGBA'))


def logging_works(painting, left):
    # a water wheel with its winch, a log chute on trestles and a sledge of chained logs
    # in front of the river's far trees and sandstone, so the bank is never bare behind them
    works = painting('k2-river-near')
    scale = 0.15
    wheel = cut(works, (26, 121, 421, 630), scale, main=True)
    chute = cut(works, (436, 125, 941, 631), scale, main=True)
    sledge = steel(cut(works, (940, 418, 1351, 631), scale, main=True))
    laid = strip(left * 2, [(wheel, left + 18, BASE), (chute, left + 96, BASE), (sledge, left + 200, BASE)])

    return hazed(laid, 0.18, ground=0.15)


def far_trees(painting, box, scale):
    # the far bank's trees and sandstone: the sky's half-keyed haze and the pale blue-grey sky band
    # over the treeline go (each column down to its first leaf), and of what is left only the
    # trees' own solid mass is kept
    values = np.asarray(cut(painting('k2-river-far'), box, scale)).copy()
    values[values[..., 3] < 200] = 0

    red, blue = values[..., 0].astype(int), values[..., 2].astype(int)
    leaf = (values[..., 3] > 0) & (blue < red - 35)
    for x in range(values.shape[1]):
        first = np.argmax(leaf[:, x]) if leaf[:, x].any() else values.shape[0]
        values[:first, x] = 0

    solid = values[..., 3] > 0
    labels, count = ndimage.label(solid)
    sizes = ndimage.sum(solid, labels, range(1, count + 1))
    values[labels != int(np.argmax(sizes)) + 1] = 0

    return trimmed(Image.fromarray(values, 'RGBA'))


def climb_near(painting):
    # the jungle at the foot of the climb, the great falls, and on its right the cliff's rim the
    # climb ends at: a raiders' crane over the edge and a brick tower's base in fig roots
    rim = cut(painting('k4-climb-rim-b'), (65, 24, 1504, 669), 0.16, main=True)
    cliff = falls_cliff(painting)
    # a clump of whole jungle trees, its right end behind the cliff
    jungle = closed(cut(painting('k4-tree-clump-b'), (189, 8, 1181, 750), 0.18, main=True))

    layer = Image.new('RGBA', (CLIMB_WIDTH, 216))
    jungle_top = BASE + 1 - jungle.height
    layer.alpha_composite(hazed(jungle, 0.3, ground=0.15, top=jungle_top), (30, jungle_top))
    layer.alpha_composite(hazed(cliff, 0.15, ground=0.15), (150, 0))
    rim_top = RIM_BASE + 1 - rim.height
    layer.alpha_composite(hazed(rim, 0.15, ground=0.15, top=rim_top), (360, rim_top))

    # the jungle's own crowns end the layer on the left
    return fold(dissolved_ends(layer, NEAR_END, sides=('right',)), 48)


def closed(clump):
    # the gaps between a clump's trunks, closed in by its crowns and its ferns, are filled with the
    # shade under the trees, so the far plate never shows through them; only between its first
    # trunk and its last, so its sides keep their own outline
    values = np.asarray(clump).copy()
    solid = values[..., 3] > 0
    height = solid.shape[0]
    trunks = np.nonzero(solid[int(height * 0.55):int(height * 0.8)].mean(axis=0) > 0.95)[0]
    holes = ndimage.binary_fill_holes(solid) & ~solid
    holes[:, :trunks[0]] = False
    holes[:, trunks[-1] + 1:] = False
    values[holes] = UNDER_TREES

    return Image.fromarray(values, 'RGBA')


def falls_cliff(painting):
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

    return picture(np.dstack([values, np.where(shape, 255, 0)])).crop((0, 0, 307, 216))


def largest(mask):
    labels, count = ndimage.label(mask)
    sizes = ndimage.sum(mask, labels, range(1, count + 1))

    return labels == int(np.argmax(sizes)) + 1


def climb_front(painting):
    # leaves and a mossy boulder low in the two corners, as on the other roads, the middle left
    # clear for the fighters on the ledges
    sheet = painting('k2-trail-front')
    leaves = cut(sheet, (28, 284, 700, 672), 0.11, drop=[(640, 560, 700, 672)])
    boulder = cut(sheet, (1022, 452, 1318, 672), 0.14, main=True)
    laid = strip(384, [(leaves, 4, FRONT_BASE), (boulder, 330, FRONT_BASE)])

    return fold(lit(laid, SHADE), 40)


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
    # the raiders' camp on the last screen before the pool: a tent, the beast cage the tiger broke
    # open from inside, and their weapons rack
    camp = painting('k2-camp-setpieces')
    tent = cut(camp, (25, 33, 675, 361), 0.12, main=True)
    cage = cut(camp, (699, 17, 1345, 362), 0.12, main=True)
    rack = cut(camp, (709, 371, 1286, 748), 0.12, main=True)
    laid = strip(SUMMIT_WIDTH, [
        (tower, 10, BASE), (lion, 86, BASE), (split, 116, BASE), (frangipani, 202, BASE),
        (wall, 262, BASE), (elephant, 350, BASE), (pyramid, 418, BASE),
        (tent, 500, BASE), (cage, 582, BASE), (rack, 666, BASE),
    ])

    return fold(hazed(laid, 0.15, ground=0.2), 48)


def pool_near(painting):
    # the arena's own plate, the pool at the top of the falls, the tower in its fig and the sun
    # behind the trees: opaque, it covers the sky of the zones before it. By the pool lie the
    # bones of the raiders the tiger caught, their spears still in them, and the door of its cage
    plate = painting('k2-pool-back').resize((504, 216), Image.Resampling.LANCZOS).convert('RGBA')
    props = painting('k2-pool-props')
    bones = cut(props, (42, 397, 415, 737), 0.12, main=True)
    door = cut(props, (1023, 455, 1320, 738), 0.12, main=True)
    plate.alpha_composite(hazed(strip(504, [(bones, 150, BASE), (door, 250, BASE)]), 0.1, ground=0.1))

    # its left edge stands behind a whole old fig tree, cooled toward the pool's shade
    tree = lit(cut(painting('k4-end-tree-b'), (3, 75, 765, 1286), 0.165, main=True), (0.72, 0.8, 0.86))

    layer = Image.new('RGBA', (POOL_EDGE + plate.width, 216))
    layer.alpha_composite(darkened_foot(plate), (POOL_EDGE, POOL_LIFT))
    layer.alpha_composite(tree, (POOL_EDGE - tree.width // 2, BASE + POOL_LIFT + 3 - tree.height))

    return fold(hemmed(layer, POOL_LIFT), 48)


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
    # Krea's own pool front drew plain blobs: ferns, boulders and reeds from the other fronts,
    # low in the two corners and the middle left clear for the tiger
    trail = painting('k2-trail-front')
    river = painting('k2-river-front')
    fern = cut(trail, (300, 440, 700, 672), 0.11, drop=[(640, 560, 700, 672)], main=True)
    boulders = round_left_boulder(cut(river, (0, 300, 440, 672), 0.11, drop=[(400, 300, 440, 672)]))
    reeds = cut(river, (400, 300, 562, 672), 0.1, main=True)
    laid = strip(504, [
        (boulders, 6, FRONT_BASE), (fern, 40, FRONT_BASE), (reeds, 472, FRONT_BASE),
    ])

    return fold(lit(laid, SHADE), 40)


def gully(ground, top, mist):
    # the shade the game lays over the trail's own earth across the gully, so the ravine is cut from
    # the road it breaks and never looks pasted on: its walls lean in as it falls away, its mouth
    # hazed in the mist that lies over the road and darker the deeper it goes, the earth still
    # faintly seen through; the sunlit wall catches a rim of light
    earth = np.asarray(ground.convert('RGBA')).astype(float)[top:].reshape(-1, 4)
    rgb = earth[earth[:, 3] > 200][:, :3]
    light = rgb.mean(axis=1)
    dark = rgb[light <= np.percentile(light, 5)].mean(axis=0) * 0.6

    sun = np.array([255, 214, 150])
    rng = np.random.default_rng(14)
    wobble = np.concatenate([[0], np.cumsum(rng.integers(-1, 2, GULLY_HEIGHT - 1))]).clip(-1, 1)
    shade = np.zeros((GULLY_HEIGHT, GULLY_WIDTH, 4))
    for y in range(GULLY_HEIGHT):
        lean = min(y, GULLY_LEAN_ROWS) * GULLY_LEAN + (2 if y < 2 else 0)
        left = round(3 + lean + wobble[y])
        right = round(GULLY_WIDTH - 3 - lean + wobble[(y + 7) % GULLY_HEIGHT])
        depth = round((0.5 + 0.42 * min(1, y / 22)) * 20) / 20
        fog = round(max(0, 1 - y / GULLY_FOG_ROWS) ** 1.5 * 10) / 10
        haze = np.array(mist) * fog + dark * (1 - fog)

        shade[y, left:right] = [*haze, 255 * depth]
        shade[y, [left, right - 1]] = [*(haze * 0.7), 255 * 0.95]
        if y > 0:
            shade[y, left - 1] = [*sun, 255 * 0.3]
            shade[y, right] = [*dark, 255 * 0.5]
        if y > 1:
            shade[y, right + 1] = [*dark, 255 * 0.25]

    return Image.fromarray(shade.astype(np.uint8), 'RGBA')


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
        'climb-front': (climb_front(painting), ('bottom',), 12),
        'summit-near': (summit_near(painting), near, None),
        'summit-front': (summit_front(painting), front, 12),
        'pool-near': (pool_near(painting), ('right', 'top', 'bottom'), -POOL_LIFT),
        'pool-front': (pool_front(painting), front, 12),
    }
