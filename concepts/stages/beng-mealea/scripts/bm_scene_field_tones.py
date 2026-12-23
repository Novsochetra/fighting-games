"""The Rubble Field's planes by tone: the nearer, the darker and bluer; the farther, the more they go
into the gold air under the leaves. Every plane is painted in one of these ramps, dark to light."""
import numpy as np
from PIL import Image

from bm_kit_matter import ramp

WEIGHTS = np.array([0.3, 0.59, 0.11])

# the air itself, and the leaves so far off that the light eats them
GLOW = ramp('#74904a', '#92a551', '#b4b95c', '#d2cb70', '#e8de92', '#f5ecb8', '#fdf8dc')
FAR_LEAF = ramp('#4c7a50', '#5f8b51', '#769b53', '#90aa58', '#abb961', '#c9ca72', '#e3db8a')
FAR_TRUNK = ramp('#5f917c', '#76a184', '#8fb08c', '#a9bf95', '#c0cca0', '#d5d9ae', '#ebe8c2')
# the galleries and their trees, blue-green with distance
DIM_LEAF = ramp('#3d725f', '#477d60', '#578a60', '#6b975f', '#85a662', '#a6b766', '#c9c873')
DIM_STONE = ramp('#3f7068', '#527f72', '#69907b', '#84a285', '#a3b58e', '#c4c998', '#e2dba4')
DIM_WOOD = ramp('#4f7d68', '#6d9273', '#8fa87d', '#b3bf8b', '#d3d29a', '#ece4ae')
# the giants he walks among: pale bark, blue-green in its shade
GIANT = ramp('#21484a', '#2e5a57', '#416e64', '#5b8570', '#7d9d7c', '#a5b588', '#cccb96', '#e9deab')
MID_LEAF = ramp('#2c5f54', '#356a56', '#437a58', '#578a57', '#739c55', '#98b056', '#c2c463')
# the thicket behind the fight
THICKET = ramp('#1c3d36', '#23493d', '#2c5643', '#386346', '#4a7347', '#648547', '#869a4a', '#aeb258')
WOOD_STONE = ramp('#1f4440', '#2a534b', '#386456', '#4c7661', '#688a6a', '#8d9f70', '#b5b577', '#d9ca85')
# what stands right behind the road: a heap in the shade, the leaves and the roots on it
HEAP_STONE = ramp('#1b3b38', '#28504a', '#376459', '#4a7662', '#64896a', '#879f72', '#b0b67c', '#d8cc8a')
NEAR_LEAF = ramp('#1f4a35', '#2b5c36', '#3f7234', '#5d8a33', '#86a538', '#b4c14a', '#dedb6c')
ROOT_BARK = ramp('#2b4038', '#48584a', '#6d745a', '#968f68', '#bfae7a', '#e2cf96', '#f5e8b8')
# the bark of the great tree, out of its own painting
TREE_BARK = ramp('#0f3c3e', '#2f5f56', '#5f8474', '#8fa588', '#bcbd92', '#e0d29f', '#f9e7b2')
# near-black-green giants close by, a thread of day down their left
DARK_BARK = ramp('#17302b', '#1c3b34', '#23483d', '#2d5848', '#3e6b50', '#5c8457', '#8da35c')
# the leaf roof over it all
ROOF_LEAF = ramp('#17332a', '#1b3d2c', '#23492c', '#30582b', '#48692a', '#688029', '#94a032', '#c9c144', '#efe070')


def lightness(pixels):
    return pixels[..., :3].astype(float) @ WEIGHTS


def in_tones(light, tones):
    """Each light, 0 to 1, as the nearest step of a ramp: flat clusters, nothing blended."""
    step = np.clip(np.round(light * (len(tones) - 1)), 0, len(tones) - 1).astype(int)

    return tones[step]


def stretched(light, low, high):
    return np.clip((light - low) / (high - low), 0, 1)


def picture(rgb, solid):
    out = np.zeros((*solid.shape, 4), np.uint8)
    out[solid, :3] = np.clip(rgb[solid], 0, 255).round()
    out[solid, 3] = 255

    return Image.fromarray(out)
