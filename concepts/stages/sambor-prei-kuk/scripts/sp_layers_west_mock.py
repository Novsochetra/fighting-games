"""Trees, canopy, leaf floor and glow taken out of the painted forest picture (`sp-mock-forest`), the
only painting whose wood is deep. It holds no pixels of its own, so a cut is drawn round by hand in raw
pixels and shrunk by area to the scale asked for; the layer that takes it folds its colours.
"""
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage

from sp_art import painting, snapped

FOREST = 'sp-mock-forest'

# `top`: a loose line round the boughs, kept where the paint is bark blue; `body`: the trunk and roots,
# kept whole. `gone` = rows a thing stands in front of, left out (the trunk is straight there)
TREES = {
    'two': {
        'top': [(72, 18), (290, 18), (290, 62), (245, 88), (213, 130), (202, 145), (154, 145), (154, 108), (110, 48), (72, 36)],
        'body': [(155, 108), (190, 100), (201, 122), (203, 160), (203, 200), (205, 260), (205.5, 317), (205.5, 386), (209, 402),
                 (213, 424), (221, 440), (238, 455), (250, 464), (236, 463), (214, 454), (212, 466), (200, 462), (182, 455),
                 (166, 458), (148, 466), (133, 472), (143, 456), (126, 460), (105, 463), (108, 456), (126, 446), (140, 436),
                 (146, 420), (149, 400), (150, 386), (152, 317), (153, 260), (153.5, 200), (153.5, 150)],
        'gone': (316, 398),
    },
    'five': {
        'top': [(440, 60), (512, 60), (512, 100), (526, 84), (536, 104), (532, 124), (511, 160), (474, 160), (440, 122)],
        'body': [(476, 130), (510, 130), (508, 170), (508.5, 200), (509, 260), (510.5, 300), (511, 340), (512, 365), (515, 380),
                 (521, 394), (532, 400), (520, 402), (514, 412), (505, 408), (496, 402), (488, 402), (480, 406), (466, 414),
                 (470, 407), (456, 405), (441, 409), (446, 401), (462, 391), (468, 380), (470, 370), (472, 340), (473, 300),
                 (473.5, 250), (474, 200), (474, 150)],
    },
    'six': {
        'top': [(464, 40), (520, 28), (690, 30), (694, 70), (652, 92), (614, 145), (562, 145), (520, 92), (464, 58)],
        'body': [(562, 143), (612, 140), (610.5, 200), (611, 250), (612.5, 300), (613, 370), (616, 400), (624, 420), (640, 435),
                 (658, 443), (672, 450), (650, 447), (628, 441), (612, 438), (600, 441), (586, 445), (572, 448), (564, 450),
                 (560, 444), (556, 428), (540, 431), (508, 438), (514, 430), (536, 420), (549, 410), (556, 400), (559, 380),
                 (560, 340), (562, 300), (563, 250), (563, 200), (563, 160)],
    },
    'seven': {
        'top': [(655, 76), (770, 72), (770, 102), (724, 152), (720, 162), (690, 162), (690, 134), (655, 94)],
        'body': [(690, 130), (720, 130), (720, 200), (721, 250), (722, 300), (723, 340), (725, 370), (729, 385), (738, 398),
                 (736, 402), (718, 399), (704, 402), (698, 400), (690, 404), (680, 408), (686, 398), (674, 398), (656, 401),
                 (658, 397), (674, 389), (682, 379), (685, 368), (687, 340), (688, 300), (689, 250), (690, 200)],
    },
    'eight': {
        'top': [(725, 44), (835, 44), (846, 74), (836, 100), (815, 142), (815, 162), (779, 162), (778, 116), (725, 66)],
        'body': [(779, 118), (815, 130), (815, 200), (815.5, 250), (817, 300), (818.5, 360), (821, 380), (826, 395), (836, 405),
                 (847, 416), (830, 418), (816, 409), (806, 415), (800, 426), (793, 420), (783, 416), (772, 424), (766, 420),
                 (776, 406), (764, 405), (746, 415), (736, 417), (744, 406), (758, 395), (768, 384), (774, 369), (776, 340),
                 (776, 300), (777, 250), (779, 200)],
    },
    'ten': {
        'top': [(934, 22), (1080, 30), (1080, 60), (1032, 84), (992, 122), (988, 160), (936, 160), (936, 60)],
        'body': [(905, 98), (926, 118), (938, 142), (988, 128), (986, 160), (985.5, 200), (985, 250), (987, 300), (988.5, 350),
                 (990.5, 400), (993, 420), (998, 436), (1006, 450), (1012, 456), (885, 456), (904, 448), (917, 434), (926, 420),
                 (930, 400), (931, 370), (932, 340), (934, 300), (936, 250), (935.5, 200), (935.5, 160), (929, 141), (911, 116),
                 (899, 104)],
    },
    'thirteen': {
        'top': [(1196, 40), (1364, 48), (1362, 96), (1345, 152), (1338, 168), (1277, 168), (1268, 134), (1240, 106), (1190, 110)],
        'body': [(1277, 135), (1338, 140), (1336.5, 200), (1337, 250), (1338, 300), (1339, 400), (1340.5, 440), (1343, 480),
                 (1351, 504), (1361, 516), (1366, 528), (1352, 536), (1338, 532), (1326, 536), (1310, 528), (1300, 540),
                 (1290, 546), (1284, 530), (1270, 517), (1254, 520), (1234, 521), (1244, 508), (1257, 496), (1265, 480),
                 (1268, 460), (1270, 430), (1271.5, 400), (1274, 360), (1275, 320), (1277, 250), (1277, 200)],
    },
}


