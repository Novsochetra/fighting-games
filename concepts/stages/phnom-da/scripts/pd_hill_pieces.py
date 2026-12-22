"""Every painted thing the hill's backdrops are built from, by name: which painting it is in, where
(raw pixels: left, top, right, and the row it stands on, so black feet stay behind) and what else
the box holds that is not it."""
import numpy as np
from PIL import Image

from pd_art import SCENERY_COLOURS, labelled, painting, raw_path, trimmed

PLACES = {
    'house-long': ('village-houses-r2b', (30, 60, 642, 640)),
    'house-tall': ('village-houses-r2b', (642, 60, 1156, 640)),
    'house-small': ('village-houses-r2b', (1158, 60, 1540, 640)),
    'pier': ('foot-near', (20, 110, 268, 616)),
    'shear-legs': ('foot-near', (270, 100, 545, 616)),
    'block-cart': ('foot-near', (540, 460, 812, 616)),
    'fig': ('foot-near', (660, 80, 1140, 616)),
    'kiln': ('foot-near', (1008, 380, 1224, 616)),
    'tarp-stall': ('foot-near', (1216, 290, 1540, 616)),
    'balanced-rocks': ('foot-mid', (20, 170, 306, 664)),
    'frangipani-bare': ('foot-mid', (284, 300, 726, 664)),
    'bamboo': ('foot-mid', (664, 120, 972, 664)),
    'shrine-tree': ('foot-mid', (980, 190, 1270, 664)),
    'palm-rock': ('foot-mid', (1284, 0, 1536, 664)),
    'frangipani': ('terrace-mid', (16, 140, 530, 603)),
    'broken-wall': ('terrace-mid', (306, 415, 680, 603)),
    'egg-rocks': ('terrace-mid', (684, 220, 1024, 603)),
    'watchtower': ('terrace-mid', (1010, 190, 1236, 603)),
    'palm': ('terrace-mid', (1192, 20, 1420, 603)),
    'brick-stack': ('terrace-mid', (1318, 390, 1540, 603)),
    'false-door-b': ('terrace-near-r2b', (10, 280, 415, 610)),
    'door-frame': ('terrace-near-r2', (430, 150, 722, 602)),
    'offering-stand': ('terrace-near-r2b', (718, 410, 874, 610)),
    'krama-tree-b': ('terrace-near-r2b', (724, 36, 1152, 612)),
    'spear-screen': ('terrace-near-r2b', (1020, 280, 1346, 612)),
    'wreck-door': ('terrace-near', (10, 270, 400, 592)),
    'planter': ('summit-near', (4, 170, 592, 590)),
    'summit-rocks': ('summit-near', (576, 100, 830, 590)),
    'camp-wreck': ('summit-near', (826, 404, 1160, 590)),
    'stone-lamp': ('summit-near', (1176, 224, 1276, 590)),
    'front-wall': ('foot-front', (0, 470, 196, 672)),
    'front-fern': ('foot-front', (545, 370, 994, 672)),
    'front-stump': ('foot-front', (964, 456, 1290, 672)),
    'front-leaves': ('foot-front', (1272, 370, 1568, 672)),
    'front-bricks': ('terrace-front', (0, 440, 590, 672)),
    'front-pole': ('terrace-front', (1056, 220, 1540, 672)),
    'flow-column': ('cave-near', (0, 0, 470, 588)),
    'flow-shelf': ('cave-near', (512, 270, 814, 588)),
    'canoe': ('cave-near', (780, 416, 1176, 588)),
    'torch-stand': ('cave-near', (1156, 256, 1336, 588)),
    'roped-rock': ('cave-near', (1340, 300, 1562, 588)),
    'winch': ('hoist-gear', (56, 40, 374, 374)),
    'branch': ('terrace-front', (60, 0, 690, 306)),
    'guardian': ('yeak-statues', (960, 0, 1326, 768)),
    'empty-pedestal': ('yeak-statues', (500, 520, 870, 768)),
    'court-reeds': ('summit-front', (1300, 384, 1486, 578)),
    'old-cell': ('cave-shrine-b', (140, 0, 1230, 768)),
    'cave-hide': ('hide-cave-r2', (30, 170, 460, 588)),
}


# what stands inside another's box, by raw pixels: (left, top) and all right of and under it
OTHERS = {'frangipani': (308, 412), 'palm': (1322, 386)}
LEAFY = ('bamboo', 'palm', 'frangipani', 'fig', 'tree', 'fern', 'leaves', 'planter', 'rocks', 'pole')


def piece(name, width, colours=SCENERY_COLOURS, rest=30):
    """One painted thing, its painting put `width` game pixels across. Specks under `rest` pixels
    and what reaches in from a neighbour (it touches the box's side) are left out."""
    source, (left, top, right, foot) = PLACES[name]
    pixels = np.asarray(painting(source, width, colours)).copy()
    scale = width / Image.open(raw_path(source)).width
    if name in OTHERS:
        from_x, from_y = (round(edge * scale) for edge in OTHERS[name])
        pixels[from_y:, from_x:] = 0

    box = [round(edge * scale) for edge in (left, top, right, foot)]
    cut = pixels[box[1]:box[3], box[0]:box[2]]
    whole = trimmed(own_parts(cut, rest))

    return without_warm_rim(whole) if any(word in name for word in LEAFY) else whole


def own_parts(pixels, rest):
    labels, count = labelled(pixels[..., 3] > 0)
    sizes = np.bincount(labels.ravel(), minlength=count + 1)
    biggest = 1 + int(np.argmax(sizes[1:]))
    beside = set(np.unique(labels[:, [0, -1]])) - {0, biggest}
    for label in range(1, count + 1):
        if label != biggest and (sizes[label] < rest or label in beside):
            pixels[labels == label] = 0

    return Image.fromarray(pixels)


def without_warm_rim(picture):
    """Leaf tips the pink backdrop turned orange take the colour of the leaf beside them."""
    pixels = np.asarray(picture).astype(int)
    rows, columns = pixels.shape[:2]
    red, green, blue, alpha = np.moveaxis(pixels, -1, 0)
    padded = np.pad(alpha, 1)
    open_side = (padded[:-2, 1:-1] == 0) | (padded[2:, 1:-1] == 0) | (
        padded[1:-1, :-2] == 0) | (padded[1:-1, 2:] == 0)
    warm = (alpha > 0) & open_side & (red > green + 14) & (red + green + blue < 480)

    out = pixels.copy()
    for y, x in np.argwhere(warm):
        near = pixels[max(y - 2, 0):y + 3, max(x - 2, 0):x + 3].reshape(-1, 4)
        leaf = near[(near[:, 3] > 0) & (near[:, 1] >= near[:, 0])]
        if len(leaf) > 2:
            out[y, x, :3] = leaf[leaf[:, :3].sum(1).argsort()[len(leaf) // 2], :3]

    return Image.fromarray(out.astype(np.uint8))