def forest():
    return np.asarray(painting(FOREST)).astype(float)


def drawn_round(points, size, fine=4):
    # a polygon at four times the size, so its line falls between raw pixels
    mask = Image.new('L', (size[0] * fine, size[1] * fine))
    ImageDraw.Draw(mask).polygon([(x * fine, y * fine) for x, y in points], fill=255)

    return np.asarray(mask.resize(size, Image.Resampling.BOX)) > 127


def is_bark(values):
    red, blue, light = values[..., 0], values[..., 2], values.mean(axis=2)
    leaf_shade = (light < 62) & (red - blue > 4)

    return (red - blue < 20) & ~leaf_shade & (light < 168)


def without_specks(solid, smallest=80):
    # small holes closed; the sky between two boughs stays open
    holes, _ = ndimage.label(~solid)
    small = np.bincount(holes.ravel()) < smallest

    return solid | (small[holes] & (holes > 0))


def tree(name):
    # the tree alone at raw size, RGBA
    parts, values = TREES[name], forest()
    size = (values.shape[1], values.shape[0])
    top = drawn_round(parts['top'], size) & is_bark(values)
    top = ndimage.binary_opening(top, iterations=1)
    solid = ndimage.binary_closing(top, iterations=2) | drawn_round(parts['body'], size)
    labels, _ = ndimage.label(solid)
    solid = without_specks(labels == np.bincount(labels[labels > 0]).argmax())
    cut = np.dstack([values, solid * 255.0])
    if 'gone' in parts:
        cut = np.delete(cut, np.s_[parts['gone'][0]:parts['gone'][1]], axis=0)

    picture = Image.fromarray(cut.astype(np.uint8), 'RGBA')

    return picture.crop(picture.getchannel('A').getbbox())


def shrunk_by_area(picture, scale):
    # a cut with no pixels of its own: averaged where it is painted, its edge kept hard
    size = (max(1, round(picture.width * scale)), max(1, round(picture.height * scale)))
    values = np.asarray(picture.convert('RGBA')).astype(np.float32)
    cover = values[..., 3:] / 255
    planes = [Image.fromarray(plane).resize(size, Image.Resampling.BOX) for plane in np.moveaxis(np.dstack([values[..., :3] * cover, cover]), 2, 0)]
    planes = np.stack([np.asarray(plane) for plane in planes], axis=2)
    alpha = planes[..., 3]
    colour = planes[..., :3] / np.maximum(alpha, 1e-3)[..., None]
    out = np.dstack([np.clip(np.rint(colour), 0, 255), (alpha >= 0.5) * 255])
    out[alpha < 0.5] = 0

    return Image.fromarray(out.astype(np.uint8), 'RGBA')


# the clear stretches between the painted trunks, raw columns
GAPS = [(90, 150), (208, 268), (313, 348), (400, 468), (512, 556), (616, 686), (723, 775), (819, 872), (1209, 1272)]
OCHRE = (146, 112, 50)
# the canopy is one dark mass down to here; below it only the leaves that hang out of it are kept
MASS = 44


def canopy_once(depth=104):
    values = forest()[:depth]
    red, green, blue, light = values[..., 0], values[..., 1], values[..., 2], values.mean(axis=2)
    bark = (red - blue < 8) | (light > 168)
    behind = (green > 0.71 * red) & (light > 78) & (light < 138)
    open_air = behind | bark | ((light > 120) & (red - blue < 70))
    open_air[:MASS] = False

    labels, _ = ndimage.label(open_air)
    below = np.unique(labels[-1])
    solid = ndimage.binary_opening(~np.isin(labels, below[below > 0]), iterations=1)
    labels, _ = ndimage.label(solid)
    solid = labels == np.bincount(labels[0]).argmax()

    # a trunk painted inside the mass gives way to the leaves beside it
    painted = solid & ~(red - blue < 6)
    _, (rows, columns) = ndimage.distance_transform_edt(~painted, return_indices=True)

    return np.dstack([values[rows, columns], solid * 255])


def canopy(shift=430, raised=9):
    # laid over itself a way along, so the leaves of one hide where a trunk stood in the other
    once = canopy_once()
    along = np.roll(np.pad(once[raised:], ((0, raised), (0, 0), (0, 0))), shift, axis=1)
    values = np.where(once[..., 3:] > 0, once, along)

    return Image.fromarray(values.astype(np.uint8), 'RGBA')


def glow_gaps(rows=(60, 402)):
    # the far wood and its light, one picture a gap between the trunks: the near boughs that cross it
    # give way to the leaves behind them
    values = forest()
    red, blue, light = values[..., 0], values[..., 2], values.mean(axis=2)
    boughs = (red - blue < 28) & (light < 158) | (light < 74)
    boughs[150:] = False
    boughs = ndimage.binary_dilation(boughs, iterations=3)
    _, (ys, xs) = ndimage.distance_transform_edt(boughs, return_indices=True)
    values = values[ys, xs]

    # the floating earth hangs before two gaps: what is over it runs on down
    values[308:402, 60:350] = values[308:214:-1, 60:350]
    values[340:402, 396:470] = values[340:278:-1, 396:470]
    whole = Image.fromarray(values.astype(np.uint8), 'RGB').convert('RGBA')

    return [whole.crop((left, rows[0], right, rows[1])) for left, right in GAPS]


# raw stretches where bushes, water and the wood's far floor show with nothing before them
BUSHES = [(616, 686), (723, 775), (819, 874), (1209, 1272), (512, 556)]


def far_bushes(rows=(352, 402)):
    # the pale trunks that stand in them are taken out, so none ends in the air over them
    values = forest()
    red, blue, light = values[..., 0], values[..., 2], values.mean(axis=2)
    trunk = (red - blue < 42) & (light > 120)
    trunk[372:] = False
    solid = ndimage.binary_opening(~trunk, iterations=1)
    whole = Image.fromarray(np.dstack([values, solid * 255]).astype(np.uint8), 'RGBA')

    return [whole.crop((left, rows[0], right, rows[1])) for left, right in BUSHES]


# raw patches of the leaf-strewn floor with nothing standing on them, all of one height
FLOORS = [(222, 402, 346, 440), (628, 402, 774, 440), (1012, 424, 1108, 462), (222, 440, 346, 478), (0, 434, 96, 472)]
NEAR_FLOORS = [(222, 440, 346, 478), (0, 434, 96, 472), (230, 432, 340, 470)]


def floors(boxes=FLOORS):
    whole = painting(FOREST).convert('RGBA')

    return [whole.crop(box) for box in boxes]


# the two gold trees of the painted moat, which has pixels of its own: x and rows of its snapped picture
GOLD_TREES = {'left': (0, 22, 104, 100), 'right': (292, 22, 396, 82)}


def gold_tree(side):
    left, top, right, bottom = GOLD_TREES[side]
    values = snapped('sp-mock-moat')[0][top:bottom, left:right].astype(float)
    red, green, light = values[..., 0], values[..., 1], values.mean(axis=2)
    crown = (red > green + 10) | (light < 72)
    crown = ndimage.binary_opening(ndimage.binary_closing(crown, iterations=1), iterations=1)
    labels, _ = ndimage.label(crown)
    solid = without_specks(labels == np.bincount(labels[labels > 0]).argmax(), 40)
    cut = Image.fromarray(np.dstack([values, solid * 255]).astype(np.uint8), 'RGBA')

    return cut.crop(cut.getchannel('A').getbbox())
